// === VOID ARCTIC — Script ===

// --- Navbar scroll ---
const navbar = document.getElementById('navbar');
window.addEventListener('scroll', () => {
  if (window.scrollY > 60) {
    navbar.classList.add('scrolled');
  } else {
    navbar.classList.remove('scrolled');
  }
});

// --- Burger menu ---
const burger = document.getElementById('burger');
const navLinks = document.getElementById('navLinks');
burger.addEventListener('click', () => {
  navLinks.style.display = navLinks.style.display === 'flex' ? 'none' : 'flex';
  navLinks.style.flexDirection = 'column';
  navLinks.style.position = 'absolute';
  navLinks.style.top = '70px';
  navLinks.style.left = '0';
  navLinks.style.right = '0';
  navLinks.style.background = 'rgba(8,10,15,0.98)';
  navLinks.style.padding = '20px';
  navLinks.style.borderBottom = '1px solid rgba(255,255,255,0.07)';
  navLinks.style.gap = '20px';
});

// --- Particles ---
const particlesContainer = document.getElementById('particles');
const NUM_PARTICLES = 40;

for (let i = 0; i < NUM_PARTICLES; i++) {
  const p = document.createElement('div');
  p.classList.add('particle');
  const size = Math.random() * 3 + 1;
  const x = Math.random() * 100;
  const y = Math.random() * 100;
  const dur = Math.random() * 8 + 5;
  const delay = Math.random() * 6;
  const opacity = Math.random() * 0.5 + 0.1;
  const colors = ['#00c9a7', '#7f5af0', '#ff6b35', '#00e5ff'];
  const color = colors[Math.floor(Math.random() * colors.length)];

  p.style.cssText = `
    width: ${size}px;
    height: ${size}px;
    left: ${x}%;
    top: ${y}%;
    background: ${color};
    --dur: ${dur}s;
    --delay: ${delay}s;
    animation-duration: ${dur}s;
    animation-delay: ${delay}s;
    opacity: ${opacity};
  `;
  particlesContainer.appendChild(p);
}

// --- Scroll reveal ---
const revealElements = document.querySelectorAll(
  '.product-card, .collection-card, .why-card, .testimonial-card, .type-card'
);

const observer = new IntersectionObserver((entries) => {
  entries.forEach((entry, idx) => {
    if (entry.isIntersecting) {
      setTimeout(() => {
        entry.target.style.opacity = '1';
        entry.target.style.transform = 'translateY(0)';
      }, idx * 80);
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.1 });

revealElements.forEach((el) => {
  el.style.opacity = '0';
  el.style.transform = 'translateY(30px)';
  el.style.transition = 'opacity 0.5s ease, transform 0.5s ease';
  observer.observe(el);
});

// --- Newsletter ---
function handleNewsletter(e) {
  e.preventDefault();
  const form = document.getElementById('newsletter-form');
  const success = document.getElementById('newsletter-success');
  form.style.display = 'none';
  success.style.display = 'block';
}

// --- Urgency popup auto-close after 10s ---
setTimeout(() => {
  const popup = document.getElementById('urgency-popup');
  if (popup) {
    popup.style.animation = 'none';
    popup.style.transform = 'translateX(-120%)';
    popup.style.opacity = '0';
    popup.style.transition = 'all 0.5s ease';
    setTimeout(() => popup.style.display = 'none', 500);
  }
}, 14000);

// --- Countdown timer for urgency (optional inline) ---
// Could trigger flash sales, countdown drops etc.

// --- Product color selection ---
document.querySelectorAll('.product-colors').forEach(wrapper => {
  wrapper.querySelectorAll('.color-dot').forEach(dot => {
    dot.addEventListener('click', () => {
      wrapper.querySelectorAll('.color-dot').forEach(d => d.classList.remove('active'));
      dot.classList.add('active');
    });
  });
});

// --- Smooth hero CTA ---
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
  anchor.addEventListener('click', function(e) {
    const target = document.querySelector(this.getAttribute('href'));
    if (target) {
      e.preventDefault();
      target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      if (navLinks.style.display === 'flex' && window.innerWidth < 900) {
        navLinks.style.display = 'none';
      }
    }
  });
});

console.log('🐉 Void Arctic loaded. Let the void speak.');
