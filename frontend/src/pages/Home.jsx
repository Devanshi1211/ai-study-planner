import { Link } from "react-router-dom";
import {
  ArrowRight,
  BarChart3,
  BookOpen,
  CalendarDays,
  ClipboardCheck,
  FileText,
  Lightbulb,
  Sparkles,
} from "lucide-react";
import FeatureCard from "../components/FeatureCard";
import heroStudent from "../assets/hero-student.svg";
import perfChart from "../assets/performance-chart.svg";
import studyCalendar from "../assets/study-calendar.svg";
import analyticsSvg from "../assets/analytics.svg";
import studyReport from "../assets/study-report.svg";
import recommendationsSvg from "../assets/recommendations.svg";
import assessmentSvg from "../assets/assessment.svg";

const FEATURES = [
  {
    bgClass: "bg-[#EAF4FF]",
    icon: Sparkles,
    iconColor: "#38BDF8",
    title: "AI Performance Prediction",
    description: "Predict your expected academic score using machine learning and daily study habits.",
    illustration: perfChart,
    to: "/prediction",
  },
  {
    bgClass: "bg-[#FFF1E5]",
    icon: CalendarDays,
    iconColor: "#F59E0B",
    title: "Personalized Study Planner",
    description: "Generate a structured daily study plan based on your academic needs.",
    illustration: studyCalendar,
    to: "/planner",
  },
  {
    bgClass: "bg-[#E6F8F1]",
    icon: BarChart3,
    iconColor: "#10B981",
    title: "Dataset Analytics",
    description: "Visualize focus versus performance, student grouping and model accuracy.",
    illustration: analyticsSvg,
    to: "/analytics",
  },
  {
    bgClass: "bg-[#FCEAF4]",
    icon: FileText,
    iconColor: "#EC4899",
    title: "Study Reports",
    description: "Get a detailed summary of your predicted performance, study plan and recommendations.",
    illustration: studyReport,
    to: "/reports",
  },
  {
    bgClass: "bg-[#F1EBFF]",
    icon: Lightbulb,
    iconColor: "#6344F5",
    title: "Smart Recommendations",
    description: "Receive personalized suggestions to improve your study habits and academic performance.",
    illustration: recommendationsSvg,
    to: "/recommendations",
  },
  {
    bgClass: "bg-[#FFF8DD]",
    icon: ClipboardCheck,
    iconColor: "#F59E0B",
    title: "Student Assessment",
    description: "Understand your learning habits through a guided student assessment.",
    illustration: assessmentSvg,
    to: "/assessment",
  },
];

const STEPS = [
  {
    num: "1",
    bg: "bg-[#EAF4FF]",
    fg: "text-[#0284C7]",
    title: "Assessment",
    desc: "Submit your sleep, focus, stress, screen time, physical activity, attendance, and marks.",
  },
  {
    num: "2",
    bg: "bg-[#F1EBFF]",
    fg: "text-[#6344F5]",
    title: "Prediction",
    desc: "Our trained Random Forest model forecasts your expected academic performance.",
  },
  {
    num: "3",
    bg: "bg-[#FFF1E5]",
    fg: "text-[#D97706]",
    title: "Study Plan",
    desc: "Receive a structured daily timetable with focused study blocks and breaks.",
  },
  {
    num: "4",
    bg: "bg-[#E6F8F1]",
    fg: "text-[#059669]",
    title: "Recommendations",
    desc: "Get personalized habit tips and download your PDF study report.",
  },
];

