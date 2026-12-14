import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { Loader2, Sparkles } from "lucide-react";
import { submitAssessment, getFriendlyErrorMessage } from "../services/api";

const INITIAL_VALUES = {
  sleep_hours: 7,
  focus_level: 5,
  stress_level: 5,
  screen_time: 3,
  physical_activity: 1,
  attendance: 80,
  previous_marks: 70,
};

export default function Assessment({ latestAssessment, setLatestAssessment }) {
  const navigate = useNavigate();
  const [form, setForm] = useState(latestAssessment?.inputs || INITIAL_VALUES);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleChange = (field, min, max, value) => {
    const num = Number(value);
    if (Number.isNaN(num)) return;
    setForm((prev) => ({ ...prev, [field]: num }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");

    if (form.sleep_hours < 4 || form.sleep_hours > 10) return setError("Sleep hours must be between 4 and 10.");
    if (form.focus_level < 1 || form.focus_level > 10) return setError("Focus level must be between 1 and 10.");
    if (form.stress_level < 1 || form.stress_level > 10) return setError("Stress level must be between 1 and 10.");
    if (form.screen_time < 0 || form.screen_time > 10) return setError("Screen time must be between 0 and 10.");
    if (form.physical_activity < 0 || form.physical_activity > 5) return setError("Physical activity must be between 0 and 5.");
    if (form.attendance < 50 || form.attendance > 100) return setError("Attendance must be between 50 and 100.");
    if (form.previous_marks < 0 || form.previous_marks > 100) return setError("Previous marks must be between 0 and 100.");

    setLoading(true);
    try {
      const result = await submitAssessment(form);
      setLatestAssessment(result);
      navigate("/prediction");
    } catch (err) {
      setError(getFriendlyErrorMessage(err, "Failed to analyze assessment. Please try again."));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-[30px] sm:text-[34px] font-bold text-[#111827] mb-1">Student Assessment</h1>
        <p className="text-[15px] text-[#64748B]">
          Enter your daily study and lifestyle habits to run the Random Forest prediction model.
        </p>
      </div>

      {error && (
        <div className="bg-[#FCEAF4] border border-[#EC4899]/30 text-[#111827] rounded-xl px-4 py-3 text-[14px]">
          {error}
        </div>
      )}

      <form onSubmit={handleSubmit} className="space-y-6">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Wellbeing */}
          <div className="bg-white border border-[#E2E8F0] rounded-2xl p-6 space-y-6">
            <div className="bg-[#E6F8F1] border border-[#E2E8F0] rounded-xl p-4">
              <h2 className="text-[18px] font-semibold text-[#111827]">Wellbeing & Lifestyle</h2>
              <p className="text-[14px] text-[#475569]">Sleep, stress management, and daily physical movement.</p>
            </div>

            <SliderField
              label="Sleep Hours"
              hint="Average nightly sleep duration (4 to 10 hours)"
              min={4}
              max={10}
              step={0.5}
              unit="hrs"
              value={form.sleep_hours}
              onChange={(v) => handleChange("sleep_hours", 4, 10, v)}
            />
            <SliderField
              label="Stress Level"
              hint="Academic stress level (1 = calm, 10 = very high)"
              min={1}
              max={10}
              step={1}
              unit="/ 10"
              value={form.stress_level}
              onChange={(v) => handleChange("stress_level", 1, 10, v)}
            />
            <SliderField
              label="Physical Activity"
              hint="Daily exercise, sports, or outdoor activity (0 to 5 hours)"
              min={0}
              max={5}
              step={0.5}
              unit="hrs"
              value={form.physical_activity}
              onChange={(v) => handleChange("physical_activity", 0, 5, v)}
            />
          </div>

          {/* Study Habits */}
          <div className="bg-white border border-[#E2E8F0] rounded-2xl p-6 space-y-6">
            <div className="bg-[#EAF4FF] border border-[#E2E8F0] rounded-xl p-4">
              <h2 className="text-[18px] font-semibold text-[#111827]">Study Habits & Academics</h2>
              <p className="text-[14px] text-[#475569]">Concentration, screen time, attendance, and prior scores.</p>
            </div>

            <SliderField
              label="Focus Level"
              hint="Ability to stay focused during study sessions (1 to 10)"
              min={1}
              max={10}
              step={1}
              unit="/ 10"
              value={form.focus_level}
              onChange={(v) => handleChange("focus_level", 1, 10, v)}
            />
            <SliderField
              label="Screen Time"
              hint="Daily non-study screen time (0 to 10 hours)"
              min={0}
              max={10}
              step={0.5}
              unit="hrs"
              value={form.screen_time}
              onChange={(v) => handleChange("screen_time", 0, 10, v)}
            />
            <SliderField
              label="Attendance"
              hint="Overall class attendance percentage (50% to 100%)"
              min={50}
              max={100}
              step={1}
              unit="%"
              value={form.attendance}
              onChange={(v) => handleChange("attendance", 50, 100, v)}
            />
            <SliderField
              label="Previous Marks"
              hint="Most recent exam or assessment score (0% to 100%)"
              min={0}
              max={100}
              step={1}
              unit="%"
              value={form.previous_marks}
              onChange={(v) => handleChange("previous_marks", 0, 100, v)}
            />
          </div>
        </div>

        <button
          type="submit"
          disabled={loading}
          className="w-full sm:w-auto inline-flex items-center justify-center gap-2 bg-[#6344F5] hover:bg-[#5335D9] disabled:opacity-60 text-white font-semibold text-[15px] px-8 h-[48px] rounded-xl transition-colors"
        >
          {loading ? <Loader2 className="w-4 h-4 animate-spin" /> : <Sparkles className="w-4 h-4" />}
          <span>{loading ? "Analyzing..." : "Analyze My Performance"}</span>
        </button>
      </form>
    </div>
  );
}

function SliderField({ label, hint, min, max, step, unit, value, onChange }) {
  return (
    <div>
      <div className="flex items-center justify-between mb-1">
        <label className="text-[15px] font-semibold text-[#111827]">{label}</label>
        <span className="text-[14px] font-bold text-[#6344F5] bg-[#F1EBFF] px-2.5 py-0.5 rounded-lg">
          {value} {unit}
        </span>
      </div>
      <p className="text-[13px] text-[#64748B] mb-2">{hint}</p>
      <input
        type="range"
        min={min}
        max={max}
        step={step}
        value={value}
        onChange={(e) => onChange(e.target.value)}
        className="w-full accent-[#6344F5] cursor-pointer"
      />
      <div className="flex justify-between text-[12px] text-[#94A3B8] mt-1">
        <span>{min}</span>
        <span>{max}</span>
      </div>
    </div>
  );
}
