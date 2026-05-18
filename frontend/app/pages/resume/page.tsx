'use client';

import { useState, useRef } from 'react';
import { apiClient } from '@/app/services/apiClient';
import { Upload, FileText, Download, Loader, Check } from 'lucide-react';
import { toast } from 'react-toastify';

interface Resume {
  id: number;
  filename: string;
  is_master: boolean;
  created_at: string;
}

export default function ResumePage() {
  const [resumes, setResumes] = useState<Resume[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [isUploading, setIsUploading] = useState(false);
  const fileInputRef = useRef<HTMLInputElement>(null);
  const userId = 1;

  const handleFileSelect = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;

    // Validate file type
    const validTypes = ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'];
    if (!validTypes.includes(file.type)) {
      toast.error('Please upload a PDF or Word document');
      return;
    }

    setIsUploading(true);
    try {
      const data = await apiClient.uploadResume(file, userId);
      toast.success('Resume uploaded successfully!');
      // Refresh resumes list
      await fetchResumes();
      if (fileInputRef.current) fileInputRef.current.value = '';
    } catch (error) {
      toast.error('Failed to upload resume');
      console.error(error);
    } finally {
      setIsUploading(false);
    }
  };

  const fetchResumes = async () => {
    setIsLoading(true);
    try {
      const data = await apiClient.listResumes(userId);
      setResumes(data.resumes || []);
    } catch (error) {
      toast.error('Failed to load resumes');
      console.error(error);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 py-12">
      {/* Header */}
      <div className="mb-12">
        <h1 className="text-4xl font-bold text-gray-900">Resume Management</h1>
        <p className="text-gray-600 mt-2">Upload and manage your resumes for ATS optimization</p>
      </div>

      {/* Upload Section */}
      <div className="card mb-12">
        <h2 className="text-2xl font-bold text-gray-900 mb-6">Upload Resume</h2>
        <div className="border-2 border-dashed border-gray-300 rounded-lg p-8 text-center cursor-pointer hover:border-blue-500 transition-colors"
          onClick={() => fileInputRef.current?.click()}
        >
          <Upload className="mx-auto text-gray-400 mb-4" size={48} />
          <h3 className="text-lg font-semibold text-gray-900">
            {isUploading ? 'Uploading...' : 'Drop your resume or click to upload'}
          </h3>
          <p className="text-gray-600 mt-2">Supported formats: PDF, Word (DOCX)</p>
          <p className="text-sm text-gray-500 mt-1">Maximum file size: 10MB</p>
          <input
            ref={fileInputRef}
            type="file"
            onChange={handleFileSelect}
            accept=".pdf,.docx,.doc"
            className="hidden"
            disabled={isUploading}
          />
        </div>
      </div>

      {/* Resumes List */}
      <div className="card">
        <h2 className="text-2xl font-bold text-gray-900 mb-6">Your Resumes</h2>

        {isLoading ? (
          <div className="flex justify-center py-8">
            <Loader size={32} className="animate-spin text-blue-600" />
          </div>
        ) : resumes.length === 0 ? (
          <div className="text-center py-8">
            <FileText size={48} className="mx-auto text-gray-400 mb-4" />
            <p className="text-gray-600">No resumes uploaded yet</p>
            <p className="text-sm text-gray-500 mt-2">Upload your first resume to get started</p>
          </div>
        ) : (
          <div className="space-y-4">
            {resumes.map((resume) => (
              <div key={resume.id} className="flex items-center justify-between p-4 bg-gray-50 rounded-lg border border-gray-200">
                <div className="flex items-center gap-4">
                  <FileText className="text-blue-600" size={24} />
                  <div>
                    <h3 className="font-semibold text-gray-900">{resume.filename}</h3>
                    <p className="text-sm text-gray-600">
                      Uploaded: {new Date(resume.created_at).toLocaleDateString()}
                    </p>
                  </div>
                  {resume.is_master && (
                    <div className="badge badge-success ml-auto">Master Resume</div>
                  )}
                </div>
                <div className="flex gap-2">
                  <button className="btn btn-secondary btn-sm">
                    <Download size={16} />
                    Download
                  </button>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
}
