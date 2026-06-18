import Sidebar from "../components/Sidebar";
import { useEffect, useState } from "react";
import { Navigate } from "react-router-dom";

function Admin() {
  const token = localStorage.getItem("token");
  const isAdmin = localStorage.getItem("isAdmin");

  const [usersCount, setUsersCount] = useState(0);
  const [productsCount, setProductsCount] = useState(0);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/users/stats", {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    })
      .then((res) => res.json())
      .then((data) => setUsersCount(data.users));

    fetch("http://127.0.0.1:8000/products/stats", {
      headers: {
        Authorization: `Bearer ${token}`,
      },
    })
      .then((res) => res.json())
      .then((data) => setProductsCount(data.products));
  }, [token]);

  if (!token || isAdmin !== "true") {
    return <Navigate to="/login" />;
  }

  return (
    <div style={{ display: "flex" }}>
      <Sidebar />

      <div style={{ padding: "20px", flex: 1 }}>
        <h1>Dashboard</h1>

        <div
          style={{
            display: "flex",
            gap: "20px",
            marginTop: "20px",
          }}
        >
          <div
            style={{
              border: "1px solid #ddd",
              padding: "20px",
              borderRadius: "10px",
              width: "200px",
            }}
          >
            <h3>Users</h3>
            <h1>{usersCount}</h1>
          </div>

          <div
            style={{
              border: "1px solid #ddd",
              padding: "20px",
              borderRadius: "10px",
              width: "200px",
            }}
          >
            <h3>Products</h3>
            <h1>{productsCount}</h1>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Admin;