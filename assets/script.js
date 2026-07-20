// Mobile nav toggle
document.addEventListener('DOMContentLoaded', function () {
  var toggle = document.querySelector('.menu-toggle');
  var nav = document.querySelector('nav.primary');
  if (toggle && nav) {
    toggle.addEventListener('click', function () {
      nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', nav.classList.contains('open'));
    });
  }
  // Contact / inquiry form — demo submission handler (no back end wired up)
  var form = document.querySelector('#inquiry-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = document.querySelector('#form-msg');
      var name = document.querySelector('#first-name');
      var nameVal = name && name.value ? name.value.trim() : 'there';
      if (msg) {
        msg.textContent = 'Thanks, ' + nameVal + ' — your inquiry has been received. A Hispar team member will respond within one business day.';
        msg.classList.add('show', 'ok');
      }
      form.reset();
    });
  }
  // Careers application form
  var appForm = document.querySelector('#apply-form');
  if (appForm) {
    appForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var msg = document.querySelector('#apply-msg');
      if (msg) {
        msg.textContent = 'Application received — thank you for your interest in Hispar Networks. Our HR team will review your details and reach out if there is a match.';
        msg.classList.add('show', 'ok');
      }
      appForm.reset();
    });
  }
});
