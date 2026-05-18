import axios, { AxiosInstance } from 'axios';

const API_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';

class ApiClient {
  private client: AxiosInstance;

  constructor() {
    this.client = axios.create({
      baseURL: API_URL,
      headers: {
        'Content-Type': 'application/json',
      },
    });

    // Add token to requests
    this.client.interceptors.request.use((config) => {
      const token = localStorage.getItem('token');
      if (token) {
        config.headers.Authorization = `Bearer ${token}`;
      }
      return config;
    });
  }

  // Auth
  async register(name: string, email: string, password: string) {
    const response = await this.client.post('/auth/register', {
      name,
      email,
      password,
    });
    return response.data;
  }

  async login(email: string, password: string) {
    const response = await this.client.post('/auth/login', {
      email,
      password,
    });
    return response.data;
  }

  // Resume
  async uploadResume(file: File, userId: number) {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('user_id', userId.toString());

    const response = await this.client.post('/resume/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' },
    });
    return response.data;
  }

  async generateResume(resumeId: number, jobId: number) {
    const response = await this.client.post('/resume/generate', {
      resume_id: resumeId,
      job_id: jobId,
    });
    return response.data;
  }

  async listResumes(userId: number) {
    const response = await this.client.get(`/resume/list/${userId}`);
    return response.data;
  }

  // Jobs
  async searchJobs(query: string, source: string = 'linkedin', limit: number = 10) {
    const response = await this.client.post(
      `/jobs/search?query=${query}&source=${source}&limit=${limit}`
    );
    return response.data;
  }

  async listJobs(skip: number = 0, limit: number = 20) {
    const response = await this.client.get(`/jobs?skip=${skip}&limit=${limit}`);
    return response.data;
  }

  async getJob(jobId: number) {
    const response = await this.client.get(`/jobs/${jobId}`);
    return response.data;
  }

  // AI Features
  async matchJobDescription(resumeId: number, jobId: number) {
    const response = await this.client.post('/ai/match-jd', {
      resume_id: resumeId,
      job_id: jobId,
    });
    return response.data;
  }

  async generateInterviewQuestions(jobId: number, userId: number, numQuestions: number = 10) {
    const response = await this.client.post('/ai/interview-questions', {
      job_id: jobId,
      user_id: userId,
      num_questions: numQuestions,
    });
    return response.data;
  }

  async generateCoverLetter(jobId: number, userId: number) {
    const response = await this.client.post('/ai/cover-letter', {
      job_id: jobId,
      user_id: userId,
    });
    return response.data;
  }

  async generateRecruiterMessage(jobId: number, userId: number) {
    const response = await this.client.post(
      `/ai/recruiter-message?job_id=${jobId}&user_id=${userId}`
    );
    return response.data;
  }

  async getInterviewFeedback(question: string, answer: string) {
    const response = await this.client.post('/ai/interview-feedback', {
      question,
      answer,
    });
    return response.data;
  }

  // Applications
  async createApplication(userId: number, jobId: number, resumeVersionId?: number) {
    const response = await this.client.post('/applications', {
      user_id: userId,
      job_id: jobId,
      resume_version_id: resumeVersionId,
    });
    return response.data;
  }

  async listApplications(userId: number, status?: string) {
    const response = await this.client.get(
      `/applications?user_id=${userId}${status ? `&status=${status}` : ''}`
    );
    return response.data;
  }

  async getApplication(applicationId: number) {
    const response = await this.client.get(`/applications/${applicationId}`);
    return response.data;
  }

  async updateApplication(applicationId: number, data: any) {
    const response = await this.client.patch(`/applications/${applicationId}`, data);
    return response.data;
  }

  // Automation
  async autoApply(userId: number, jobId: number, resumeVersionId: number) {
    const response = await this.client.post('/automation/apply', {
      user_id: userId,
      job_id: jobId,
      resume_version_id: resumeVersionId,
    });
    return response.data;
  }

  async getAutomationLogs(userId: number, skip: number = 0, limit: number = 20) {
    const response = await this.client.get(
      `/automation/logs/${userId}?skip=${skip}&limit=${limit}`
    );
    return response.data;
  }

  // Analytics
  async getDashboard(userId: number) {
    const response = await this.client.get(`/analytics/dashboard/${userId}`);
    return response.data;
  }

  async getApplicationStats(userId: number) {
    const response = await this.client.get(`/analytics/applications/${userId}`);
    return response.data;
  }

  async getAtsAnalytics(userId: number) {
    const response = await this.client.get(`/analytics/ats/${userId}`);
    return response.data;
  }

  async getResponseRate(userId: number) {
    const response = await this.client.get(`/analytics/response-rate/${userId}`);
    return response.data;
  }

  async analyzeSkillGap(userId: number, resumeId: number) {
    const response = await this.client.post('/analytics/skill-gap', {
      user_id: userId,
      resume_id: resumeId,
    });
    return response.data;
  }
}

export const apiClient = new ApiClient();
