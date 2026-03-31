/* ============================================
   Portfolio Scripts — main/static/main.js
   ============================================ */

// ── Hamburger menu ──
const hamburger = document.getElementById('hamburger');
const mobileMenu = document.getElementById('mobileMenu');

hamburger.addEventListener('click', () => {
  hamburger.classList.toggle('open');
  mobileMenu.classList.toggle('open');
});

function closeMenu() {
  hamburger.classList.remove('open');
  mobileMenu.classList.remove('open');
}

// Close menu on outside click
document.addEventListener('click', e => {
  if (!hamburger.contains(e.target) && !mobileMenu.contains(e.target)) {
    closeMenu();
  }
});

// ── Skill rings animate on scroll ──
const skillObserver = new IntersectionObserver(entries => {
  entries.forEach(e => {
    if (e.isIntersecting) {
      e.target.querySelectorAll('.skill-ring-fill').forEach(ring => {
        const level = ring.closest('.skill-card').dataset.level;
        ring.style.strokeDasharray = `${level} 100`;
      });
    }
  });
}, { threshold: 0.2 });

document.querySelectorAll('#skills').forEach(el => skillObserver.observe(el));