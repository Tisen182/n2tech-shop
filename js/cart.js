/**
 * N2TECH SHOP - Cart Manager
 * Handles local cart state and optional API synchronization
 */

const Cart = (() => {
  let items = JSON.parse(localStorage.getItem('n2tech-cart') || '[]');

  const saveLocal = () => localStorage.setItem('n2tech-cart', JSON.stringify(items));

  const updateBadge = () => {
    const badges = document.querySelectorAll('#cart-count');
    const count = items.reduce((s, i) => s + i.qty, 0);
    badges.forEach(b => {
      b.textContent = count;
      count > 0 ? b.classList.add('show') : b.classList.remove('show');
    });
  };

  /**
   * Synchronize local cart with API if authenticated
   */
  const syncWithAPI = async () => {
    if (!API.isAuthenticated()) return;
    try {
      const apiCart = await API.getCart();
      // Map API response to our local format
      items = apiCart.items.map(item => ({
        id: item.product.id,
        name: item.product.name,
        brand: item.product.brand,
        price: item.product.price,
        img: item.product.img,
        qty: item.quantity,
        cat: item.product.category
      }));
      saveLocal();
      updateBadge();
    } catch (err) {
      console.error("Cart sync failed:", err);
    }
  };

  const add = async (product, qty = 1) => {
    if (!product) {
      console.error("Cart.add: No product data provided");
      return;
    }

    // Update local state first for instant feedback
    const existing = items.find(i => i.id === product.id);
    if (existing) {
      existing.qty += qty;
    } else {
      items.push({ 
        id: product.id, 
        name: product.name, 
        brand: product.brand, 
        price: product.price, 
        img: product.img, 
        qty: qty,
        cat: product.category || product.cat
      });
    }
    
    saveLocal();
    updateBadge();
    showToast(`Added to cart: ${product.name}`);

    // If authenticated, also update backend
    if (API.isAuthenticated()) {
      try {
        await API.addToCart(product.id, qty);
        // Optional: full sync to be sure
        // await syncWithAPI();
      } catch (err) {
        console.error("API Cart add failed:", err);
      }
    }
  };

  const remove = async (id) => {
    items = items.filter(i => i.id !== id);
    saveLocal();
    updateBadge();

    if (API.isAuthenticated()) {
      try {
        // We need the item_id from the API to delete specifically, 
        // but for now let's assume we can clear and re-sync or have a specific endpoint.
        // The API has removeFromCart(itemId) where itemId is the CartItem.id
        // This is a bit complex without the full item list.
        // For simplicity, let's re-sync after removal if we had a "delete by product_id" endpoint.
        // Since we don't, we might need to get the cart first.
        const cart = await API.getCart();
        const item = cart.items.find(i => i.product_id === id);
        if (item) await API.removeFromCart(item.id);
      } catch (err) {
        console.error("API Cart remove failed:", err);
      }
    }
  };

  const updateQty = async (id, qty) => {
    const item = items.find(i => i.id === id);
    if (!item) return;

    item.qty = Math.max(1, qty);
    saveLocal();
    updateBadge();

    if (API.isAuthenticated()) {
      try {
        const cart = await API.getCart();
        const apiItem = cart.items.find(i => i.product_id === id);
        if (apiItem) await API.updateCartItem(apiItem.id, qty);
      } catch (err) {
        console.error("API Cart update failed:", err);
      }
    }
  };

  const clear = async () => {
    items = [];
    saveLocal();
    updateBadge();
    if (API.isAuthenticated()) {
      try { await API.clearCart(); } catch (err) {}
    }
  };

  const init = () => {
    updateBadge();
    if (API.isAuthenticated()) syncWithAPI();
  };

  return { 
    add, remove, updateQty, clear, init, 
    getItems: () => [...items],
    getTotal: () => items.reduce((s, i) => s + i.price * i.qty, 0),
    getCount: () => items.reduce((s, i) => s + i.qty, 0)
  };
})();

/**
 * Global UI Helpers
 */

function showToast(msg) {
  let container = document.querySelector('.toast-container');
  if (!container) {
    container = document.createElement('div');
    container.className = 'toast-container';
    document.body.appendChild(container);
  }
  const toast = document.createElement('div');
  toast.className = 'toast';
  toast.textContent = msg;
  container.appendChild(toast);
  setTimeout(() => toast.classList.add('show'), 10);
  setTimeout(() => {
    toast.classList.remove('show');
    setTimeout(() => toast.remove(), 300);
  }, 3000);
}

function buildProductCard(p) {
  const stars = '★'.repeat(Math.round(p.rating)) + '☆'.repeat(5 - Math.round(p.rating));
  const badgeMap = { new: 'badge-new', sale: 'badge-sale', hot: 'badge-hot' };
  const badge = p.badge ? `<span class="product-badge ${badgeMap[p.badge] || ''}">${p.badge.toUpperCase()}</span>` : '';
  
  const card = document.createElement('div');
  card.className = 'product-card';
  card.innerHTML = `
    <div class="product-img-wrap">
      <img src="${p.img}" alt="${p.name}" loading="lazy" onerror="this.src='images/placeholder.svg'"/>
      ${badge}
      <button class="product-wishlist"><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg></button>
    </div>
    <div class="product-info">
      <div class="product-brand">${p.brand}</div>
      <div class="product-name">${p.name}</div>
      <div class="product-rating"><span class="stars">${stars}</span><span class="rating-count">(${p.reviews})</span></div>
      <div class="product-footer">
        <div class="price-wrap">
          ${p.old_price ? `<span class="price-old">$${p.old_price}</span>` : ''}
          <span class="price">$${p.price.toLocaleString()}</span>
        </div>
        <button class="add-to-cart-btn" data-id="${p.id}">+ Add</button>
      </div>
    </div>`;

  // Use event delegation or direct binding instead of inline onclick for better reliability
  card.querySelector('.add-to-cart-btn').onclick = (e) => {
    e.stopPropagation();
    Cart.add(p);
  };

  card.onclick = () => { window.location.href = `product.html?id=${p.id}`; };
  return card;
}

window.Cart = Cart;
window.buildProductCard = buildProductCard;
window.showToast = showToast;
