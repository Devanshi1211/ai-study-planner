import { Link } from "react-router-dom";
import { ArrowRight } from "lucide-react";

export default function FeatureCard({ bgClass, icon: Icon, iconColor, title, description, illustration, to }) {
  return (
    <div className={`${bgClass} border border-[#E2E8F0] rounded-2xl p-6 flex flex-col justify-between transition-transform duration-150 hover:-translate-y-0.5`}>
      <div>
        <div className="flex items-center gap-2.5 mb-2">
          <Icon className="w-5 h-5 shrink-0" style={{ color: iconColor }} />
          <h3 className="text-[18px] font-semibold text-[#111827]">{title}</h3>
        </div>
        <p className="text-[14px] text-[#475569] leading-relaxed">{description}</p>
      </div>

      <div className="my-5 flex justify-center">
        <img src={illustration} alt={title} className="h-24 w-auto object-contain" />
      </div>

      <Link
        to={to}
        className="inline-flex items-center justify-center gap-2 bg-white border border-[#E2E8F0] text-[#111827] text-[14px] font-semibold rounded-xl py-2.5 px-4 hover:bg-slate-50 transition-colors"
      >
        <span>Explore</span>
        <ArrowRight className="w-4 h-4" />
      </Link>
    </div>
  );
}
