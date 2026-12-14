import { Link } from "react-router-dom";
import { ClipboardCheck } from "lucide-react";

export default function EmptyState({ title = "No Assessment Completed Yet", description }) {
  return (
    <div className="bg-white border border-[#E2E8F0] rounded-2xl p-8 max-w-2xl">
      <div className="flex items-center gap-3 mb-3">
        <div className="w-11 h-11 rounded-xl bg-[#F1EBFF] flex items-center justify-center">
          <ClipboardCheck className="w-5 h-5 text-[#6344F5]" />
        </div>
        <h2 className="text-[20px] font-bold text-[#111827]">{title}</h2>
      </div>
      <p className="text-[15px] text-[#64748B] leading-relaxed mb-6">
        {description ||
          "Complete the Student Assessment to generate your real AI performance prediction, personalized study timetable, dataset analytics, recommendations, and downloadable PDF report."}
      </p>
      <Link
        to="/assessment"
        className="inline-flex items-center justify-center bg-[#6344F5] hover:bg-[#5335D9] text-white font-semibold text-[15px] px-6 h-[46px] rounded-xl transition-colors"
      >
        Start Assessment
      </Link>
    </div>
  );
}
