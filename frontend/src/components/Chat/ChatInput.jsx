import { useState } from "react";
import { FaPaperPlane, FaPaperclip, FaMicrophone } from "react-icons/fa";
import Button from "../Common/Button";

function ChatInput({ onSend, loading }) {
  const [question, setQuestion] = useState("");

  const handleSend = () => {
    if (!question.trim()) return;

    onSend(question);

    setQuestion("");
  };

  const handleKeyDown = (e) => {
    if (e.key === "Enter") {
      handleSend();
    }
  };

  return (
    <div className="border-t border-white/10 bg-slate-900/80 backdrop-blur-xl p-5">

      <div className="max-w-5xl mx-auto">

        <div
          className="
            flex
            items-center
            gap-3
            rounded-full
            border
            border-slate-700
            bg-slate-800/70
            px-4
            py-3
            shadow-xl
          "
        >
          <button
            className="text-slate-400 hover:text-cyan-400 transition"
          >
            <FaPaperclip size={18} />
          </button>

          <input
            type="text"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Ask anything about your industrial documents..."
            className="
              flex-1
              bg-transparent
              outline-none
              text-white
              placeholder:text-slate-400
            "
          />

          <button
            className="text-slate-400 hover:text-cyan-400 transition"
          >
            <FaMicrophone size={18} />
          </button>

          <Button
            onClick={handleSend}
            className="h-12 w-12 p-0 flex items-center justify-center rounded-full"
          >
            {loading ? "..." : <FaPaperPlane />}
          </Button>

        </div>

      </div>

    </div>
  );
}

export default ChatInput;