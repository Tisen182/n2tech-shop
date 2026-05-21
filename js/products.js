// ===== PRODUCTS PAGE =====
document.addEventListener('DOMContentLoaded', async () => {
  const params = new URLSearchParams(window.location.search);
  let currentCat = params.get('cat') || '';
  let currentQ = params.get('q') || '';
  let currentBrands = [];
  let currentMaxPrice = 2000;
  let currentSort = 'featured';
  let isListView = false;
  let allProducts = [];

  // Set page title
  const catNames = {
    gpu: 'Graphics Cards',
    cpu: 'Processors',
    mobo: 'Motherboards',
    ram: 'Memory',
    ssd: 'Storage',
    cooling: 'Cooling',
    psu: 'Power Supplies',
    case: 'PC Cases',
    peripherals: 'Peripherals'
  };
  const pageTitle = document.getElementById('page-title');

  // Load products from API
  const loadProducts = async () => {
    try {
      const params = {};
      if (currentCat) params.category = currentCat;
      if (currentQ) params.search = currentQ;

      // Map sort value to API sort parameter
      const sortMap = {
        'price-asc': 'price_asc',
        'price-desc': 'price_desc',
        'rating': 'rating',
        'newest': 'newest'
      };

      if (currentSort && sortMap[currentSort]) {
        params.sort = sortMap[currentSort];
      }

      allProducts = await API.getProducts(params);
    } catch (error) {
      console.error('Failed to load products:', error);
      // Fallback to static data if API fails
      allProducts = PRODUCTS || [];
    }
    render();
  };

  if (currentQ) pageTitle.textContent = `Results for "${currentQ}"`;
  else if (currentCat) pageTitle.textContent = catNames[currentCat] || 'Products';
  else pageTitle.textContent = 'All Products';

  // Set active radio
  if (currentCat) {
    const radio = document.querySelector(`input[name="cat"][value="${currentCat}"]`);
    if (radio) radio.checked = true;
  } else {
    const allRadio = document.querySelector('input[name="cat"][value=""]');
    if (allRadio) allRadio.checked = true;
  }

  // Set search input
  if (currentQ) {
    const searchInput = document.getElementById('search-input');
    if (searchInput) searchInput.value = currentQ;
  }

  const getFiltered = () => {
    let list = [...allProducts];
    
    // Apply brand filter (client-side since API doesn't filter by brand)
    if (currentBrands.length) {
      list = list.filter(p => currentBrands.includes(p.brand));
    }
    
    // Apply price filter (client-side)
    list = list.filter(p => p.price <= currentMaxPrice);
    
    return list;
  };

  const render = () => {
    const list = getFiltered();
    const grid = document.getElementById('products-grid');
    const noResults = document.getElementById('no-results');
    const count = document.getElementById('result-count');

    if (grid) grid.innerHTML = '';
    if (count) count.textContent = `${list.length} product${list.length !== 1 ? 's' : ''} found`;

    if (list.length === 0) {
      if (noResults) noResults.style.display = 'block';
      return;
    }
    if (noResults) noResults.style.display = 'none';
    
    if (grid) list.forEach(p => grid.appendChild(buildProductCard(p)));
    renderChips();
  };

  const renderChips = () => {
    const area = document.getElementById('active-filters');
    if (!area) return;
    
    area.innerHTML = '';
    if (currentCat) {
      const chip = makeChip(catNames[currentCat] || currentCat, () => {
        currentCat = '';
        const radio = document.querySelector('input[name="cat"][value=""]');
        if (radio) radio.checked = true;
        loadProducts();
      });
      area.appendChild(chip);
    }
    currentBrands.forEach(b => {
      const chip = makeChip(b, () => {
        currentBrands = currentBrands.filter(x => x !== b);
        const checkbox = document.querySelector(`input[value="${b}"]`);
        if (checkbox) checkbox.checked = false;
        render();
      });
      area.appendChild(chip);
    });
  };

  const makeChip = (label, onRemove) => {
    const div = document.createElement('div');
    div.className = 'filter-chip';
    div.innerHTML = `<span>${label}</span><button>×</button>`;
    div.querySelector('button').onclick = onRemove;
    return div;
  };

  // Category filter
  document.querySelectorAll('input[name="cat"]').forEach(r => {
    r.addEventListener('change', () => {
      currentCat = r.value;
      pageTitle.textContent = r.value ? (catNames[r.value] || 'Products') : 'All Products';
      loadProducts();
      history.replaceState(null, '', r.value ? `?cat=${r.value}` : '?');
    });
  });

  // Brand filters
  document.querySelectorAll('#filter-brand input').forEach(cb => {
    cb.addEventListener('change', () => {
      currentBrands = [...document.querySelectorAll('#filter-brand input:checked')].map(x => x.value);
      render();
    });
  });

  // Price range
  const rangeSlider = document.getElementById('price-range');
  const rangeVal = document.getElementById('range-val');
  const priceMax = document.getElementById('price-max');

  if (rangeSlider) {
    rangeSlider.addEventListener('input', () => {
      currentMaxPrice = +rangeSlider.value;
      if (rangeVal) rangeVal.textContent = rangeSlider.value;
      if (priceMax) priceMax.value = rangeSlider.value;
      render();
    });
  }

  if (priceMax) {
    priceMax.addEventListener('input', () => {
      currentMaxPrice = +priceMax.value || 2000;
      if (rangeSlider) rangeSlider.value = currentMaxPrice;
      if (rangeVal) rangeVal.textContent = currentMaxPrice;
      render();
    });
  }

  // Sort
  const sortSelect = document.getElementById('sort-select');
  if (sortSelect) {
    sortSelect.addEventListener('change', e => {
      currentSort = e.target.value;
      loadProducts();
    });
  }

  // View toggle
  const gridBtn = document.getElementById('grid-btn');
  const listBtn = document.getElementById('list-btn');
  const productsGrid = document.getElementById('products-grid');

  if (gridBtn) {
    gridBtn.addEventListener('click', () => {
      isListView = false;
      if (productsGrid) productsGrid.classList.remove('list-view');
      gridBtn.classList.add('active');
      if (listBtn) listBtn.classList.remove('active');
    });
  }

  if (listBtn) {
    listBtn.addEventListener('click', () => {
      isListView = true;
      if (productsGrid) productsGrid.classList.add('list-view');
      if (gridBtn) gridBtn.classList.remove('active');
      listBtn.classList.add('active');
    });
  }

  // Reset filters
  const resetBtn = document.getElementById('reset-filters');
  if (resetBtn) {
    resetBtn.addEventListener('click', () => {
      currentCat = '';
      currentBrands = [];
      currentMaxPrice = 2000;
      currentQ = '';
      currentSort = 'featured';

      const allRadio = document.querySelector('input[name="cat"][value=""]');
      if (allRadio) allRadio.checked = true;

      document.querySelectorAll('#filter-brand input').forEach(c => c.checked = false);

      if (rangeSlider) rangeSlider.value = 2000;
      if (rangeVal) rangeVal.textContent = 2000;
      if (sortSelect) sortSelect.value = 'featured';

      const searchInput = document.getElementById('search-input');
      if (searchInput) searchInput.value = '';

      pageTitle.textContent = 'All Products';
      loadProducts();
      history.replaceState(null, '', '?');
    });
  }

  // Load initial products
  await loadProducts();
});
