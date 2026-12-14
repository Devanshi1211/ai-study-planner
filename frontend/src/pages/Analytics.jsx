import { useEffect, useState } from "react";
import {
  ScatterChart,
  Scatter,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  BarChart,
  Bar,
  Legend,
} from "recharts";
import { fetchAnalytics, getFriendlyErrorMessage } from "../services/api";

export default function Analytics({ latestAssessment }) {
  const [data, setData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let active = true;
    fetchAnalytics()
      .then((res) => {
        if (active) setData(res);
      })
      .catch((err) => {
        if (active) setError(getFriendlyErrorMessage(err, "Could not load analytics from backend."));
      })
      .finally(() => {
        if (active) setLoading(false);
      });
    return () => {
      active = false;
    };
  }, []);

  if (loading) return <div className="py-16 text-center text-[#64748B]">Loading analytics...</div>;
  if (error) return <div className="bg-[#FCEAF4] border border-[#E2E8F0] rounded-2xl p-6">{error}</div>;

  const current = latestAssessment || data?.latest_assessment;

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-[30px] sm:text-[34px] font-bold text-[#111827] mb-1">Analytics & Insights</h1>
        <p className="text-[15px] text-[#64748B]">
          Real dataset analytics across {data.total_records.toLocaleString()} student records and ML model metrics.
        </p>
      </div>

      {/* Top Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-[#E6F8F1] border border-[#E2E8F0] rounded-2xl p-6">
          <div className="text-[13px] font-medium text-[#64748B] mb-1">Random Forest Accuracy (R²)</div>
          <div className="text-[30px] font-bold text-[#111827]">{data.model_accuracy}%</div>
          <p className="text-[13px] text-[#475569] mt-1">R² Score: {data.r2_score}</p>
        </div>

        <div className="bg-[#FFF1E5] border border-[#E2E8F0] rounded-2xl p-6">
          <div className="text-[13px] font-medium text-[#64748B] mb-1">KMeans Student Group</div>
          <div className="text-[20px] font-bold text-[#111827] mt-1">
            {current ? current.prediction.cluster_label : "Complete assessment to classify"}
          </div>
          <p className="text-[13px] text-[#475569] mt-1">3-cluster KMeans model</p>
        </div>

        <div className="bg-[#EAF4FF] border border-[#E2E8F0] rounded-2xl p-6">
          <div className="text-[13px] font-medium text-[#64748B] mb-1">Dataset Average Performance</div>
          <div className="text-[30px] font-bold text-[#111827]">{data.dataset_averages.performance}%</div>
          <p className="text-[13px] text-[#475569] mt-1">
            Avg Attendance: {data.dataset_averages.attendance}%
          </p>
        </div>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Focus vs Performance Scatter */}
        <div className="bg-white border border-[#E2E8F0] rounded-2xl p-6">
          <h2 className="text-[18px] font-semibold text-[#111827] mb-1">Focus vs Performance</h2>
          <p className="text-[13px] text-[#64748B] mb-4">
            Sampled dataset points compared with your predicted score
          </p>
          <div className="h-[300px]">
            <ResponsiveContainer width="100%" height="100%">
              <ScatterChart>
                <CartesianGrid strokeDasharray="3 3" stroke="#E2E8F0" />
                <XAxis
                  type="number"
                  dataKey="focus_level"
                  name="Focus Level"
                  domain={[0, 11]}
                  tick={{ fill: "#64748B", fontSize: 12 }}
                />
                <YAxis
                  type="number"
                  dataKey="performance"
                  name="Performance"
                  domain={[0, 105]}
                  tick={{ fill: "#64748B", fontSize: 12 }}
                />
                <Tooltip cursor={{ strokeDasharray: "3 3" }} />
                <Legend />
                <Scatter name="Dataset Students" data={data.focus_vs_performance} fill="#38BDF8" fillOpacity={0.55} />
                {current && (
                  <Scatter
                    name="Your Prediction"
                    data={[
                      {
                        focus_level: current.inputs.focus_level,
                        performance: current.prediction.predicted_score,
                      },
                    ]}
                    fill="#EC4899"
                  />
                )}
              </ScatterChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* KMeans Cluster Distribution */}
        <div className="bg-white border border-[#E2E8F0] rounded-2xl p-6">
          <h2 className="text-[18px] font-semibold text-[#111827] mb-1">KMeans Student Grouping</h2>
          <p className="text-[13px] text-[#64748B] mb-4">
            Distribution of all {data.total_records.toLocaleString()} records across 3 clusters
          </p>
          <div className="h-[300px]">
            <ResponsiveContainer width="100%" height="100%">
              <BarChart data={data.cluster_distribution}>
                <CartesianGrid strokeDasharray="3 3" stroke="#E2E8F0" />
                <XAxis dataKey="group" tick={{ fill: "#64748B", fontSize: 11 }} />
                <YAxis tick={{ fill: "#64748B", fontSize: 12 }} />
                <Tooltip />
                <Bar dataKey="count" name="Students" fill="#6344F5" radius={[8, 8, 0, 0]} />
              </BarChart>
            </ResponsiveContainer>
          </div>
        </div>
      </div>

      {/* Study Habit Averages */}
      <div className="bg-white border border-[#E2E8F0] rounded-2xl p-6">
        <h2 className="text-[18px] font-semibold text-[#111827] mb-1">Dataset Habit Averages</h2>
        <p className="text-[13px] text-[#64748B] mb-4">
          Mean daily habit values across the training dataset
        </p>
        <div className="h-[260px]">
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={data.habit_averages}>
              <CartesianGrid strokeDasharray="3 3" stroke="#E2E8F0" />
              <XAxis dataKey="metric" tick={{ fill: "#64748B", fontSize: 12 }} />
              <YAxis tick={{ fill: "#64748B", fontSize: 12 }} />
              <Tooltip />
              <Bar dataKey="average" name="Dataset Mean" fill="#10B981" radius={[8, 8, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>
    </div>
  );
}
