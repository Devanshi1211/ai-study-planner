import { useState } from "react";
import { askAssistant } from "../services/api";

export default function About() {
  const [question, setQuestion] = useState("");
  const [reply, setReply] = useState("");
  const [loading, setLoading] = useState(false);

  const handleAsk = async (e) => {
    e.preventDefault();
    if (!question.trim()) return;
    setLoading(true);
    try {
      const res = await askAssistant(question);
      setReply(res.reply);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-[30px] sm:text-[34px] font-bold text-[#111827] mb-1">About AI StudyPlanner</h1>
        <p className="text-[15px] text-[#64748B]">
          How the machine learning models, clustering, timetable engine, and tech stack work together.
        </p>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div className="bg-white border border-[#E2E8F0] rounded-2xl p-6 space-y-3">
          <h2 className="text-[18px] font-bold text-[#111827]">Project Introduction & Objectives</h2>
          <p className="text-[14px] text-[#475569] leading-relaxed">
            AI StudyPlanner helps students evaluate how daily habits—sleep, focus, stress, screen time,
            physical activity, attendance, and prior marks—affect academic performance, then turns those
            insights into an actionable daily study timetable and downloadable PDF report.
          </p>
        </div>

        <div className="bg-[#F1EBFF] border border-[#E2E8F0] rounded-2xl p-6 space-y-3">
          <h2 className="text-[18px] font-bold text-[#111827]">Machine Learning Pipeline</h2>
          <p className="text-[14px] text-[#475569] leading-relaxed">
            <strong>Random Forest Regression</strong> (50 estimators) predicts expected academic performance
            from 7 student habit inputs. <strong>KMeans Clustering</strong> (3 clusters) groups study patterns
            by study hours and performance.
          </p>
        </div>

        <div className="bg-[#E6F8F1] border border-[#E2E8F0] rounded-2xl p-6 space-y-3">
          <h2 className="text-[18px] font-bold text-[#111827]">Technology Stack</h2>
          <p className="text-[14px] text-[#475569] leading-relaxed">
            <strong>Frontend:</strong> React.js, Vite, Tailwind CSS, React Router, Axios, Lucide React, Recharts.
            <br />
            <strong>Backend & ML:</strong> Python, FastAPI, Scikit-Learn, Pandas, NumPy, Joblib, ReportLab, MongoDB.
          </p>
        </div>

        <div className="bg-[#FFF1E5] border border-[#E2E8F0] rounded-2xl p-6 space-y-3">
          <h2 className="text-[18px] font-bold text-[#111827]">Project Limitations</h2>
          <p className="text-[14px] text-[#475569] leading-relaxed">
            Predictions reflect statistical patterns in the 100,000-row training dataset and are intended as
            study guidance rather than guaranteed exam outcomes.
          </p>
        </div>
      </div>

      {/* Quick Study Assistant */}
      <div className="bg-white border border-[#E2E8F0] rounded-2xl p-6">
        <h2 className="text-[18px] font-bold text-[#111827] mb-2">Quick Study Assistant</h2>
        <p className="text-[14px] text-[#64748B] mb-4">
          Ask a quick question about focus, stress, time management, or marks.
        </p>
        <form onSubmit={handleAsk} className="flex flex-col sm:flex-row gap-3">
          <input
            type="text"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="e.g. How can I improve my focus?"
            className="flex-1 border border-[#E2E8F0] rounded-xl px-4 py-2.5 text-[14px] focus:outline-none focus:border-[#6344F5]"
          />
          <button
            type="submit"
            disabled={loading}
            className="bg-[#6344F5] hover:bg-[#5335D9] text-white font-semibold text-[14px] px-6 py-2.5 rounded-xl transition-colors"
          >
            {loading ? "Asking..." : "Ask"}
          </button>
        </form>
        {reply && (
          <div className="mt-4 bg-[#EAF4FF] border border-[#E2E8F0] rounded-xl px-4 py-3 text-[14px] text-[#111827]">
            {reply}
          </div>
        )}
      </div>
    </div>
  );
}
