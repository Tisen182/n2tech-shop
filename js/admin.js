document.addEventListener('DOMContentLoaded', async () => {
    console.log("admin.js: DOMContentLoaded");
    const productsList = document.getElementById('products-list');
    
    // Check if user is logged in and is admin
    const user = JSON.parse(localStorage.getItem('user'));
    console.log("admin.js: user =", user);
    
    if (!user || user.role !== 'admin') {
        console.warn("admin.js: Unauthorized - redirecting to login");
        window.location.href = 'login.html';
        return;
    }

    async function loadProducts() {
        console.log("admin.js: loading products from", `${API_BASE_URL}/products`);
        try {
            const response = await fetch(`${API_BASE_URL}/products`);
            if (!response.ok) {
                console.error("Fetch failed:", response.status, await response.text());
                alert('Failed to load products');
                return;
            }
            const products = await response.json();
            productsList.innerHTML = '';
            products.forEach(product => {
                const card = buildProductCard(product);
                
                // Disable the default redirect to product detail
                card.onclick = null;
                card.style.cursor = 'default';

                // Replace the '+ Add' button with Admin controls
                const footer = card.querySelector('.product-footer');
                footer.innerHTML = `
                  <button class="btn btn-sm btn-outline" onclick="editProduct(${product.id})">Edit</button>
                  <button class="btn btn-sm" style="background:var(--red); color:#fff;" onclick="deleteProduct(${product.id})">Delete</button>
                `;
                productsList.appendChild(card);
            });
        } catch (err) {
            console.error("admin.js: fetch error =", err);
        }
    }
    // ... (rest of the file)

    window.deleteProduct = async (id) => {
        if (!confirm('Are you sure you want to delete this product?')) return;
        
        const token = localStorage.getItem('token');
        const response = await fetch(`${API_BASE_URL}/products/${id}`, {
            method: 'DELETE',
            headers: {
                'Authorization': `Bearer ${token}`
            }
        });

        if (response.ok) {
            loadProducts();
        } else {
            console.error("Delete failed:", response.status, await response.text());
            alert('Failed to delete product');
        }
    };

    window.openProductModal = (product = null) => {
        const modal = document.getElementById('product-modal');
        document.getElementById('modal-title').textContent = product ? 'Edit Product' : 'Add Product';
        
        document.getElementById('product-id').value = product ? product.id : '';
        document.getElementById('product-name').value = product ? product.name : '';
        document.getElementById('product-brand').value = product ? product.brand : '';
        document.getElementById('product-category').value = product ? product.category : '';
        document.getElementById('product-price').value = product ? product.price : '';
        document.getElementById('product-description').value = product ? product.description : '';
        document.getElementById('product-long-description').value = product ? (product.long_description || '') : '';
        document.getElementById('product-features').value = product && product.features ? product.features.join(', ') : '';
        document.getElementById('product-specs').value = product && product.specs ? JSON.stringify(product.specs, null, 2) : '';
        
        modal.classList.remove('hidden');
    };

    window.closeModal = () => {
        document.getElementById('product-modal').classList.add('hidden');
    };

    document.getElementById('product-form').onsubmit = async (e) => {
        e.preventDefault();
        const id = document.getElementById('product-id').value;
        const fileInput = document.getElementById('product-img-file');
        
        // Placeholder image handling logic
        const imgPath = fileInput.files.length > 0 ? `images/${fileInput.files[0].name}` : 'images/placeholder.svg';

        const data = {
            name: document.getElementById('product-name').value,
            brand: document.getElementById('product-brand').value,
            category: document.getElementById('product-category').value,
            price: parseFloat(document.getElementById('product-price').value),
            img: imgPath,
            description: document.getElementById('product-description').value,
            long_description: document.getElementById('product-long-description').value,
            features: document.getElementById('product-features').value.split(',').map(s => s.trim()).filter(s => s),
            specs: JSON.parse(document.getElementById('product-specs').value || '{}')
        };

        const method = id ? 'PUT' : 'POST';
        const url = id ? `${API_BASE_URL}/products/${id}` : `${API_BASE_URL}/products`;
        
        const response = await fetch(url, {
            method,
            headers: { 'Content-Type': 'application/json', 'Authorization': `Bearer ${localStorage.getItem('token')}` },
            body: JSON.stringify(data)
        });

        if (response.ok) {
            closeModal();
            loadProducts();
        } else {
            console.error("Save failed:", await response.text());
            alert('Failed to save product. Check console for details.');
        }
    };

    window.editProduct = async (id) => {
        const response = await fetch(`${API_BASE_URL}/products/${id}`);
        const product = await response.json();
        openProductModal(product);
    };

    loadProducts();
});
