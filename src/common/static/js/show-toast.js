import * as bootstrap from 'https://cdn.jsdelivr.net/npm/bootstrap@6.0.0-alpha.2/dist/js/bootstrap.bundle.min.js';

const toastElement = document.getElementById('liveToast');

if (toastElement !== null) {
  const toast = bootstrap.Toast.getOrCreateInstance(toastElement);
  toast.show();
}
