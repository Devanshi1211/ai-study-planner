import axios from "axios";

const rawBaseUrl = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";
const API_BASE_URL = rawBaseUrl.replace(/\/+$/, "").replace(/\/api$/, "");

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    "Content-Type": "application/json",
  },
});

export function getFriendlyErrorMessage(err, fallback = "Something went wrong. Please try again.") {
  if (!err?.response) {
    console.error("API network/CORS error:", err?.message || err);
    return "Unable to reach the backend server. Please verify the backend service is running and try again.";
  }

  const { status, data } = err.response;
  console.error(`API error (${status}):`, data);

  if (status === 422) {
    return "Please check your assessment inputs — one or more values are outside the allowed range.";
  }
  if (status === 503) {
    return data?.detail || "The backend service is temporarily unavailable. Please try again shortly.";
  }
  if (status >= 500) {
    return "The server encountered an error while processing your request. Please try again.";
  }
  return data?.detail || fallback;
}

export const fetchHealth = () => api.get("/api/health").then((r) => r.data);
export const fetchDashboard = () => api.get("/api/dashboard").then((r) => r.data);
export const submitAssessment = (payload) => api.post("/api/assessment", payload).then((r) => r.data);
export const fetchAnalytics = () => api.get("/api/analytics").then((r) => r.data);
export const fetchHistory = () => api.get("/api/assessments/history").then((r) => r.data);
export const updateStudyTask = (taskId, completed) =>
  api.patch(`/api/study-plan/tasks/${taskId}`, { completed }).then((r) => r.data);
export const askAssistant = (text) => api.post("/api/assistant", { text }).then((r) => r.data);

export const getPdfDownloadUrl = (assessmentId) =>
  `${API_BASE_URL}/api/reports/${assessmentId}/pdf`;

export default api;
