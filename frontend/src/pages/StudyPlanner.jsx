import { useState } from "react";
import { CalendarDays, CheckCircle2, Circle, Clock } from "lucide-react";
import { updateStudyTask } from "../services/api";
import EmptyState from "../components/EmptyState";

const TYPE_STYLES = {
  study: "bg-[#E6F8F1] border-[#10B981]/30 text-[#059669]",
  break: "bg-[#FFF8DD] border-[#F59E0B]/30 text-[#D97706]",
  practice: "bg-[#FFF1E5] border-[#F59E0B]/30 text-[#D97706]",
  revision: "bg-[#F1EBFF] border-[#6344F5]/30 text-[#6344F5]",
};

export default function StudyPlanner({ latestAssessment, setLatestAssessment }) {
  const [updatingId, setUpdatingId] = useState(null);

  if (!latestAssessment) {
    return (
      <div className="space-y-6">
        <div>
          <h1 className="text-[30px] sm:text-[34px] font-bold text-[#111827]">Study Planner</h1>
          <p className="text-[15px] text-[#64748B]">Personalized daily timetable generated from your assessment.</p>
        </div>
        <EmptyState />
      </div>
    );
  }

  const { study_plan: plan } = latestAssessment;
  const completedCount = plan.tasks.filter((t) => t.completed).length;

  const handleToggle = async (task) => {
    setUpdatingId(task.task_id);
    try {
      const updatedPlan = await updateStudyTask(task.task_id, !task.completed);
      setLatestAssessment((prev) => ({ ...prev, study_plan: updatedPlan }));
    } finally {
      setUpdatingId(null);
    }
  };

  return (
    <div className="space-y-8">
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-[30px] sm:text-[34px] font-bold text-[#111827] mb-1">Personalized Study Planner</h1>
          <p className="text-[15px] text-[#64748B]">
            Daily timetable generated from your predicted performance ({latestAssessment.prediction.predicted_score}%).
          </p>
        </div>

        <div className="flex items-center gap-3">
          <div className="bg-[#EAF4FF] border border-[#E2E8F0] rounded-xl px-4 py-2.5 flex items-center gap-2 text-[14px] font-semibold text-[#111827]">
            <CalendarDays className="w-4 h-4 text-[#6344F5]" />
            <span>{plan.plan_name}</span>
          </div>
          <div className="bg-[#E6F8F1] border border-[#E2E8F0] rounded-xl px-4 py-2.5 flex items-center gap-2 text-[14px] font-semibold text-[#111827]">
            <Clock className="w-4 h-4 text-[#10B981]" />
            <span>{plan.total_duration}</span>
          </div>
        </div>
      </div>

      {/* Progress */}
      <div className="bg-white border border-[#E2E8F0] rounded-2xl p-6">
        <div className="flex items-center justify-between text-[14px] font-semibold text-[#111827] mb-2">
          <span>Today's Task Progress</span>
          <span>
            {completedCount} / {plan.tasks.length} Completed
          </span>
        </div>
        <div className="w-full h-2.5 bg-[#F1EBFF] rounded-full overflow-hidden">
          <div
            className="h-full bg-[#6344F5] transition-all duration-200"
            style={{ width: `${(completedCount / Math.max(plan.tasks.length, 1)) * 100}%` }}
          />
        </div>
      </div>

      {/* Schedule Cards */}
      <div className="space-y-4">
        {plan.tasks.map((task) => {
          const badgeStyle = TYPE_STYLES[task.activity_type] || TYPE_STYLES.study;
          return (
            <div
              key={task.task_id}
              className={`bg-white border border-[#E2E8F0] rounded-2xl p-5 flex flex-col sm:flex-row sm:items-center justify-between gap-4 transition-opacity ${
                task.completed ? "opacity-75" : ""
              }`}
            >
              <div className="flex items-start gap-4">
                <button
                  type="button"
                  disabled={updatingId === task.task_id}
                  onClick={() => handleToggle(task)}
                  className="mt-0.5 text-[#6344F5] hover:opacity-80"
                  aria-label={`Mark ${task.title} as ${task.completed ? "incomplete" : "complete"}`}
                >
                  {task.completed ? (
                    <CheckCircle2 className="w-6 h-6 text-[#10B981]" />
                  ) : (
                    <Circle className="w-6 h-6 text-[#94A3B8]" />
                  )}
                </button>
                <div>
                  <div className="flex flex-wrap items-center gap-2.5 mb-1">
                    <h3 className={`text-[17px] font-semibold ${task.completed ? "line-through text-[#64748B]" : "text-[#111827]"}`}>
                      {task.title}
                    </h3>
                    <span className={`text-[12px] font-semibold px-2.5 py-0.5 rounded-full border capitalize ${badgeStyle}`}>
                      {task.activity_type}
                    </span>
                  </div>
                  <p className="text-[14px] text-[#64748B]">{task.description}</p>
                </div>
              </div>

              <div className="sm:text-right shrink-0 pl-10 sm:pl-0">
                <div className="text-[14px] font-semibold text-[#111827]">{task.time_slot}</div>
                <div className="text-[13px] text-[#64748B]">{task.duration}</div>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
