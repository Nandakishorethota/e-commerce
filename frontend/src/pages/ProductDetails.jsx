// src/pages/ProductDetails.jsx

import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";

function ProductDetails() {
  const { id } = useParams();

  const [product, setProduct] = useState(null);

  useEffect(() => {
    fetch(`http://127.0.0.1:8000/products/${id}`)
      .then((res) => res.json())
      .then((data) => setProduct(data));
  }, [id]);

  if (!product) {
    return <h2 className="p-6">Loading...</h2>;
  }

  return (
    <div className="max-w-6xl mx-auto p-6">
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="md:col-span-1">
          <img
            src={product.image_url}
            alt={product.name}
            className="w-full rounded-lg shadow"
          />
        </div>

        <div className="md:col-span-2">
          <h1 className="text-2xl font-bold mb-2">{product.name}</h1>

          <p className="text-gray-700 mb-4">{product.description}</p>

          <h2 className="text-xl text-indigo-600 font-semibold mb-2">₹{product.price}</h2>

          <p className="mb-4 text-sm text-gray-600">
            {product.stock > 0 ? `Stock: ${product.stock}` : "Out of Stock"}
          </p>

          <button className="bg-indigo-600 text-white px-4 py-2 rounded hover:bg-indigo-500">
            Add To Cart
          </button>
        </div>
      </div>
    </div>
  );
}

export default ProductDetails;