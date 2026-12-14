export default function MetricCard({ bgClass, icon: Icon, iconColor, label, value }) {
  return (
    <div className={`${bgClass} border border-[#E2E8F0] rounded-2xl p-5 flex items-center gap-4 min-h-[104px]`}>
      <div className="w-12 h-12 rounded-xl bg-white border border-[#E2E8F0] flex items-center justify-center shrink-0">
        <Icon className="w-6 h-6" style={{ color: iconColor }} />
      </div>
      <div>
        <div className="text-[13px] font-medium text-[#64748B] mb-0.5">{label}</div>
        <div className="text-[24px] font-bold text-[#111827] leading-tight">{value}</div>
      </div>
    </div>
  );
}
