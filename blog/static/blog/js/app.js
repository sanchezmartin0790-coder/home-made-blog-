// ===== Navbar scroll effect =====
const navbar = document.getElementById('navbar');
window.addEventListener('scroll', () => {
  navbar.classList.toggle('scrolled', window.scrollY > 20);
});

// ===== Mobile nav toggle =====
const toggle   = document.getElementById('nav-toggle');
const navLinks = document.getElementById('nav-links');

toggle.addEventListener('click', () => {
  toggle.classList.toggle('active');
  navLinks.classList.toggle('open');
  toggle.setAttribute('aria-expanded', navLinks.classList.contains('open'));
});

// Close on link click
navLinks.querySelectorAll('a').forEach(link => {
  link.addEventListener('click', () => {
    toggle.classList.remove('active');
    navLinks.classList.remove('open');
  });
});

// Close on outside click
document.addEventListener('click', (e) => {
  if (!navbar.contains(e.target)) {
    toggle.classList.remove('active');
    navLinks.classList.remove('open');
  }
});

// ===== Auto-dismiss messages =====
document.querySelectorAll('.message').forEach(msg => {
  // Auto-dismiss after 4s
  setTimeout(() => msg.remove(), 4000);

  // Manual close
  const closeBtn = msg.querySelector('.msg-close');
  if (closeBtn) {
    closeBtn.addEventListener('click', () => msg.remove());
  }
});
