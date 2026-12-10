import logging

import httpx
from django.conf import settings
from django.contrib import messages
from django.http import HttpRequest, HttpResponse, HttpResponseBadRequest
from django.shortcuts import redirect
from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from django.views.decorators.http import require_GET

from account.models import User
from authentication.services.google_auth import GoogleAuthService

_logger = logging.getLogger(__name__)

_google_auth_service = GoogleAuthService(
    client_id=settings.GOOGLE_CLIENT_ID,
    client_secret=settings.GOOGLE_CLIENT_SECRET,
)


@require_GET
def google_login_view(request: HttpRequest) -> HttpResponse:
    # Set random state to Browser session
    state = _google_auth_service.generate_state()
    request.session["google_oauth_state"] = state

    redirect_uri = request.build_absolute_uri(reverse("auth-google-callback"))
    return redirect(_google_auth_service.build_auth_url(state=state, redirect_uri=redirect_uri))


@require_GET
def google_callback_view(request: HttpRequest) -> HttpResponse:
    code = request.GET.get("code")
    if request.GET.get("error") or not code:
        return HttpResponseBadRequest("Google authentication failed")

    # Check Google callback state with state in Browser session
    state = request.GET.get("state")
    session_state = request.session.pop("google_oauth_state", None)
    if not _google_auth_service.is_valid_state(state=state, session_state=session_state):
        return HttpResponseBadRequest("Invalid state")

    # Call /token to get id_token
    redirect_uri = request.build_absolute_uri(reverse("auth-google-callback"))
    try:
        tokens = _google_auth_service.get_token(code=code, redirect_uri=redirect_uri)
    except httpx.HTTPError, ValueError:
        _logger.exception("Can not get Google token")
        return HttpResponseBadRequest("Can not get Google token")

    # If scope not include openid, id_token will missing
    if not tokens.id_token:
        return HttpResponseBadRequest("Google token not include id token")

    # Get token data from id_token
    try:
        claims = _google_auth_service.get_token_info(id_token=tokens.id_token)
    except httpx.HTTPError, ValueError:
        _logger.exception("Can not get Google token info")
        return HttpResponseBadRequest("Can not get Google token info")

    if not claims.email_verified:
        return HttpResponseBadRequest("Email is not verified")

    user = User.objects.filter(google_id=claims.sub).first()
    if not user:
        user = User.objects.create_google_user(  # type:ignore
            google_id=claims.sub,
            email=claims.email,
            first_name=claims.given_name,
            last_name=claims.family_name,
        )

    user.login(request)

    messages.success(request, _("login by google success"))
    return redirect("home")
