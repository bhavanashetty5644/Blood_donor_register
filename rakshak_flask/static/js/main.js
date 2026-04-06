/* RAKSHAK — Main JS */

// Auto-dismiss flash toasts after 5 seconds
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.flash-toast').forEach(toast => {
    setTimeout(() => {
      const bsAlert = bootstrap.Alert.getOrCreateInstance(toast);
      if (bsAlert) bsAlert.close();
    }, 5000);
  });
});

// Navbar background on scroll
window.addEventListener('scroll', () => {
  const nav = document.querySelector('.glass-nav');
  if (!nav) return;
  if (window.scrollY > 50) {
    nav.style.background = 'rgba(5,5,5,0.95)';
  } else {
    nav.style.background = 'rgba(10,10,10,0.75)';
  }
});
