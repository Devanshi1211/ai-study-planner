import axios from "axios";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:8000";

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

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
