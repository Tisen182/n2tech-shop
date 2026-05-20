// ===== HOME PAGE JS =====
document.addEventListener('DOMContentLoaded', () => {
  // Featured products - show 4 from different categories
  const featuredIds = [1, 5, 13, 16, 9, 19, 21, 23];
  const featured = featuredIds.map(id => PRODUCTS.find(p => p.id === id)).filter(Boolean);
  const featuredGrid = document.getElementById('featured-grid');
  if (featuredGrid) featured.forEach(p => featuredGrid.appendChild(buildProductCard(p)));

  // Bestsellers - sort by reviews
  const bestsellers = [...PRODUCTS].sort((a, b) => b.reviews - a.reviews).slice(0, 4);
  const bsGrid = document.getElementById('bestseller-grid');
  if (bsGrid) bestsellers.forEach(p => bsGrid.appendChild(buildProductCard(p)));

  // Add scroll reveal CSS
  const style = document.createElement('style');
  style.textContent = `
    .reveal-item { opacity:0; transform:translateY(30px); transition: opacity 0.5s ease, transform 0.5s ease; }
    .reveal-item.revealed { opacity:1; transform:translateY(0); }
  `;
  document.head.appendChild(style);
});
