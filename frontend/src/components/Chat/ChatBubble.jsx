import { motion } from "framer-motion";
import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";
import { FaUser, FaRobot } from "react-icons/fa";

function ChatBubble({ text, user }) {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className={`flex gap-4 ${
        user ? "justify-end" : "justify-start"
      }`}
    >
      {!user && (
        <div className="w-10 h-10 rounded-full bg-cyan-500 flex items-center justify-center shrink-0">
          <FaRobot />
        </div>
      )}

      <div
        className={`max-w-3xl px-6 py-4 rounded-3xl ${
        user
  ? "bg-gradient-to-r from-cyan-500 to-blue-600 text-white shadow-lg shadow-cyan-500/30"
  : "bg-slate-800/70 backdrop-blur-xl border border-white/10 text-slate-200"
        }`}
      >
  <div className="prose prose-invert max-w-none prose-headings:text-cyan-300 prose-strong:text-white prose-a:text-cyan-400">
  <ReactMarkdown remarkPlugins={[remarkGfm]}>
    {text}
  </ReactMarkdown>
</div>
      </div>

      {user && (
        <div className="w-10 h-10 rounded-full bg-slate-700 flex items-center justify-center shrink-0">
          <FaUser />
        </div>
      )}
    </motion.div>
  );
}

export default ChatBubble;