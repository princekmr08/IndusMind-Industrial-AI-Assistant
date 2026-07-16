function TypingIndicator() {
  return (
    <div className="flex justify-start">

      <div className="bg-slate-800 rounded-3xl px-6 py-4">

        <p className="text-slate-300 mb-3">

          🤖 IndusMind is thinking...

        </p>

        <div className="flex gap-2">

          <span className="w-2 h-2 bg-cyan-400 rounded-full animate-bounce"></span>

          <span
            className="w-2 h-2 bg-cyan-400 rounded-full animate-bounce"
            style={{ animationDelay: "0.2s" }}
          ></span>

          <span
            className="w-2 h-2 bg-cyan-400 rounded-full animate-bounce"
            style={{ animationDelay: "0.4s" }}
          ></span>

        </div>

      </div>

    </div>
  );
}

export default TypingIndicator;