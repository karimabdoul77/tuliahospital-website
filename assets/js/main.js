(function () {
var toggle = document.querySelector('.menu-toggle');
var nav = document.querySelector('.main-nav');
if (toggle && nav) {
toggle.addEventListener('click', function () {
nav.classList.toggle('open');
toggle.setAttribute('aria-expanded', nav.classList.contains('open'));
});
}
var slides = document.querySelectorAll('.slide');
if (slides.length) {
var dotsBox = document.querySelector('.slider .dots');
var current = 0, timer;
slides.forEach(function (s, i) {
var b = document.createElement('button');
b.setAttribute('aria-label', 'Slide ' + (i + 1));
b.addEventListener('click', function () { show(i); restart(); });
dotsBox.appendChild(b);
});
var dots = dotsBox.querySelectorAll('button');
function show(n) {
slides[current].classList.remove('active'); dots[current].classList.remove('on');
current = (n + slides.length) % slides.length;
slides[current].classList.add('active'); dots[current].classList.add('on');
}
function restart() { clearInterval(timer); timer = setInterval(function () { show(current + 1); }, 6000); }
document.querySelector('.slider .prev').addEventListener('click', function () { show(current - 1); restart(); });
document.querySelector('.slider .next').addEventListener('click', function () { show(current + 1); restart(); });
dots[0].classList.add('on');
if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) restart();
}
var top = document.querySelector('.to-top');
if (top) {
window.addEventListener('scroll', function () { top.classList.toggle('show', window.scrollY > 500); });
top.addEventListener('click', function () { window.scrollTo(0, 0); });
}
var yr = document.getElementById('year');
if (yr) yr.textContent = new Date().getFullYear();
var map = document.getElementById('map');
if (map && /tuliahospital\.co\.ke$/.test(location.hostname)) {
map.innerHTML = '<iframe title="Tulia Hospital location" loading="lazy" src="https://maps.google.com/maps?q=0.3474236,37.5819982&z=16&output=embed"></iframe>';
}
var form = document.getElementById('contactForm');
if (form) {
var msg = document.getElementById('formMsg');
var dateInput = form.querySelector('input[type=date]');
if (dateInput) {
var d = new Date();
dateInput.min = d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
}
form.addEventListener('submit', function (e) {
e.preventDefault();
msg.className = 'form-msg';
if (!form.name.value.trim() || !form.phone.value.trim()) {
msg.textContent = 'Please enter your name and phone number.'; msg.className = 'form-msg err'; return;
}
var body = 'Name: ' + form.name.value.trim() + '\nPhone: ' + form.phone.value.trim() +
(form.email.value.trim() ? '\nEmail: ' + form.email.value.trim() : '') +
(form.date.value ? '\nPreferred date: ' + form.date.value : '') +
'\n\n' + form.message.value.trim();
window.location.href = 'mailto:info@tuliahospital.co.ke?subject=' + encodeURIComponent(form.subject.value + ' - ' + form.name.value.trim()) + '&body=' + encodeURIComponent(body);
msg.textContent = 'Your email app should now open with your message. If it does not, please email us at info@tuliahospital.co.ke.'; msg.className = 'form-msg ok';
});
}
})();
