"use client";

import Link from "next/link";
import { Button } from "@/components/ui/button";

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      <nav className="flex justify-between items-center px-8 py-6 max-w-7xl mx-auto">
        <h1 className="text-2xl font-bold text-blue-600">AI Job Hunter</h1>
        <div className="flex gap-4">
          <Link href="/login">
            <Button variant="outline">Login</Button>
          </Link>
          <Link href="/register">
            <Button>Sign Up</Button>
          </Link>
        </div>
      </nav>

      <div className="max-w-7xl mx-auto px-8 py-20">
        <div className="text-center">
          <h2 className="text-5xl font-bold text-gray-900 mb-4">
            Your AI-Powered Job Search Companion
          </h2>
          <p className="text-xl text-gray-600 mb-8">
            Upload your resume, get AI-powered insights, and land your dream job faster
          </p>
          <div className="flex gap-4 justify-center">
            <Link href="/register">
              <Button size="lg">Get Started Free</Button>
            </Link>
            <Button size="lg" variant="outline">Learn More</Button>
          </div>
        </div>

        <div className="grid md:grid-cols-3 gap-8 mt-20">
          {[
            { title: "Resume Optimization", desc: "AI-powered resume enhancement" },
            { title: "ATS Scoring", desc: "Know your resume's ATS compatibility" },
            { title: "Job Matching", desc: "Get personalized job recommendations" },
          ].map((feature) => (
            <div key={feature.title} className="bg-white rounded-lg p-8 shadow-lg">
              <h3 className="text-xl font-bold mb-2">{feature.title}</h3>
              <p className="text-gray-600">{feature.desc}</p>
            </div>
          ))}
        </div>
      </div>
    </div>
  );
}