export default function Home() {
  return (
    <div className="space-y-14">
      {/* Hero Section */}
      <section className="rounded-2xl border border-[#E2E8F0] bg-gradient-to-br from-[#F1EBFF] via-[#EAF4FF] to-[#FFF8DD]/60 p-6 sm:p-10 lg:p-12">
        <div className="grid grid-cols-1 lg:grid-cols-12 gap-8 items-center">
          {/* Left */}
          <div className="lg:col-span-5 space-y-5">
            <span className="inline-block bg-white border border-[#E2E8F0] text-[#6344F5] text-[13px] font-semibold px-3.5 py-1.5 rounded-full">
              AI-Powered Student Companion
            </span>
            <h1 className="text-[36px] sm:text-[46px] font-extrabold text-[#111827] leading-[1.12] tracking-tight">
              Learn Smarter,
              <br />
              Achieve <span className="text-[#6344F5]">Better.</span>
            </h1>
            <p className="text-[15px] sm:text-[16px] text-[#475569] leading-relaxed">
              Plan your daily study routine with confidence. AI Study Planner analyzes your sleep,
              focus, stress, screen time, attendance and past scores to predict academic
              performance and create a personalized study schedule.
            </p>
            <div className="flex flex-wrap items-center gap-3 pt-1">
              <Link
                to="/assessment"
                className="inline-flex items-center justify-center gap-2 bg-[#6344F5] hover:bg-[#5335D9] text-white font-semibold text-[15px] px-6 h-[46px] rounded-xl transition-colors"
              >
                <span>Get Started</span>
                <ArrowRight className="w-4 h-4" />
              </Link>
              <a
                href="#features"
                className="inline-flex items-center justify-center bg-white border border-[#6344F5] text-[#6344F5] hover:bg-[#F1EBFF] font-semibold text-[15px] px-6 h-[46px] rounded-xl transition-colors"
              >
                Explore Features
              </a>
            </div>
          </div>

          {/* Middle Educational Illustration */}
          <div className="lg:col-span-4 flex justify-center">
            <img
              src={heroStudent}
              alt="College student studying at a desk with laptop, books, and checklist"
              className="w-full max-w-[340px] h-auto"
            />
          </div>

          {/* Right Insights Card */}
          <div className="lg:col-span-3">
            <div className="bg-white border border-[#E2E8F0] rounded-2xl p-6 shadow-sm text-center">
              <img
                src={perfChart}
                alt="Performance growth illustration"
                className="w-full max-w-[190px] mx-auto mb-4"
              />
              <h2 className="text-[18px] font-bold text-[#111827] mb-2">
                Personalized Study Insights
              </h2>
              <p className="text-[14px] text-[#64748B] leading-relaxed">
                Real ML predictions paired with clear daily plans and actionable suggestions.
              </p>
            </div>
          </div>
        </div>
      </section>

      {/* Core Platform Features */}
      <section id="features" className="scroll-mt-24">
        <div className="mb-7">
          <h2 className="text-[26px] font-bold text-[#111827] mb-1.5">Core Platform Features</h2>
          <p className="text-[15px] text-[#64748B]">
            Everything you need to understand your habits and plan smarter study days.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {FEATURES.map((feat) => (
            <FeatureCard key={feat.title} {...feat} />
          ))}
        </div>
      </section>

      {/* How It Works */}
      <section>
        <div className="mb-7">
          <h2 className="text-[26px] font-bold text-[#111827] mb-1.5">How It Works</h2>
          <p className="text-[15px] text-[#64748B]">
            Four simple steps from student assessment to your personalized study roadmap.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {STEPS.map((step, idx) => (
            <div key={step.num} className="relative bg-white border border-[#E2E8F0] rounded-2xl p-6">
              <div className="flex items-center justify-between mb-4">
                <span className={`w-9 h-9 rounded-xl ${step.bg} ${step.fg} font-bold text-[15px] inline-flex items-center justify-center`}>
                  {step.num}
                </span>
                {idx < STEPS.length - 1 && (
                  <ArrowRight className="hidden lg:block w-4 h-4 text-[#94A3B8]" />
                )}
              </div>
              <h3 className="text-[17px] font-semibold text-[#111827] mb-1.5">{step.title}</h3>
              <p className="text-[14px] text-[#64748B] leading-relaxed">{step.desc}</p>
            </div>
          ))}
        </div>
      </section>

      {/* Benefits */}
      <section className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-[#E6F8F1] border border-[#E2E8F0] rounded-2xl p-6">
          <BookOpen className="w-5 h-5 text-[#10B981] mb-3" />
          <h3 className="text-[17px] font-semibold text-[#111827] mb-1.5">Data-Backed Insights</h3>
          <p className="text-[14px] text-[#475569] leading-relaxed">
            Trained on 100,000 student study records so predictions reflect real academic patterns.
          </p>
        </div>
        <div className="bg-[#FFF1E5] border border-[#E2E8F0] rounded-2xl p-6">
          <CalendarDays className="w-5 h-5 text-[#F59E0B] mb-3" />
          <h3 className="text-[17px] font-semibold text-[#111827] mb-1.5">Balanced Daily Schedule</h3>
          <p className="text-[14px] text-[#475569] leading-relaxed">
            Structured study sessions and break intervals prevent burnout while keeping you consistent.
          </p>
        </div>
        <div className="bg-[#EAF4FF] border border-[#E2E8F0] rounded-2xl p-6">
          <FileText className="w-5 h-5 text-[#38BDF8] mb-3" />
          <h3 className="text-[17px] font-semibold text-[#111827] mb-1.5">Instant PDF Reports</h3>
          <p className="text-[14px] text-[#475569] leading-relaxed">
            Download clean PDF summaries of your scores, timetable, and study recommendations.
          </p>
        </div>
      </section>
    </div>
  );
}
