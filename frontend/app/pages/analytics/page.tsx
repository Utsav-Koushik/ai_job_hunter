'use client';

import { useState, useEffect } from 'react';
import { apiClient } from '@/app/services/apiClient';
import {
  TrendingUp,
  BarChart3,
  PieChart,
  Target,
  Loader,
} from 'lucide-react';
import { toast } from 'react-toastify';

export default function AnalyticsPage() {
  const [stats, setStats] = useState<any>(null);
  const [isLoading, setIsLoading] = useState(true);
  const userId = 1;

  useEffect(() => {
    fetchAnalytics();
  }, []);

  const fetchAnalytics = async () => {
    try {
      const data = await apiClient.getDashboard(userId);
      setStats(data);
    } catch (error) {
      toast.error('Failed to load analytics');
      console.error(error);
    } finally {
      setIsLoading(false);
    }
  };

  const StatCard = ({ label, value, unit = '', icon: Icon }: any) => (
    <div className="card">
      <div className="flex items-start justify-between">
        <div>
          <p className="text-gray-600 text-sm font-medium">{label}</p>
          <p className="text-3xl font-bold text-gray-900 mt-2">
            {typeof value === 'number' ? value.toFixed(1) : value}
            {unit && <span className="text-lg text-gray-500"> {unit}</span>}
          </p>
        </div>
        <Icon className="text-blue-600" size={32} />
      </div>
    </div>
  );

  return (
    <div className="max-w-7xl mx-auto px-4 py-12">
      {/* Header */}
      <div className="mb-12">
        <h1 className="text-4xl font-bold text-gray-900">Analytics & Reports</h1>
        <p className="text-gray-600 mt-2">Track your job search performance</p>
      </div>

      {/* Loading State */}
      {isLoading ? (
        <div className="flex justify-center items-center h-64">
          <Loader size={32} className="animate-spin text-blue-600" />
        </div>
      ) : (
        <>
          {/* Key Metrics */}
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-12">
            <StatCard
              label="Total Applications"
              value={stats?.application_stats?.total_applications || 0}
              icon={BarChart3}
            />
            <StatCard
              label="Responses Received"
              value={stats?.response_rate?.responses || 0}
              icon={Target}
            />
            <StatCard
              label="Response Rate"
              value={stats?.response_rate?.response_rate || 0}
              unit="%"
              icon={TrendingUp}
            />
            <StatCard
              label="Avg ATS Score"
              value={stats?.ats_analytics?.average_score || 0}
              unit="%"
              icon={PieChart}
            />
          </div>

          {/* ATS Analytics */}
          {stats?.ats_analytics && (
            <div className="card mb-12">
              <h2 className="text-2xl font-bold text-gray-900 mb-6">ATS Score Distribution</h2>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
                <div className="bg-blue-50 p-6 rounded-lg">
                  <p className="text-gray-600 text-sm font-medium mb-2">Highest Score</p>
                  <p className="text-3xl font-bold text-blue-600">
                    {stats.ats_analytics.highest_score?.toFixed(1)}%
                  </p>
                </div>
                <div className="bg-green-50 p-6 rounded-lg">
                  <p className="text-gray-600 text-sm font-medium mb-2">Average Score</p>
                  <p className="text-3xl font-bold text-green-600">
                    {stats.ats_analytics.average_score?.toFixed(1)}%
                  </p>
                </div>
                <div className="bg-purple-50 p-6 rounded-lg">
                  <p className="text-gray-600 text-sm font-medium mb-2">Total Scored</p>
                  <p className="text-3xl font-bold text-purple-600">
                    {stats.ats_analytics.total_scored || 0}
                  </p>
                </div>
              </div>
            </div>
          )}

          {/* Applications Status */}
          {stats?.application_stats?.by_status && (
            <div className="card">
              <h2 className="text-2xl font-bold text-gray-900 mb-6">Applications by Status</h2>
              <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                {Object.entries(stats.application_stats.by_status).map(([status, count]: any) => (
                  <div key={status} className="bg-gray-50 p-4 rounded-lg text-center">
                    <p className="text-gray-600 text-sm font-medium capitalize">{status}</p>
                    <p className="text-2xl font-bold text-gray-900 mt-2">{count}</p>
                  </div>
                ))}
              </div>
            </div>
          )}
        </>
      )}
    </div>
  );
}
