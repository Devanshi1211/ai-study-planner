import { useState } from "react";
import { NavLink } from "react-router-dom";
import {
  Home,
  LayoutDashboard,
  ClipboardCheck,
  Sparkles,
  CalendarDays,
  BarChart3,
  Lightbulb,
  FileText,
  Info,
  Menu,
  X,
} from "lucide-react";
import logoSvg from "../assets/logo.svg";

const NAV_ITEMS = [
  { to: "/", label: "Home", icon: Home, end: true },
  { to: "/dashboard", label: "Dashboard", icon: LayoutDashboard },
  { to: "/assessment", label: "Assessment", icon: ClipboardCheck },
  { to: "/prediction", label: "AI Prediction", icon: Sparkles },
  { to: "/planner", label: "Study Planner", icon: CalendarDays },
  { to: "/analytics", label: "Analytics", icon: BarChart3 },
  { to: "/recommendations", label: "Recommendations", icon: Lightbulb },
  { to: "/reports", label: "Reports", icon: FileText },
  { to: "/about", label: "About", icon: Info },
];

export default function Navbar() {
  const [mobileOpen, setMobileOpen] = useState(false);

  return (
    <header className="sticky top-0 z-50 bg-white/95 backdrop-blur-sm border-b border-[#E2E8F0]">
      <div className="max-w-[1440px] mx-auto px-4 sm:px-8 lg:px-12 h-[76px] flex items-center justify-between gap-4">
        <NavLink to="/" className="flex items-center gap-2.5 shrink-0">
          <img src={logoSvg} alt="AI StudyPlanner" className="w-9 h-9" />
          <span className="text-[17px] font-bold text-[#111827] tracking-tight whitespace-nowrap">
            AI StudyPlanner
          </span>
        </NavLink>

        <nav className="hidden xl:flex items-center gap-1" aria-label="Main navigation">
          {NAV_ITEMS.map(({ to, label, icon: Icon, end }) => (
            <NavLink
              key={to}
              to={to}
              end={end}
              className={({ isActive }) =>
                `inline-flex items-center gap-1.5 px-3 py-2 rounded-xl text-[14px] whitespace-nowrap transition-colors ${
                  isActive
                    ? "bg-[#F1EBFF] text-[#6344F5] font-semibold"
                    : "text-[#64748B] hover:text-[#111827] hover:bg-slate-100 font-medium"
                }`
              }
            >
              <Icon className="w-4 h-4 shrink-0" />
              <span>{label}</span>
            </NavLink>
          ))}
        </nav>

        <button
          type="button"
          onClick={() => setMobileOpen((prev) => !prev)}
          className="xl:hidden inline-flex items-center justify-center p-2.5 rounded-xl border border-[#E2E8F0] text-[#111827] hover:bg-slate-50"
          aria-label="Toggle navigation menu"
        >
          {mobileOpen ? <X className="w-5 h-5" /> : <Menu className="w-5 h-5" />}
        </button>
      </div>

      {mobileOpen && (
        <div className="xl:hidden border-t border-[#E2E8F0] bg-white px-4 py-3">
          <div className="grid grid-cols-2 sm:grid-cols-3 gap-2">
            {NAV_ITEMS.map(({ to, label, icon: Icon, end }) => (
              <NavLink
                key={to}
                to={to}
                end={end}
                onClick={() => setMobileOpen(false)}
                className={({ isActive }) =>
                  `inline-flex items-center gap-2 px-3 py-2.5 rounded-xl text-[14px] transition-colors ${
                    isActive
                      ? "bg-[#F1EBFF] text-[#6344F5] font-semibold"
                      : "text-[#64748B] hover:text-[#111827] hover:bg-slate-100 font-medium"
                  }`
                }
              >
                <Icon className="w-4 h-4 shrink-0" />
                <span>{label}</span>
              </NavLink>
            ))}
          </div>
        </div>
      )}
    </header>
  );
}
