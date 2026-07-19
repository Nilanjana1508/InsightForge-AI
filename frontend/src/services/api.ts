const BASE_URL = "http://localhost:8000";

// TypeScript interfaces for API responses
interface Session {
  id: number;
  project_name: string;
  description?: string;
  analysis_type: string;
  priority: string;
  status: string;
  uploaded_file_name?: string;
  uploaded_file_type?: string;
  extracted_text?: string;
  analysis_result?: object | string;
  error_message?: string;
  created_at: string;
  updated_at: string;
  analysis_completed_at?: string;
}

interface AnalysisResponse {
  summary: string;
  overall_sentiment: {
    positive: number;
    neutral: number;
    negative: number;
  };
  themes: string[];
  pain_points: string[];
  personas: string[];
  feature_requests: string[];
  recommendations: string[];
}

interface ChatResponse {
  answer: string;
}

interface ReportResponse {
  report: string;
}

interface UploadResponse {
  document_id: number;
  session_id: number;
  filename: string;
  file_type: string;
  file_size: number;
  upload_time: string;
}

interface LoginResponse {
  success: boolean;
  message: string;
  user_id?: number;
}

interface SignupResponse {
  success: boolean;
  message: string;
  user_id?: number;
}

interface ChangePasswordResponse {
  success: boolean;
  message: string;
}

// Helper function to handle API responses
async function handleResponse<T>(response: Response): Promise<T> {
  if (!response.ok) {
    const errorText = await response.text();
    throw new Error(`API Error (${response.status}): ${errorText}`);
  }
  return response.json() as Promise<T>;
}

/**
 * Login with email and password
 */
export async function login(email: string, password: string): Promise<LoginResponse> {
  const response = await fetch(`${BASE_URL}/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email, password }),
  });
  return handleResponse<LoginResponse>(response);
}

/**
 * Sign up with email and password
 */
export async function signup(email: string, password: string): Promise<SignupResponse> {
  const response = await fetch(`${BASE_URL}/auth/signup`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email, password }),
  });
  return handleResponse<SignupResponse>(response);
}

/**
 * Change password
 */
export async function changePassword(
  current_password: string,
  new_password: string,
  user_id: number
): Promise<ChangePasswordResponse> {
  const response = await fetch(`${BASE_URL}/auth/change-password?user_id=${user_id}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ current_password, new_password }),
  });
  return handleResponse<ChangePasswordResponse>(response);
}

/**
 * Create a new analysis session
 */

export async function createSession(data: {
  project_name: string;
  description?: string;
  analysis_type: string;
  priority: string;
}): Promise<Session> {
  const response = await fetch(`${BASE_URL}/session`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(data),
  });
  return handleResponse<Session>(response);
}

/**
 * Upload a file to a session
 */
export async function uploadFile(sessionId: number, file: File): Promise<UploadResponse> {
  const formData = new FormData();
  formData.append("files", file);

  const response = await fetch(`${BASE_URL}/upload/${sessionId}`, {
    method: "POST",
    body: formData,
  });

  const result = await handleResponse<{ files: UploadResponse[] }>(response);
  return result.files[0];
}

/**
 * Run AI analysis on a session
 */
export async function runAnalysis(sessionId: number): Promise<AnalysisResponse> {

  const response = await fetch(`${BASE_URL}/analysis/${sessionId}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
  });
  return handleResponse<AnalysisResponse>(response);
}

/**
 * Get all analysis sessions
 */
export async function getSessions(): Promise<Session[]> {
  const response = await fetch(`${BASE_URL}/dashboard/sessions`, {
    method: "GET",
    headers: { "Content-Type": "application/json" },
  });
  const result = await handleResponse<Session[]>(response);
  return result;
}

/**
 * Get a single analysis session with all details
 */
export async function getSession(sessionId: number): Promise<Session> {
  const response = await fetch(`${BASE_URL}/dashboard/session/${sessionId}`, {
    method: "GET",
    headers: { "Content-Type": "application/json" },
  });
  return handleResponse<Session>(response);
}

/**
 * Ask a question about analysis results
 */
export async function askQuestion(sessionId: number, question: string): Promise<ChatResponse> {
  const response = await fetch(`${BASE_URL}/chat/${sessionId}`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ question }),
  });
  return handleResponse<ChatResponse>(response);
}

/**
 * Generate a professional report from analysis
 */
export async function generateReport(sessionId: number): Promise<ReportResponse> {
  const response = await fetch(`${BASE_URL}/report/${sessionId}`, {
    method: "GET",
    headers: { "Content-Type": "application/json" },
  });
  return handleResponse<ReportResponse>(response);
}

/**
 * Delete an analysis session
 */
export async function deleteSession(sessionId: number): Promise<void> {
  const response = await fetch(`${BASE_URL}/session/${sessionId}`, {
    method: "DELETE",
    headers: { "Content-Type": "application/json" },
  });
  if (!response.ok) {
    throw new Error(`Failed to delete session: ${response.statusText}`);
  }
}
