<<<<<<< HEAD
/**
 * API Helper for N2TECH SHOP Frontend
 * Centralized API communication with auth token management
 */

const API_BASE_URL = "http://localhost:8000/api";

class APIClient {
  constructor() {
    this.token = localStorage.getItem("token") || null;
    this.user = this.getUser();
    console.log("API Client initialized. Token exists:", !!this.token);
  }

  /**
   * Make authenticated API request
   */
  async request(endpoint, options = {}) {
    const url = `${API_BASE_URL}${endpoint}`;
    const headers = {
      "Content-Type": "application/json",
      ...options.headers,
    };

    if (this.token) {
      headers.Authorization = `Bearer ${this.token}`;
    }

    try {
      const response = await fetch(url, {
        ...options,
        headers,
      });

      if (!response.ok) {
        if (response.status === 401) {
          console.warn(`Unauthorized request to ${endpoint}. Logging out.`);
          this.logout();
          throw new Error("Unauthorized - please login again");
        }
        const error = await response.json().catch(() => ({}));
        throw new Error(error.detail || `HTTP ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error(`API Error (${endpoint}):`, error);
      throw error;
    }
  }

  /**
   * Auth endpoints
   */
  async register(firstName, lastName, email, password) {
    const data = await this.request("/auth/register", {
      method: "POST",
      body: JSON.stringify({
        first_name: firstName,
        last_name: lastName,
        email,
        password,
      }),
    });
    this.setToken(data.access_token, data.user);
    return data;
  }

  async login(email, password) {
    const data = await this.request("/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    });
    this.setToken(data.access_token, data.user);
    return data;
  }

  async getMe() {
    return this.request("/auth/me");
  }

  /**
   * Product endpoints
   */
  async getProducts(params = {}) {
    const query = new URLSearchParams(params).toString();
    return this.request(`/products${query ? `?${query}` : ""}`);
  }

  async getProduct(id) {
    return this.request(`/products/${id}`);
  }

  /**
   * Cart endpoints (require auth)
   */
  async getCart() {
    return this.request("/cart");
  }

  async addToCart(productId, quantity = 1) {
    return this.request("/cart", {
      method: "POST",
      body: JSON.stringify({
        product_id: productId,
        quantity,
      }),
    });
  }

  async updateCartItem(itemId, quantity) {
    return this.request(`/cart/${itemId}`, {
      method: "PUT",
      body: JSON.stringify({ quantity }),
    });
  }

  async removeFromCart(itemId) {
    return this.request(`/cart/${itemId}`, {
      method: "DELETE",
    });
  }

  async clearCart() {
    return this.request("/cart", {
      method: "DELETE",
    });
  }

  /**
   * Token management
   */
  setToken(token, user) {
    console.log("Setting new token and user session...");
    this.token = token;
    this.user = user;
    localStorage.setItem("token", token);
    localStorage.setItem("user", JSON.stringify(user));
    
    // Force UI update globally
    if (window.UserSession) {
      console.log("Forcing UI update...");
      UserSession.updateUI();
    }
  }

  logout() {
    console.log("Clearing token and user session (Logout)...");
    this.token = null;
    this.user = null;
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    
    // Clear cart on logout
    localStorage.removeItem("n2tech-cart");
    if (window.Cart) {
      window.Cart.clear();
    }
    
    // Force UI update globally
    if (window.UserSession) {
      console.log("Forcing UI update after logout...");
      UserSession.updateUI();
    }
  }

  isAuthenticated() {
    return this.token !== null;
  }

  getUser() {
    const user = localStorage.getItem("user");
    try {
      return user ? JSON.parse(user) : null;
    } catch (e) {
      console.error("Failed to parse user from localStorage", e);
      return null;
    }
  }
}

// Create global API instance
window.API = new APIClient();
=======
/**
 * API Helper for N2TECH SHOP Frontend
 * Centralized API communication with auth token management
 */

const API_BASE_URL = "http://localhost:8000/api";

class APIClient {
  constructor() {
    this.token = localStorage.getItem("token") || null;
    this.user = this.getUser();
    console.log("API Client initialized. Token exists:", !!this.token);
  }

  /**
   * Make authenticated API request
   */
  async request(endpoint, options = {}) {
    const url = `${API_BASE_URL}${endpoint}`;
    const headers = {
      "Content-Type": "application/json",
      ...options.headers,
    };

    if (this.token) {
      headers.Authorization = `Bearer ${this.token}`;
    }

    try {
      const response = await fetch(url, {
        ...options,
        headers,
      });

      if (!response.ok) {
        if (response.status === 401) {
          console.warn(`Unauthorized request to ${endpoint}. Logging out.`);
          this.logout();
          throw new Error("Unauthorized - please login again");
        }
        const error = await response.json().catch(() => ({}));
        throw new Error(error.detail || `HTTP ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error(`API Error (${endpoint}):`, error);
      throw error;
    }
  }

  /**
   * Auth endpoints
   */
  async register(firstName, lastName, email, password) {
    const data = await this.request("/auth/register", {
      method: "POST",
      body: JSON.stringify({
        first_name: firstName,
        last_name: lastName,
        email,
        password,
      }),
    });
    this.setToken(data.access_token, data.user);
    return data;
  }

  async login(email, password) {
    const data = await this.request("/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    });
    this.setToken(data.access_token, data.user);
    return data;
  }

  async getMe() {
    return this.request("/auth/me");
  }

  /**
   * Product endpoints
   */
  async getProducts(params = {}) {
    const query = new URLSearchParams(params).toString();
    return this.request(`/products${query ? `?${query}` : ""}`);
  }

  async getProduct(id) {
    return this.request(`/products/${id}`);
  }

  /**
   * Cart endpoints (require auth)
   */
  async getCart() {
    return this.request("/cart");
  }

  async addToCart(productId, quantity = 1) {
    return this.request("/cart", {
      method: "POST",
      body: JSON.stringify({
        product_id: productId,
        quantity,
      }),
    });
  }

  async updateCartItem(itemId, quantity) {
    return this.request(`/cart/${itemId}`, {
      method: "PUT",
      body: JSON.stringify({ quantity }),
    });
  }

  async removeFromCart(itemId) {
    return this.request(`/cart/${itemId}`, {
      method: "DELETE",
    });
  }

  async clearCart() {
    return this.request("/cart", {
      method: "DELETE",
    });
  }

  /**
   * Token management
   */
  setToken(token, user) {
    console.log("Setting new token and user session...");
    this.token = token;
    this.user = user;
    localStorage.setItem("token", token);
    localStorage.setItem("user", JSON.stringify(user));
    
    // Force UI update globally
    if (window.UserSession) {
      console.log("Forcing UI update...");
      UserSession.updateUI();
    }
  }

  logout() {
    console.log("Clearing token and user session (Logout)...");
    this.token = null;
    this.user = null;
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    
    // Force UI update globally
    if (window.UserSession) {
      console.log("Forcing UI update after logout...");
      UserSession.updateUI();
    }
  }

  isAuthenticated() {
    return this.token !== null;
  }

  getUser() {
    const user = localStorage.getItem("user");
    try {
      return user ? JSON.parse(user) : null;
    } catch (e) {
      console.error("Failed to parse user from localStorage", e);
      return null;
    }
  }
}

// Create global API instance
window.API = new APIClient();
>>>>>>> cad25c1464ccaae415f8921a4a451638d87fa508
