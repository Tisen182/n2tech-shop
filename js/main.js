/**
 * N2TECH SHOP - Main logic
 * Handles global UI updates, auth state, and navigation
 */

const UserSession = (() => {
  const updateUI = () => {
    const user = API.getUser();
    console.log("updateUI: User object =", user);
    const topbarLinks = document.querySelector('.topbar-links');
    const mobileMenu = document.querySelector('.mobile-menu');
    const navAccountIcon = document.querySelector('.nav-icon[title="Account"]');

    if (user && user.first_name) {
      // Update Topbar
      if (topbarLinks) {
        topbarLinks.innerHTML = `
          <span class="user-greeting">Hi, <strong>${user.first_name}</strong></span>
          <span>|</span>
          <a href="#" id="logout-btn">Logout</a>
        `;
        document.getElementById('logout-btn')?.addEventListener('click', (e) => {
          e.preventDefault();
          API.logout();
          window.location.reload();
        });
      }

        // Update Profile Dropdown
      const dropdown = document.getElementById('profile-dropdown');
      if (dropdown) {
        let adminLink = '';
        if (user.role === 'admin') {
            // Added explicit click handler in case browser navigation is blocked
            adminLink = `<a href="admin.html" class="btn btn-ghost btn-sm" onclick="window.location.href='admin.html'; return false;">Admin Dashboard</a>`;
        }
        dropdown.innerHTML = `
          <div class="profile-info">
            <span class="profile-name">${user.first_name} ${user.last_name}</span>
            <span class="profile-role">${user.role || 'Customer'}</span>
          </div>
          ${adminLink}
          <a href="#" class="btn btn-ghost btn-sm" id="dropdown-logout">Logout</a>
        `;
        document.getElementById('dropdown-logout')?.addEventListener('click', (e) => {
          e.preventDefault();
          API.logout();
          window.location.reload();
        });
      }

      // Update Mobile Menu
      if (mobileMenu) {
        const signLink = Array.from(mobileMenu.querySelectorAll('a')).find(a => a.textContent.includes('Sign In'));
        if (signLink) {
          signLink.innerHTML = `Logout (<strong>${user.first_name}</strong>)`;
          signLink.href = "#";
          signLink.onclick = (e) => {
            e.preventDefault();
            API.logout();
            window.location.reload();
          };
        }
      }

      // Update Nav Account Icon
      if (navAccountIcon) {
        navAccountIcon.setAttribute('title', `Account: ${user.first_name}`);
        navAccountIcon.href = "index.html#account"; // Or profile page
      }
    } else {
      // If not logged in, ensure we show sign in links (in case of dynamic update)
      if (topbarLinks && !topbarLinks.querySelector('a[href="login.html"]')) {
         topbarLinks.innerHTML = `<a href="login.html">Sign In</a><span>|</span><a href="login.html#register">Register</a>`;
      }
    }
  };

  const init = () => {
    updateUI();
    // Listen for storage changes in other tabs
    window.addEventListener('storage', (e) => {
      if (e.key === 'user' || e.key === 'token') updateUI();
    });
  };

  return { init, updateUI };
})();

// Mobile Hamburger Menu
function initMobileMenu() {
  const hamburger = document.getElementById('hamburger');
  const menu = document.getElementById('mobile-menu');
  const overlay = document.createElement('div');
  overlay.className = 'menu-overlay';
  document.body.appendChild(overlay);

  if (hamburger && menu) {
    hamburger.onclick = () => {
      hamburger.classList.toggle('active');
      menu.classList.toggle('active');
      overlay.classList.toggle('active');
    };
    overlay.onclick = () => {
      hamburger.classList.remove('active');
      menu.classList.remove('active');
      overlay.classList.remove('active');
    };
  }
}

// Search Functionality
function initSearch() {
  const searchInput = document.getElementById('search-input');
  const searchBtn = document.getElementById('search-btn');

  const performSearch = () => {
    const q = searchInput.value.trim();
    if (q) window.location.href = `products.html?q=${encodeURIComponent(q)}`;
  };

  if (searchInput) {
    searchInput.onkeypress = (e) => { if (e.key === 'Enter') performSearch(); };
  }
  if (searchBtn) {
    searchBtn.onclick = performSearch;
  }
}

// Initialize everything
document.addEventListener('DOMContentLoaded', () => {
  UserSession.init();
  if (window.Cart) Cart.init();
  initMobileMenu();
  initSearch();
  initProfileDropdown();
});

function initProfileDropdown() {
  const accountBtn = document.getElementById('account-btn');
  const dropdown = document.getElementById('profile-dropdown');
  
  if (!accountBtn || !dropdown) return;

  accountBtn.addEventListener('click', (e) => {
    e.preventDefault();
    e.stopPropagation();
    
    // Check if user is logged in
    const user = API.getUser();
    if (user) {
      dropdown.classList.toggle('active');
    } else {
      // Redirect to login if not logged in
      window.location.href = 'login.html';
    }
  });

  // Close when clicking outside
  document.addEventListener('click', () => {
    dropdown.classList.remove('active');
  });
}
