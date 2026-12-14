import { Download, FileText } from "lucide-react";
import { getPdfDownloadUrl } from "../services/api";
import EmptyState from "../components/EmptyState";

export default function Reports({ latestAssessment }) {
  if (!latestAssessment) {
    return (
      <div className="space-y-6">
        <div>
          <h1 className="text-[30px] sm:text-[34px] font-bold text-[#111827]">Study Reports</h1>
          <p className="text-[15px] text-[#64748B]">Preview and download your personalized PDF study report.</p>
        </div>
        <EmptyState />
      </div>
    );
  }

  const { assessment_id, inputs, prediction, study_plan, recommendations } = latestAssessment;
  const pdfUrl = getPdfDownloadUrl(assessment_id);

  return (
    <div className="space-y-8">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-[30px] sm:text-[34px] font-bold text-[#111827] mb-1">Study Reports</h1>
          <p className="text-[15px] text-[#64748B]">
            Preview your latest assessment summary and download the PDF report.
          </p>
        </div>

        <a
          href={pdfUrl}
          target="_blank"
          rel="noreferrer"
          className="inline-flex items-center justify-center gap-2 bg-[#6344F5] hover:bg-[#5335D9] text-white font-semibold text-[15px] px-6 h-[46px] rounded-xl transition-colors"
        >
          <Download className="w-4 h-4" />
          <span>Download PDF</span>
        </a>
      </div>

      {/* Report Preview */}
      <div className="bg-white border border-[#E2E8F0] rounded-2xl p-6 sm:p-8 space-y-6">
        <div className="flex items-center gap-3 border-b border-[#E2E8F0] pb-4">
          <div className="w-10 h-10 rounded-xl bg-[#FCEAF4] flex items-center justify-center">
            <FileText className="w-5 h-5 text-[#EC4899]" />
          </div>
          <div>
            <h2 className="text-[19px] font-bold text-[#111827]">AI Study Planner Report</h2>
            <p className="text-[13px] text-[#64748B]">Assessment ID: {assessment_id.slice(0, 8)}</p>
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="bg-[#E6F8F1] border border-[#E2E8F0] rounded-xl p-4">
            <div className="text-[13px] text-[#64748B]">Predicted Performance</div>
            <div className="text-[24px] font-bold text-[#111827]">{prediction.predicted_score}%</div>
            <div className="text-[13px] font-medium text-[#059669]">{prediction.category}</div>
          </div>
          <div className="bg-[#FFF1E5] border border-[#E2E8F0] rounded-xl p-4">
            <div className="text-[13px] text-[#64748B]">Recommended Plan</div>
            <div className="text-[20px] font-bold text-[#111827]">{study_plan.plan_name}</div>
            <div className="text-[13px] text-[#475569]">{study_plan.total_duration}</div>
          </div>
          <div className="bg-[#F1EBFF] border border-[#E2E8F0] rounded-xl p-4">
            <div className="text-[13px] text-[#64748B]">Learner Cluster</div>
            <div className="text-[18px] font-bold text-[#111827]">{prediction.cluster_label}</div>
            <div className="text-[13px] text-[#475569]">Model R²: {prediction.model_accuracy}%</div>
          </div>
        </div>

        <div>
          <h3 className="text-[16px] font-semibold text-[#111827] mb-2">Assessment Inputs</h3>
          <p className="text-[14px] text-[#475569]">
            Sleep: {inputs.sleep_hours} hrs • Focus: {inputs.focus_level}/10 • Stress: {inputs.stress_level}/10 •
            Screen Time: {inputs.screen_time} hrs • Physical Activity: {inputs.physical_activity} hrs •
            Attendance: {inputs.attendance}% • Previous Marks: {inputs.previous_marks}%
          </p>
        </div>

        <div>
          <h3 className="text-[16px] font-semibold text-[#111827] mb-2">Study Timetable</h3>
          <ul className="space-y-1.5 text-[14px] text-[#475569]">
            {study_plan.tasks.map((t) => (
              <li key={t.task_id}>
                <strong>{t.title}</strong> ({t.time_slot}) — {t.description}
              </li>
            ))}
          </ul>
        </div>

        {recommendations.length > 0 && (
          <div>
            <h3 className="text-[16px] font-semibold text-[#111827] mb-2">Recommendations</h3>
            <ul className="space-y-1.5 text-[14px] text-[#475569]">
              {recommendations.map((r) => (
                <li key={r.id}>• {r.message}</li>
              ))}
            </ul>
          </div>
        )}
      </div>
    </div>
  );
}
