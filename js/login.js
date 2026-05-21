// ===== LOGIN / REGISTER PAGE =====

// Tab switching
window.switchTab = (tab) => {
  const loginPanel = document.getElementById('panel-login');
  const registerPanel = document.getElementById('panel-register');
  const tabLogin = document.getElementById('tab-login');
  const tabReg = document.getElementById('tab-register');
  if (tab === 'login') {
    loginPanel.classList.remove('hidden');
    registerPanel.classList.add('hidden');
    tabLogin.classList.add('active');
    tabReg.classList.remove('active');
  } else {
    loginPanel.classList.add('hidden');
    registerPanel.classList.remove('hidden');
    tabLogin.classList.remove('active');
    tabReg.classList.add('active');
  }
};

// Auto switch if URL has #register
if (window.location.hash === '#register') switchTab('register');

// Toggle password visibility
const EYE_OPEN = `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"/><circle cx="12" cy="12" r="3"/></svg>`;
const EYE_CLOSED = `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19m-6.72-1.07a3 3 0 1 1-4.24-4.24"/><line x1="1" y1="1" x2="23" y2="23"/></svg>`;
window.togglePass = (inputId, btn) => {
  const input = document.getElementById(inputId);
  input.type = input.type === 'password' ? 'text' : 'password';
  btn.innerHTML = input.type === 'password' ? EYE_OPEN : EYE_CLOSED;
};

// Password strength
const strengthColors = ['', '#e53935', '#ff9800', '#2196f3', '#4caf50'];
const strengthLabels = ['', 'Weak', 'Fair', 'Good', 'Strong'];
document.getElementById('reg-pass')?.addEventListener('input', e => {
  const val = e.target.value;
  let score = 0;
  if (val.length >= 8) score++;
  if (/[A-Z]/.test(val)) score++;
  if (/[0-9]/.test(val)) score++;
  if (/[^A-Za-z0-9]/.test(val)) score++;
  const fill = document.getElementById('strength-fill');
  const label = document.getElementById('strength-label');
  fill.style.width = `${score * 25}%`;
  fill.style.background = strengthColors[score] || '';
  label.textContent = strengthLabels[score] || '';
  label.style.color = strengthColors[score] || '';
});

// Login form
document.getElementById('login-form')?.addEventListener('submit', async e => {
  e.preventDefault();
  const email = document.getElementById('login-email').value;
  const password = document.getElementById('login-pass').value;
  
  if (!email || !password) return;
  
  try {
    const btn = e.target.querySelector('.auth-submit');
    btn.disabled = true;
    btn.textContent = 'Signing in...';
    
    await API.login(email, password);
    showToast('Welcome back! Redirecting...');
    setTimeout(() => { window.location.href = 'index.html'; }, 1500);
  } catch (error) {
    showToast(`Login failed: ${error.message}`);
    console.error('Login error:', error);
  } finally {
    const btn = e.target.querySelector('.auth-submit');
    btn.disabled = false;
    btn.textContent = 'Sign In';
  }
});

// Register form
document.getElementById('register-form')?.addEventListener('submit', async e => {
  e.preventDefault();
  const firstName = document.getElementById('reg-fname').value;
  const lastName = document.getElementById('reg-lname').value;
  const email = document.getElementById('reg-email').value;
  const password = document.getElementById('reg-pass').value;
  const confirm = document.getElementById('reg-confirm').value;
  
  if (password !== confirm) {
    showToast('Passwords do not match');
    document.getElementById('reg-confirm').classList.add('error');
    return;
  }
  
  try {
    const btn = e.target.querySelector('.auth-submit');
    btn.disabled = true;
    btn.textContent = 'Creating account...';
    
    await API.register(firstName, lastName, email, password);
    showToast('Account created! Welcome to N2TECH SHOP!');
    setTimeout(() => { window.location.href = 'index.html'; }, 1500);
  } catch (error) {
    showToast(`Registration failed: ${error.message}`);
    console.error('Registration error:', error);
  } finally {
    const btn = e.target.querySelector('.auth-submit');
    btn.disabled = false;
    btn.textContent = 'Create Account';
  }
});

Cart.init();
