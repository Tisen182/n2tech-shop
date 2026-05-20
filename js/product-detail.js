// ===== PRODUCT DETAIL PAGE =====
document.addEventListener('DOMContentLoaded', async () => {
  const params = new URLSearchParams(window.location.search);
  const id = parseInt(params.get('id'));
  const main = document.getElementById('detail-main');

  if (!id) {
    main.innerHTML = '<div class="container" style="text-align:center;padding:80px 0"><h2>Product not found</h2><a href="products.html" class="btn btn-primary" style="margin-top:20px">Browse Products</a></div>';
    return;
  }

  main.innerHTML = '<div class="container" style="text-align:center;padding:80px 0"><div class="loader"></div><p>Loading product details...</p></div>';

  let product = null;
  try {
    // Try to get from API
    product = await API.getProduct(id);
    console.log("Loaded product from API:", product);
  } catch (err) {
    console.warn("API failed, falling back to static data:", err);
    product = PRODUCTS.find(p => p.id === id);
  }

  if (!product) {
    main.innerHTML = '<div class="container" style="text-align:center;padding:80px 0"><h2>Product not found</h2><a href="products.html" class="btn btn-primary" style="margin-top:20px">Browse Products</a></div>';
    return;
  }

  // Normalize data (handle both API snake_case and static data potential camelCase/differences)
  const category = product.category || product.cat;
  const description = product.description || product.desc;
  const oldPrice = product.old_price || product.oldPrice;
  const longDescription = product.long_description || product.longDesc;
  const features = product.features || [];

  document.title = `${product.name} — N2TECH SHOP`;

  const badgeMap = { new: 'badge-new', sale: 'badge-sale', hot: 'badge-hot', best: 'badge-hot' };
  const badgeHTML = product.badge ? `<span class="detail-badge ${badgeMap[product.badge] || ''}">${product.badge.toUpperCase()}</span>` : '';
  const discountPct = oldPrice ? Math.round((1 - product.price / oldPrice) * 100) : 0;
  const stars = '★'.repeat(Math.round(product.rating)) + '☆'.repeat(5 - Math.round(product.rating));

  const specsRows = product.specs
    ? Object.entries(product.specs).map(([k, v]) => `<tr><td>${k}</td><td>${v}</td></tr>`).join('')
    : '';

  const featuresHTML = features.length > 0 
    ? `<div class="features-list">
        <h3>Key Features</h3>
        <ul>${features.map(f => `<li><svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" style="color:var(--primary);margin-right:8px"><polyline points="20 6 9 17 4 12"/></svg>${f}</li>`).join('')}</ul>
       </div>`
    : '';

  const catNames = { gpu:'Graphics Cards', cpu:'Processors', mobo:'Motherboards', ram:'Memory', ssd:'Storage', cooling:'Cooling', psu:'Power Supplies', case:'PC Cases', peripherals: 'Peripherals' };

  main.innerHTML = `
    <div class="container">
      <div class="breadcrumb">
        <a href="index.html">Home</a><span class="breadcrumb-sep">›</span>
        <a href="products.html">Products</a><span class="breadcrumb-sep">›</span>
        <a href="products.html?cat=${category}">${catNames[category] || category}</a>
        <span class="breadcrumb-sep">›</span><span>${product.name}</span>
      </div>
      <div class="detail-grid">
        <!-- IMAGE -->
        <div class="detail-img-panel">
          <div class="detail-img-main">
            <div class="detail-img-glow"></div>
            <img src="${product.img}" alt="${product.name}" onerror="this.src='images/placeholder.svg'"/>
          </div>
          <div class="detail-thumbnails">
            ${[1,2,3,4].map((_, i) => `<div class="thumb ${i===0?'active':''}" data-idx="${i}"><img src="${product.img}" alt="View ${i+1}" onerror="this.src='images/placeholder.svg'"/></div>`).join('')}
          </div>
        </div>
        <!-- INFO -->
        <div class="detail-info">
          ${badgeHTML}
          <div class="detail-brand">${product.brand}</div>
          <h1 class="detail-name">${product.name}</h1>
          <div class="detail-rating">
            <span class="detail-stars">${stars}</span>
            <span class="detail-rating-num">${product.rating}</span>
            <span class="detail-rating-count">(${product.reviews.toLocaleString()} reviews)</span>
          </div>
          <div class="detail-price-row">
            <span class="detail-price">$${product.price.toLocaleString()}</span>
            ${oldPrice ? `<span class="detail-old-price">$${oldPrice.toLocaleString()}</span><span class="detail-discount">-${discountPct}%</span>` : ''}
          </div>
          <p class="detail-desc">${description}</p>
          
          ${featuresHTML}

          <div class="detail-qty-row">
            <span style="font-size:0.85rem;color:var(--text-muted)">Quantity:</span>
            <div class="qty-ctrl">
              <button class="qty-btn" id="qty-dec">−</button>
              <input type="number" class="qty-num" id="qty-input" value="1" min="1" max="99"/>
              <button class="qty-btn" id="qty-inc">+</button>
            </div>
            <span class="stock-badge" style="font-size:0.8rem;color:#4caf50">✓ In Stock</span>
          </div>
          <div class="detail-actions">
            <button class="btn btn-primary" id="atc-btn"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M6 2 3 6v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4z"/><line x1="3" y1="6" x2="21" y2="6"/><path d="M16 10a4 4 0 0 1-8 0"/></svg> Add to Cart</button>
            <button class="btn btn-outline" id="buy-btn">Buy Now</button>
            <button class="btn btn-wishlist btn-icon" id="wish-btn" title="Add to Wishlist"><svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg></button>
          </div>
          <div class="detail-perks">
            <div class="perk"><span class="perk-icon"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="1" y="3" width="15" height="13"/><path d="M16 8h4l3 3v5h-7V8z"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></svg></span>Free shipping over $199</div>
            <div class="perk"><span class="perk-icon"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg></span>Manufacturer warranty</div>
            <div class="perk"><span class="perk-icon"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="1 4 1 10 7 10"/><path d="M3.51 15a9 9 0 1 0 .49-3.5"/></svg></span>30-day returns</div>
            <div class="perk"><span class="perk-icon"><svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg></span>24/7 expert support</div>
          </div>
        </div>
      </div>

      <div class="detail-extra-info">
        <div class="tabs-header">
          <button class="tab-btn active" data-tab="desc">Description</button>
          <button class="tab-btn" data-tab="specs">Specifications</button>
          <button class="tab-btn" data-tab="reviews">Reviews</button>
        </div>
        <div class="tab-content active" id="tab-desc">
          <div class="long-desc">
            ${longDescription || description}
          </div>
        </div>
        <div class="tab-content" id="tab-specs">
          ${specsRows ? `<table class="specs-table"><tbody>${specsRows}</tbody></table>` : '<p>No specifications available.</p>'}
        </div>
        <div class="tab-content" id="tab-reviews">
          <div class="reviews-placeholder">
            <p>Customer reviews for ${product.name} will appear here.</p>
            <div class="rating-summary">
              <span class="big-rating">${product.rating}</span>
              <div class="stars-col">
                <span class="detail-stars">${stars}</span>
                <span>Based on ${product.reviews} reviews</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>`;

  // Qty controls
  const qtyInput = document.getElementById('qty-input');
  document.getElementById('qty-dec').onclick = () => qtyInput.value = Math.max(1, +qtyInput.value - 1);
  document.getElementById('qty-inc').onclick = () => qtyInput.value = Math.min(99, +qtyInput.value + 1);

  // Add to cart
  document.getElementById('atc-btn').onclick = () => {
    if (window.Cart) {
        Cart.add(product, +qtyInput.value);
    } else {
        showToast('Added to cart!');
    }
  };
  
  document.getElementById('buy-btn').onclick = () => { 
    if (window.Cart) {
        Cart.add(product, +qtyInput.value);
    }
    window.location.href = 'cart.html'; 
  };

  // Wishlist
  const wishBtn = document.getElementById('wish-btn');
  wishBtn.onclick = () => {
    wishBtn.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor" stroke="currentColor" stroke-width="2"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"/></svg>';
    wishBtn.style.color = 'var(--red)';
    if (window.showToast) showToast('Added to wishlist!');
  };

  // Tabs
  document.querySelectorAll('.tab-btn').forEach(btn => {
    btn.onclick = () => {
      document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
      document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
      btn.classList.add('active');
      document.getElementById(`tab-${btn.dataset.tab}`).classList.add('active');
    };
  });

  // Thumbs
  document.querySelectorAll('.thumb').forEach(t => {
    t.addEventListener('click', () => { 
        document.querySelectorAll('.thumb').forEach(x => x.classList.remove('active')); 
        t.classList.add('active'); 
    });
  });

  // Related products
  let allProducts = PRODUCTS;
  try {
    const res = await API.getProducts({ category: category, limit: 5 });
    if (res && res.length > 0) allProducts = res;
  } catch(e) {}

  const related = allProducts.filter(p => (p.category || p.cat) === category && p.id !== product.id).slice(0, 4);
  const relGrid = document.getElementById('related-grid');
  if (relGrid) {
    related.forEach(p => {
        if (window.buildProductCard) {
            relGrid.appendChild(buildProductCard(p));
        }
    });
  }
});
