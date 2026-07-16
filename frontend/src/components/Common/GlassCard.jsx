function GlassCard({ children, className = "" }) {
  return (
    <div
      className={`rounded-3xl bg-white/5 backdrop-blur-xl border border-white/10 shadow-2xl ${className}`}
    >
      {children}
    </div>
  );
}

export default GlassCard;