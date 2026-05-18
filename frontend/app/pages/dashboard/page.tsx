'use client';

import { useState, useEffect } from 'react';
import { apiClient } from '@/app/services/apiClient';
import {
  Briefcase,
  CheckCircle,
  Clock,
  TrendingUp,
  FileText,
  Search,
  Zap,
} from 'lucide-react';
import { toast } from 'react-toastify';

interface DashboardStats {
  application_stats?: {
    total_applications: number;
    by_status: Record<string, number>;
  };
  ats_analytics?: {
    average_score: number;
    highest_score: number;
  };
  response_rate?: {
    responses: number;
    response_rate: number;
  };
}

export default function DashboardPage() {
  const [stats, setStats] = useState<DashboardStats | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const userId = 1; // In real app, get from auth store

  useEffect(() => {
    fetchDashboard();
  }, []);

  const fetchDashboard = async () => {
    try {
      const data = await apiClient.getDashboard(userId);
      setStats(data);
    } catch (error) {
      toast.error('Failed to load dashboard');
      console.error(error);
    } finally {
      setIsLoading(false);
    }
  };

  const StatCard = ({ icon: Icon, label, value, unit = '' }: any) => (
    <div className="card">
      <div className="flex items-start justify-between">
        <div>
          <p className="text-gray-600 text-sm font-medium">{label}</p>
          <p className="text-3xl font-bold text-gray-900 mt-2">
            {value}
            {unit && <span className="text-lg text-gray-500"> {unit}</span>}
          </p>
        </div>
        <div className="p-3 bg-blue-100 rounded-lg">
          <Icon className="text-blue-600" size={24} />
        </div>
      </div>
    </div>
  );

  return (
    <div className="max-w-7xl mx-auto px-4 py-12">
      {/* Header */}
      <div className="mb-12">
        <h1 className="text-4xl font-bold text-gray-900">Dashboard</h1>
        <p className="text-gray-600 mt-2">Welcome to AI Job Hunter Pro</p>
      </div>

      {/* Loading State */}
      {isLoading ? (
        <div className="flex justify-center items-center h-64">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600"></div>
        </div>
      ) : (
        <>
          {/* Stats Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-12">
            <StatCard
              icon={Briefcase}
              label="Total Applications"
              value={stats?.application_stats?.total_applications || 0}
            />
            <StatCard
              icon={CheckCircle}
              label="Positive Responses"
              value={stats?.response_rate?.responses || 0}
            />
            <StatCard
              icon={TrendingUp}
              label="Avg ATS Score"
              value={(stats?.ats_analytics?.average_score || 0).toFixed(0)}
              unit="%"
            />
            <StatCard
              icon={FileText}
              label="Response Rate"
              value={(stats?.response_rate?.response_rate || 0).toFixed(1)}
              unit="%"
            />
          </div>

          {/* Quick Actions */}
          <div className="mb-12">
            <h2 className="text-2xl font-bold text-gray-900 mb-6">Quick Actions</h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
              <div className="card cursor-pointer hover:shadow-lg transition-shadow">
                <div className="flex items-center gap-4">
                  <div className="p-3 bg-green-100 rounded-lg">
                    <Search className="text-green-600" size={24} />
                  </div>
                  <div>
                    <h3 className="font-semibold text-gray-900">Search Jobs</h3>
                    <p className="text-sm text-gray-600">Find matching opportunities</p>
                  </div>
                </div>
              </div>

              <div className="card cursor-pointer hover:shadow-lg transition-shadow">
                <div className="flex items-center gap-4">
                  <div className="p-3 bg-purple-100 rounded-lg">
                    <FileText className="text-purple-600" size={24} />
                  </div>
                  <div>
                    <h3 className="font-semibold text-gray-900">Upload Resume</h3>
                    <p className="text-sm text-gray-600">Manage your resumes</p>
                  </div>
                </div>
              </div>

              <div className="card cursor-pointer hover:shadow-lg transition-shadow">
                <div className="flex items-center gap-4">
                  <div className="p-3 bg-orange-100 rounded-lg">
                    <Zap className="text-orange-600" size={24} />
                  </div>
                  <div>
                    <h3 className="font-semibold text-gray-900">Auto Apply</h3>
                    <p className="text-sm text-gray-600">Bulk apply to jobs</p>
                  </div>
                </div>
              </div>
            </div>
          </div>

          {/* Applications Status */}
          {stats?.application_stats?.by_status && (
            <div className="mb-12">
              <h2 className="text-2xl font-bold text-gray-900 mb-6">Applications by Status</h2>
              <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                {Object.entries(stats.application_stats.by_status).map(([status, count]) => (
                  <div key={status} className="card">
                    <p className="text-gray-600 text-sm font-medium capitalize">{status}</p>
                    <p className="text-2xl font-bold text-gray-900 mt-2">{count}</p>
                  </div>
                ))}
              </div>
            </div>
          )}

          {/* Recent Activity */}
          <div className="card">
            <h2 className="text-xl font-bold text-gray-900 mb-6">Recent Activity</h2>
            <div className="space-y-4">
              <p className="text-gray-600">No recent activity yet. Start by searching for jobs!</p>
            </div>
          </div>
        </>
      )}
    </div>
  );
}
