from django.contrib import admin

from notification.models import CallAPIHistory, SendMailHistory


@admin.register(CallAPIHistory)
class CallAPIHistoryAdmin(admin.ModelAdmin):
    list_display = ("id", "url", "response_code", "status", "created_at")
    list_filter = ("status", "response_code", "created_at")
    search_fields = ("url",)
    readonly_fields = ("id", "created_at", "updated_at")
    ordering = ("-created_at",)
    date_hierarchy = "created_at"


@admin.register(SendMailHistory)
class SendMailHistoryAdmin(admin.ModelAdmin):
    list_display = ("id", "subject", "to", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("subject",)
    readonly_fields = ("id", "created_at", "updated_at")
    ordering = ("-created_at",)
    date_hierarchy = "created_at"
