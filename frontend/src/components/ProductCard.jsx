// src/components/ProductCard.jsx

import { Link } from "react-router-dom";

function ProductCard({ product }) {
  return (
    <div className="border rounded-lg p-4 w-64 bg-white shadow-sm">
      <img
        src={product.image_url}
        alt={product.name}
        className="w-full h-48 object-cover rounded-md mb-3"
      />

      <h3 className="font-semibold text-lg mb-1">
        {product.name}
      </h3>

      <p className="text-indigo-600 font-bold mb-1">₹{product.price}</p>

      <p className="text-sm text-gray-600 mb-3">
        {product.stock > 0 ? `Stock: ${product.stock}` : "Out of Stock"}
      </p>

      <Link
        to={`/products/${product.id}`}
        className="inline-block bg-gray-800 text-white px-3 py-1 rounded hover:bg-gray-700 text-sm"
      >
        View Product
      </Link>
    </div>
  );
}

export default ProductCard;