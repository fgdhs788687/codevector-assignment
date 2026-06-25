import { useState, useEffect } from "react";
import axios from "axios";

const API = "https://codevector-assignment-3117.onrender.com";

export default function App() {
  const [products, setProducts] = useState([]);
  const [categories, setCategories] = useState([]);
  const [selectedCategory, setSelectedCategory] = useState("");
  const [cursor, setCursor] = useState(null);
  const [loading, setLoading] = useState(false);
  const [hasMore, setHasMore] = useState(true);

  useEffect(() => {
    axios.get(`${API}/categories`).then((res) => {
      setCategories(res.data.categories);
    });
  }, []);

  useEffect(() => {
    let ignore = false;
    setProducts([]);
    setCursor(null);
    setHasMore(true);
    if (!ignore) fetchProducts(null, selectedCategory);
    return () => { ignore = true; };
  }, [selectedCategory]);

  const fetchProducts = async (currentCursor, category) => {
    setLoading(true);
    let url = `${API}/products?limit=20`;
    if (category) url += `&category=${category}`;
    if (currentCursor) {
      url += `&cursor_created_at=${encodeURIComponent(currentCursor.created_at)}`;
      url += `&cursor_id=${currentCursor.id}`;
    }
    const res = await axios.get(url);
    setProducts((prev) => [...prev, ...res.data.products]);
    setCursor(res.data.next_cursor);
    setHasMore(res.data.next_cursor !== null);
    setLoading(false);
  };

  const loadMore = () => {
    fetchProducts(cursor, selectedCategory);
  };

  return (
    <div style={{ maxWidth: "900px", margin: "0 auto", padding: "20px", fontFamily: "sans-serif" }}>
      <h1>Product Browser</h1>

      <div style={{ marginBottom: "20px" }}>
        <select
          value={selectedCategory}
          onChange={(e) => setSelectedCategory(e.target.value)}
          style={{ padding: "8px", fontSize: "16px" }}
        >
          <option value="">All Categories</option>
          {categories.map((cat) => (
            <option key={cat} value={cat}>{cat}</option>
          ))}
        </select>
      </div>

      <table style={{ width: "100%", borderCollapse: "collapse" }}>
        <thead>
          <tr style={{ background: "#f0f0f0" }}>
            <th style={th}>ID</th>
            <th style={th}>Name</th>
            <th style={th}>Category</th>
            <th style={th}>Price</th>
          </tr>
        </thead>
        <tbody>
          {products.map((p) => (
            <tr key={p.id} style={{ borderBottom: "1px solid #eee" }}>
              <td style={td}>{p.id}</td>
              <td style={td}>{p.name}</td>
              <td style={td}>{p.category}</td>
              <td style={td}>₹{p.price}</td>
            </tr>
          ))}
        </tbody>
      </table>

      {hasMore && (
        <button
          onClick={loadMore}
          disabled={loading}
          style={{ marginTop: "20px", padding: "10px 20px", fontSize: "16px", cursor: "pointer" }}
        >
          {loading ? "Loading..." : "Load More"}
        </button>
      )}

      {!hasMore && <p style={{ marginTop: "20px", color: "gray" }}>No more products.</p>}
    </div>
  );
}

const th = { padding: "10px", textAlign: "left", borderBottom: "2px solid #ddd" };
const td = { padding: "10px" };