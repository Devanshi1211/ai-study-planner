import { Link } from "react-router-dom";
import logoSvg from "../assets/logo.svg";

export default function Footer() {
  return (
    <footer className="max-w-[1440px] mx-auto px-4 sm:px-8 lg:px-12 pb-10 mt-12">
      <div className="bg-white border border-[#E2E8F0] rounded-2xl p-6 sm:p-8">
        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          <div>
            <div className="flex items-center gap-2.5 mb-3">
              <img src={logoSvg} alt="AI StudyPlanner" className="w-8 h-8" />
              <span className="text-[16px] font-bold text-[#111827]">AI StudyPlanner</span>
            </div>
            <p className="text-[14px] text-[#64748B] leading-relaxed max-w-sm">
              A student-friendly AI study planning platform combining Random Forest predictions,
              KMeans clustering, structured daily timetables, and PDF study reports.
            </p>
          </div>

          <div>
            <h4 className="text-[14px] font-semibold text-[#111827] mb-3">Quick Links</h4>
            <div className="grid grid-cols-2 gap-2 text-[14px] text-[#64748B]">
              <Link to="/" className="hover:text-[#6344F5]">Home</Link>
              <Link to="/dashboard" className="hover:text-[#6344F5]">Dashboard</Link>
              <Link to="/assessment" className="hover:text-[#6344F5]">Assessment</Link>
              <Link to="/prediction" className="hover:text-[#6344F5]">AI Prediction</Link>
              <Link to="/planner" className="hover:text-[#6344F5]">Study Planner</Link>
              <Link to="/analytics" className="hover:text-[#6344F5]">Analytics</Link>
            </div>
          </div>

          <div>
            <h4 className="text-[14px] font-semibold text-[#111827] mb-3">About the Project</h4>
            <p className="text-[14px] text-[#64748B] leading-relaxed">
              Built with React, Vite, Tailwind CSS, Recharts, FastAPI, Scikit-Learn, MongoDB, and ReportLab.
            </p>
          </div>
        </div>

        <div className="border-t border-[#E2E8F0] mt-6 pt-5 flex flex-col sm:flex-row items-center justify-between gap-2 text-[13px] text-[#64748B]">
          <span>© {new Date().getFullYear()} AI StudyPlanner. All rights reserved.</span>
          <span>Designed for students to learn smarter every day.</span>
        </div>
      </div>
    </footer>
  );
}
