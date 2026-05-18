"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { Button } from "@/components/ui/button";
import apiClient from "@/lib/api-client";

export default function DashboardPage() {
  const router = useRouter();
  const [user, setUser] = useState<any>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchUser = async () => {
      try {
        const token = localStorage.getItem("access_token");
        if (!token) {
          router.push("/login");
          return;
        }
        const res = await apiClient.get("/auth/me");
        setUser(res.data);
      } catch (err) {
        router.push("/login");
      } finally {
        setLoading(false);
      }
    };
    fetchUser();
  }, [router]);

  const handleLogout = () => {
    localStorage.removeItem("access_token");
    router.push("/login");
  };

  if (loading) return <div>Loading...</div>;

  return (
    <div className="min-h-screen bg-gray-50">
      <nav className="bg-white shadow px-8 py-4 flex justify-between items-center">
        <h1 className="text-2xl font-bold text-blue-600">Dashboard</h1>
        <Button onClick={handleLogout} variant="outline">Logout</Button>
      </nav>

      <div className="max-w-7xl mx-auto px-8 py-12">
        <h2 className="text-3xl font-bold mb-8">Welcome, {user?.name}!</h2>

        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
          {[
            { label: "Upload Resume", href: "/resume" },
            { label: "Search Jobs", href: "/jobs" },
            { label: "Applications", href: "/applications" },
            { label: "Analytics", href: "/analytics" },
          ].map((item) => (
            <div key={item.label} className="bg-white rounded-lg p-6 shadow hover:shadow-lg transition">
              <h3 className="text-lg font-semibold mb-4">{item.label}</h3>
              <Button className="w-full">Go to {item.label}</Button>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
