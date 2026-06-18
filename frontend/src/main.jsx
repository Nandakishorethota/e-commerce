import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import { BrowserRouter, Routes, Route } from 'react-router-dom'

import './index.css'
import Home from './pages/Home.jsx'
import Layout from './pages/Layout.jsx'
import Admin from './pages/Admin.jsx'
import Users from './pages/Users.jsx'
import Products from './pages/Products.jsx'
import Login from "./pages/Login.jsx";
import Signup from "./pages/Signup.jsx";
import ProductDetails from "./pages/ProductDetails";
import CreateProduct from "./pages/CreateProduct";
import AdminProducts from "./pages/AdminProducts";

createRoot(document.getElementById('root')).render(
  <StrictMode>
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<Layout />}>
          <Route index element={<Home />} />
          <Route path="/Admin" element={<Admin />} />
          <Route path= "/admin/users" element={<Users />} />
          <Route path="/admin/products" element={<Products />} />
          <Route path="/signup" element={<Signup />} />
          <Route path="/login" element={<Login />} />
          <Route path="/products" element={<Products />} />
          <Route path="/products/:id"element={<ProductDetails />} />
          <Route path="/admin/products/create"element={<CreateProduct />} />
          <Route path="/admin/products" element={<AdminProducts />} />
        </Route>
      </Routes>
    </BrowserRouter>
  </StrictMode>
)