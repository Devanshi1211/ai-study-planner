import { Lightbulb, CheckCircle2 } from "lucide-react";
import EmptyState from "../components/EmptyState";

const ACCENT_MAP = {
  lavender: "bg-[#F1EBFF]",
  peach: "bg-[#FFF1E5]",
  pink: "bg-[#FCEAF4]",
  blue: "bg-[#EAF4FF]",
  mint: "bg-[#E6F8F1]",
};

export default function Recommendations({ latestAssessment }) {
  if (!latestAssessment) {
    return (
      <div className="space-y-6">
        <div>
          <h1 className="text-[30px] sm:text-[34px] font-bold text-[#111827]">Study Recommendations</h1>
          <p className="text-[15px] text-[#64748B]">Personalized tips based on your assessment.</p>
        </div>
        <EmptyState />
      </div>
    );
  }

  const { recommendations } = latestAssessment;

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-[30px] sm:text-[34px] font-bold text-[#111827] mb-1">Smart Study Recommendations</h1>
        <p className="text-[15px] text-[#64748B]">
          Personalized suggestions generated from your submitted habits and predicted score.
        </p>
      </div>

      {recommendations.length > 0 ? (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {recommendations.map((rec) => {
            const bg = ACCENT_MAP[rec.accent] || "bg-[#F1EBFF]";
            return (
              <div key={rec.id} className={`${bg} border border-[#E2E8F0] rounded-2xl p-6`}>
                <div className="flex items-center gap-2.5 mb-2">
                  <Lightbulb className="w-5 h-5 text-[#6344F5]" />
                  <span className="text-[12px] font-semibold uppercase tracking-wide text-[#64748B]">
                    {rec.category}
                  </span>
                </div>
                <h2 className="text-[18px] font-bold text-[#111827] mb-1.5">{rec.title}</h2>
                <p className="text-[14px] font-semibold text-[#111827] mb-2">{rec.message}</p>
                <p className="text-[14px] text-[#475569] leading-relaxed">{rec.description}</p>
              </div>
            );
          })}
        </div>
      ) : (
        <div className="bg-[#E6F8F1] border border-[#E2E8F0] rounded-2xl p-6 flex items-start gap-4">
          <CheckCircle2 className="w-6 h-6 text-[#10B981] shrink-0 mt-0.5" />
          <div>
            <h2 className="text-[18px] font-bold text-[#111827] mb-1">Balanced Study Routine</h2>
            <p className="text-[14px] text-[#475569] leading-relaxed">
              None of the risk thresholds were triggered (Focus ≥ 5, Stress ≤ 7, Screen Time ≤ 6, Physical Activity ≥ 1).
              Continue following your personalized study timetable.
            </p>
          </div>
        </div>
      )}
    </div>
  );
}
