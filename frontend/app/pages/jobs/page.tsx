'use client';

import { useState } from 'react';
import { apiClient } from '@/app/services/apiClient';
import { Search, MapPin, DollarSign, Briefcase, Loader } from 'lucide-react';
import { toast } from 'react-toastify';

interface Job {
  id: number;
  title: string;
  company: string;
  location: string;
  salary_min?: number;
  salary_max?: number;
  remote: boolean;
  job_url: string;
}

export default function JobsPage() {
  const [query, setQuery] = useState('');
  const [source, setSource] = useState('linkedin');
  const [jobs, setJobs] = useState<Job[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [searched, setSearched] = useState(false);

  const handleSearch = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!query.trim()) {
      toast.warning('Please enter a search query');
      return;
    }

    setIsLoading(true);
    try {
      const data = await apiClient.searchJobs(query, source, 20);
      setJobs(data.jobs || []);
      setSearched(true);
      toast.success(`Found ${data.count} jobs!`);
    } catch (error) {
      toast.error('Failed to search jobs');
      console.error(error);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 py-12">
      {/* Header */}
      <div className="mb-12">
        <h1 className="text-4xl font-bold text-gray-900">Job Search</h1>
        <p className="text-gray-600 mt-2">Search and apply to jobs across multiple platforms</p>
      </div>

      {/* Search Form */}
      <form onSubmit={handleSearch} className="mb-12 card">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div className="md:col-span-2">
            <label className="block text-sm font-medium text-gray-700 mb-2">Job Title or Keyword</label>
            <div className="relative">
              <Search className="absolute left-3 top-3 text-gray-400" size={20} />
              <input
                type="text"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="Python Developer, React Engineer..."
                className="input pl-10"
              />
            </div>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">Platform</label>
            <select
              value={source}
              onChange={(e) => setSource(e.target.value)}
              className="input"
            >
              <option value="linkedin">LinkedIn</option>
              <option value="naukri">Naukri</option>
              <option value="indeed">Indeed</option>
              <option value="wellfound">Wellfound</option>
            </select>
          </div>

          <div className="flex items-end">
            <button
              type="submit"
              disabled={isLoading}
              className="btn btn-primary w-full flex items-center justify-center gap-2"
            >
              {isLoading ? (
                <>
                  <Loader size={20} className="animate-spin" />
                  Searching...
                </>
              ) : (
                <>
                  <Search size={20} />
                  Search
                </>
              )}
            </button>
          </div>
        </div>
      </form>

      {/* Results */}
      {searched ? (
        <>
          <div className="mb-6">
            <h2 className="text-2xl font-bold text-gray-900">
              Results ({jobs.length} jobs found)
            </h2>
          </div>

          {jobs.length === 0 ? (
            <div className="card text-center py-12">
              <Briefcase size={48} className="mx-auto text-gray-400 mb-4" />
              <p className="text-gray-600">No jobs found. Try a different search.</p>
            </div>
          ) : (
            <div className="space-y-4">
              {jobs.map((job) => (
                <div key={job.id} className="card hover:shadow-lg transition-shadow">
                  <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
                    <div className="md:col-span-2">
                      <h3 className="text-lg font-bold text-gray-900">{job.title}</h3>
                      <p className="text-gray-600">{job.company}</p>
                      <div className="flex items-center gap-4 mt-3 text-sm text-gray-600">
                        <div className="flex items-center gap-1">
                          <MapPin size={16} />
                          {job.location}
                        </div>
                        {job.remote && (
                          <div className="badge badge-primary">Remote</div>
                        )}
                      </div>
                    </div>

                    <div>
                      {job.salary_min && job.salary_max ? (
                        <div className="flex items-center gap-2">
                          <DollarSign size={16} className="text-green-600" />
                          <div>
                            <p className="font-semibold text-gray-900">
                              ${job.salary_min / 1000}K - ${job.salary_max / 1000}K
                            </p>
                          </div>
                        </div>
                      ) : (
                        <p className="text-gray-500">Salary not specified</p>
                      )}
                    </div>

                    <div className="flex items-center justify-end gap-2">
                      <a
                        href={job.job_url}
                        target="_blank"
                        rel="noopener noreferrer"
                        className="btn btn-primary btn-sm"
                      >
                        View
                      </a>
                      <button className="btn btn-secondary btn-sm">
                        Apply
                      </button>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </>
      ) : (
        <div className="card text-center py-16">
          <Search size={48} className="mx-auto text-gray-400 mb-4" />
          <p className="text-gray-600 text-lg">Enter a search query to find jobs</p>
        </div>
      )}
    </div>
  );
}
