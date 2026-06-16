function toggleFaq(btn) {
  const item = btn.closest('.faq-item');
  const isOpen = item.classList.contains('open');
  document.querySelectorAll('.faq-item.open').forEach(i => i.classList.remove('open'));
  if (!isOpen) item.classList.add('open');
}

function filterProducts(type) {
  const cards = document.querySelectorAll('.product-card');
  const btns  = document.querySelectorAll('.tab-btn');
  btns.forEach(b => b.classList.remove('active'));
  event.target.classList.add('active');
  cards.forEach(card => {
    if (type === 'all' || card.dataset.type === type) {
      card.classList.remove('hidden');
    } else {
      card.classList.add('hidden');
    }
  });
}

function toggleMenu() {
  const m = document.getElementById('mobile-menu');
  m.style.display = m.style.display === 'none' ? 'block' : 'none';
}

function submitForm(e) {
  e.preventDefault();
  const email = document.getElementById('email-input').value;
  const msg = document.getElementById('form-msg');
  msg.textContent = '¡Gracias! Te contactaremos pronto a ' + email + ' 🎉';
  msg.style.opacity = '1';
  document.getElementById('email-input').value = '';
  setTimeout(() => { msg.style.opacity = '0'; }, 5000);
}
