import { Link } from "react-router-dom";

export default function Home() {
    return (
        <main className="min-h-screen flex items-center justify-center bg-gray-50">
            <div className="max-w-4xl mx-auto p-8 text-center">
                <h1 className="text-4xl font-extrabold mb-4">Welcome to MyApp</h1>

                <p className="text-gray-600 mb-6">
                    Browse and manage products effortlessly. Sign up to create and manage your own products.
                </p>

                <div className="flex justify-center gap-4">
                    <Link to="/products" className="bg-indigo-600 text-white px-5 py-3 rounded-md hover:bg-indigo-500">
                        Browse Products
                    </Link>

                    <Link to="/signup" className="border border-indigo-600 text-indigo-600 px-5 py-3 rounded-md hover:bg-indigo-50">
                        Create Account
                    </Link>
                </div>
            </div>
        </main>
    );
}

 