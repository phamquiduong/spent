import * as bootstrap from '/static/bootstrap/bootstrap.bundle.min.js';

const toastElement = document.getElementById('liveToast');

if (toastElement !== null) {
  const toast = bootstrap.Toast.getOrCreateInstance(toastElement);
  toast.show();
}
