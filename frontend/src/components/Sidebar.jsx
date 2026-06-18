import { Link } from "react-router-dom";

function Sidebar() {
  return (
    <aside className="w-64 min-h-screen bg-slate-800 text-white p-6">
      <h2 className="text-xl font-semibold mb-4">Admin Panel</h2>

      <ul className="space-y-2">
        <li>
          <Link to="/admin" className="block py-2 px-3 rounded hover:bg-slate-700">
            Dashboard
          </Link>
        </li>

        <li>
          <Link to="/admin/users" className="block py-2 px-3 rounded hover:bg-slate-700">
            Users
          </Link>
        </li>

        <li>
          <Link to="/admin/products" className="block py-2 px-3 rounded hover:bg-slate-700">
            Products
          </Link>
        </li>
      </ul>
    </aside>
  );
}

export default Sidebar;