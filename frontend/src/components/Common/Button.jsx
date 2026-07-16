import { motion } from "framer-motion";

function Button({
  children,
  onClick,
  className = "",
  type = "button",
}) {
  return (
    <motion.button
      whileHover={{ scale: 1.05 }}
      whileTap={{ scale: 0.95 }}
      type={type}
      onClick={onClick}
      className={`
        px-5
        py-3
        rounded-full
        bg-gradient-to-r
        from-cyan-500
        to-blue-500
        hover:from-cyan-400
        hover:to-blue-400
        text-white
        font-semibold
        shadow-lg
        shadow-cyan-500/30
        transition-all
        duration-300
        ${className}
      `}
    >
      {children}
    </motion.button>
  );
}

export default Button;