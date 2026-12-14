import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  PieChart,
  Pie,
  Cell,
} from "recharts";
import { Calendar, Clock, GraduationCap, Target, BarChart3, ArrowRight } from "lucide-react";
import { fetchDashboard, getFriendlyErrorMessage } from "../services/api";
import MetricCard from "../components/MetricCard";
import EmptyState from "../components/EmptyState";

const HABIT_COLORS = ["#6344F5", "#EC4899", "#10B981"];

export default function Dashboard({ latestAssessment, setLatestAssessment }) {
  const [dashboard, setDashboard] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let active = true;
    setLoading(true);
    fetchDashboard()
      .then((data) => {
        if (!active) return;
        setDashboard(data);
        if (data.latest && !latestAssessment) {
          setLatestAssessment(data.latest);
        }
      })
      .catch((err) => {
        if (active) setError(getFriendlyErrorMessage(err, "Could not load dashboard data."));
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, [latestAssessment, setLatestAssessment]);

  const current = latestAssessment || dashboard?.latest;
  const todayStr = new Date().toLocaleDateString("en-US", {
    weekday: "short",
    day: "2-digit",
    month: "short",
    year: "numeric",
  });

  if (loading) {
    return <div className="py-16 text-center text-[#64748B]">Loading dashboard...</div>;
  }

  if (error) {
    return (
      <div className="bg-[#FCEAF4] border border-[#E2E8F0] rounded-2xl p-6 text-[#111827]">
        {error}
      </div>
    );
  }

  return (
    <div className="space-y-8">
      {/* Welcome Section */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-4">
        <div>
          <h1 className="text-[30px] sm:text-[34px] font-bold text-[#111827]">Welcome Back, Student</h1>
          <p className="text-[15px] text-[#64748B]">
            Your AI-powered study companion to plan, predict, and improve your performance.
          </p>
        </div>
        <div className="flex items-center gap-3">
          <span className="inline-flex items-center gap-2 bg-white border border-[#E2E8F0] rounded-xl px-4 py-2.5 text-[14px] font-medium text-[#111827]">
            <Calendar className="w-4 h-4 text-[#6344F5]" />
            <span>{todayStr}</span>
          </span>
          <Link
            to="/assessment"
            className="inline-flex items-center justify-center bg-[#6344F5] hover:bg-[#5335D9] text-white text-[14px] font-semibold px-4 py-2.5 rounded-xl transition-colors"
          >
            New Assessment
          </Link>
        </div>
      </div>

      {!current ? (
        <EmptyState />
      ) : (
        <>
          {/* 4 Metric Overview Cards */}
          <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
            <MetricCard
              bgClass="bg-[#E6F8F1]"
              icon={GraduationCap}
              iconColor="#10B981"
              label="Predicted Score"
              value={`${current.prediction.predicted_score}%`}
            />
            <MetricCard
              bgClass="bg-[#FFF1E5]"
              icon={Clock}
              iconColor="#F59E0B"
              label="Study Hours"
              value={current.study_plan.total_duration}
            />
            <MetricCard
              bgClass="bg-[#FCE7F3]"
              icon={Target}
              iconColor="#EC4899"
              label="Focus Rate"
              value={`${current.inputs.focus_level} / 10`}
            />
            <MetricCard
              bgClass="bg-[#E0F2FE]"
              icon={BarChart3}
              iconColor="#06B6D4"
              label="Attendance"
              value={`${current.inputs.attendance}%`}
            />
          </div>

          {/* Analytics & Study Overview Grid */}
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            {/* Performance Comparison */}
            <div className="bg-white border border-[#E2E8F0] rounded-2xl p-6">
              <h2 className="text-[18px] font-semibold text-[#111827] mb-1">Performance Overview</h2>
              <p className="text-[13px] text-[#64748B] mb-4">
                Previous marks vs dataset average and AI prediction
              </p>
              <div className="h-[230px]">
                <ResponsiveContainer width="100%" height="100%">
                  <BarChart
                    data={[
                      { name: "Previous", score: current.inputs.previous_marks },
                      { name: "Dataset Avg", score: dashboard?.dataset_averages?.performance ?? 0 },
                      { name: "Predicted", score: current.prediction.predicted_score },
                    ]}
                  >
                    <CartesianGrid strokeDasharray="3 3" stroke="#E2E8F0" />
                    <XAxis dataKey="name" tick={{ fill: "#64748B", fontSize: 12 }} />
                    <YAxis domain={[0, 100]} tick={{ fill: "#64748B", fontSize: 12 }} />
                    <Tooltip />
                    <Bar dataKey="score" fill="#6344F5" radius={[8, 8, 0, 0]} />
                  </BarChart>
                </ResponsiveContainer>
              </div>
            </div>

            {/* Study Time / Habit Distribution */}
            <div className="bg-white border border-[#E2E8F0] rounded-2xl p-6">
              <h2 className="text-[18px] font-semibold text-[#111827] mb-1">Daily Habit Distribution</h2>
              <p className="text-[13px] text-[#64748B] mb-4">
                Sleep, screen time, and physical activity hours
              </p>
              <div className="h-[230px]">
                <ResponsiveContainer width="100%" height="100%">
                  <PieChart>
                    <Pie
                      data={[
                        { name: "Sleep", value: current.inputs.sleep_hours },
                        { name: "Screen", value: current.inputs.screen_time },
                        { name: "Activity", value: current.inputs.physical_activity },
                      ]}
                      cx="50%"
                      cy="50%"
                      innerRadius={52}
                      outerRadius={80}
                      paddingAngle={4}
                      dataKey="value"
                    >
                      {HABIT_COLORS.map((c, idx) => (
                        <Cell key={c} fill={HABIT_COLORS[idx]} />
                      ))}
                    </Pie>
                    <Tooltip />
                  </PieChart>
                </ResponsiveContainer>
              </div>
            </div>

            {/* Today's Study Plan */}
            <div className="bg-white border border-[#E2E8F0] rounded-2xl p-6 flex flex-col justify-between">
              <div>
                <h2 className="text-[18px] font-semibold text-[#111827] mb-1">Today's Study Plan</h2>
                <p className="text-[13px] text-[#64748B] mb-4">{current.study_plan.plan_name}</p>
                <div className="space-y-2.5">
                  {current.study_plan.tasks.map((task) => (
                    <div
                      key={task.task_id}
                      className="flex items-center justify-between border border-[#E2E8F0] rounded-xl px-3.5 py-2.5 text-[14px]"
                    >
                      <span className="font-medium text-[#111827]">{task.title}</span>
                      <span className="text-[12px] text-[#64748B]">{task.time_slot}</span>
                    </div>
                  ))}
                </div>
              </div>
              <Link
                to="/planner"
                className="mt-4 inline-flex items-center justify-center gap-1.5 text-[14px] font-semibold text-[#6344F5] hover:underline"
              >
                <span>View Full Plan</span>
                <ArrowRight className="w-4 h-4" />
              </Link>
            </div>
          </div>

          {/* Bottom Section: Recent Assessments + Personalized Recommendations */}
          <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">
            <div className="lg:col-span-5 bg-white border border-[#E2E8F0] rounded-2xl p-6">
              <h2 className="text-[18px] font-semibold text-[#111827] mb-4">Recent Assessments</h2>
              <div className="overflow-x-auto">
                <table className="w-full text-left text-[14px]">
                  <thead>
                    <tr className="border-b border-[#E2E8F0] text-[#64748B]">
                      <th className="pb-2.5 font-medium">Date</th>
                      <th className="pb-2.5 font-medium">Previous</th>
                      <th className="pb-2.5 font-medium">Predicted</th>
                      <th className="pb-2.5 font-medium">Category</th>
                    </tr>
                  </thead>
                  <tbody>
                    {(dashboard?.recent_assessments || [current]).map((item) => (
                      <tr key={item.assessment_id} className="border-b border-[#F1F5F9] last:border-0">
                        <td className="py-2.5 text-[#64748B]">
                          {new Date(item.created_at).toLocaleDateString()}
                        </td>
                        <td className="py-2.5 text-[#111827]">{item.inputs.previous_marks}%</td>
                        <td className="py-2.5 font-semibold text-[#6344F5]">
                          {item.prediction.predicted_score}%
                        </td>
                        <td className="py-2.5 text-[#111827]">{item.prediction.category}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>

            <div className="lg:col-span-7 bg-white border border-[#E2E8F0] rounded-2xl p-6">
              <div className="flex items-center justify-between mb-4">
                <h2 className="text-[18px] font-semibold text-[#111827]">
                  Personalized Recommendations
                </h2>
                <Link to="/recommendations" className="text-[14px] font-semibold text-[#6344F5] hover:underline">
                  View All
                </Link>
              </div>
              {current.recommendations.length > 0 ? (
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  {current.recommendations.slice(0, 4).map((rec) => (
                    <div key={rec.id} className="bg-[#F7F8FC] border border-[#E2E8F0] rounded-xl p-4">
                      <div className="text-[14px] font-semibold text-[#111827] mb-1">{rec.title}</div>
                      <p className="text-[13px] text-[#64748B] leading-relaxed">{rec.description}</p>
                    </div>
                  ))}
                </div>
              ) : (
                <div className="bg-[#E6F8F1] border border-[#E2E8F0] rounded-xl p-4 text-[14px] text-[#111827]">
                  Your current habits are balanced across all risk thresholds. Keep following your daily study plan.
                </div>
              )}
            </div>
          </div>
        </>
      )}
    </div>
  );
}
