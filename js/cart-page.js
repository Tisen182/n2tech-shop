// ===== CART PAGE =====
document.addEventListener('DOMContentLoaded', () => {
  const SHIPPING_THRESHOLD = 99;

  const render = () => {
    const items = Cart.getItems();
    const itemsEl = document.getElementById('cart-items');
    const summaryEl = document.getElementById('cart-summary');
    const emptyEl = document.getElementById('cart-empty');
    const layoutEl = document.getElementById('cart-layout');

    if (!items.length) {
      layoutEl.style.display = 'none';
      emptyEl.style.display = 'block';
      return;
    }
    layoutEl.style.display = 'grid';
    emptyEl.style.display = 'none';

    // Items
    itemsEl.innerHTML = items.map(item => `
      <div class="cart-item" id="item-${item.id}">
        <div class="cart-item-img"><img src="${item.img}" alt="${item.name}" onerror="this.src='images/placeholder.svg'"/></div>
        <div class="cart-item-info">
          <div class="cart-item-brand">${item.brand}</div>
          <div class="cart-item-name" onclick="window.location='product.html?id=${item.id}'">${item.name}</div>
          <div class="cart-item-price">$${item.price.toLocaleString()}</div>
          <div class="cart-item-controls">
            <div class="cart-qty">
              <button onclick="changeQty(${item.id}, -1)">−</button>
              <input type="number" value="${item.qty}" min="1" max="99" onchange="setQty(${item.id}, this.value)"/>
              <button onclick="changeQty(${item.id}, 1)">+</button>
            </div>
            <button class="cart-remove" onclick="removeItem(${item.id})">Remove</button>
            <div class="cart-subtotal">Subtotal<span>$${(item.price * item.qty).toLocaleString()}</span></div>
          </div>
        </div>
      </div>`).join('');

    // Summary
    const subtotal = Cart.getTotal();
    const shipping = subtotal >= SHIPPING_THRESHOLD ? 0 : 9.99;
    const tax = subtotal * 0.08;
    const total = subtotal + shipping + tax;
    const remaining = SHIPPING_THRESHOLD - subtotal;

    summaryEl.innerHTML = `
      <div class="summary-title">Order Summary</div>
      ${remaining > 0 ? `<div style="background:rgba(229,57,53,0.08);border:1px solid rgba(229,57,53,0.2);border-radius:8px;padding:10px 14px;font-size:0.82rem;color:var(--text-muted);margin-bottom:16px">Add <strong style="color:var(--red)">$${remaining.toFixed(2)}</strong> more for free shipping!</div>` : '<div style="background:rgba(76,175,80,0.08);border:1px solid rgba(76,175,80,0.2);border-radius:8px;padding:10px 14px;font-size:0.82rem;color:#4caf50;margin-bottom:16px">You qualify for free shipping!</div>'}
      <div class="summary-row"><span class="label">Subtotal (${Cart.getCount()} items)</span><span class="value">$${subtotal.toFixed(2)}</span></div>
      <div class="summary-row"><span class="label">Shipping</span><span class="value">${shipping === 0 ? '<span style="color:#4caf50">FREE</span>' : `$${shipping.toFixed(2)}`}</span></div>
      <div class="summary-row"><span class="label">Estimated Tax (8%)</span><span class="value">$${tax.toFixed(2)}</span></div>
      <hr class="summary-divider"/>
      <div class="summary-total"><span class="label">Total</span><span class="value">$${total.toFixed(2)}</span></div>
      <div class="coupon-row"><input type="text" id="coupon-input" placeholder="Coupon code"/><button class="btn btn-outline btn-sm" onclick="applyCoupon()">Apply</button></div>
      <button class="btn btn-primary checkout-btn" onclick="checkout()">Proceed to Checkout →</button>
      <div class="secure-note">Secure checkout &mdash; SSL encrypted</div>`;
  };

  window.changeQty = (id, delta) => {
    const items = Cart.getItems();
    const item = items.find(i => i.id === id);
    if (item) Cart.updateQty(id, item.qty + delta);
    render();
  };
  window.setQty = (id, val) => { Cart.updateQty(id, parseInt(val) || 1); render(); };
  window.removeItem = (id) => { Cart.remove(id); render(); };
  window.applyCoupon = () => {
    const code = document.getElementById('coupon-input')?.value.trim().toUpperCase();
    if (code === 'N2TECH10') showToast('10% discount applied!');
    else showToast('Invalid coupon code');
  };
  window.checkout = () => showToast('Checkout coming soon! (Demo)');

  render();
});
