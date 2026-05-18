export interface User {
  id: string;
  email: string;
  name: string;
  created_at: string;
}

export interface Job {
  id: string;
  title: string;
  company: string;
  description: string;
  salary_min?: number;
  salary_max?: number;
  location: string;
  job_type: string;
  url?: string;
}

export interface Resume {
  id: string;
  user_id: string;
  file_path: string;
  file_name: string;
  ats_score?: number;
  created_at: string;
}

export interface Application {
  id: string;
  job_id: string;
  user_id: string;
  status: "applied" | "interview" | "offer" | "rejected";
  created_at: string;
}
