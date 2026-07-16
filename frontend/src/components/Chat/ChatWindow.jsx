import { useEffect, useRef } from "react";
import ChatBubble from "./ChatBubble";
import TypingIndicator from "../Common/TypingIndicator";

function ChatWindow({ messages, loading }) {

  const bottomRef = useRef(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({
      behavior: "smooth",
    });
  }, [messages]);

  return (
    <div
      className="
        flex-1
        overflow-y-auto
        p-8
        bg-gradient-to-b
        from-[#060b1d]
        to-[#020617]
      "
    >
      <div className="max-w-5xl mx-auto space-y-6">

        {messages.map((chat) => (
  <ChatBubble
    key={chat.id}
    text={chat.text}
    user={chat.user}
  />
))}

{loading && <TypingIndicator />}

<div ref={bottomRef} />

      </div>
    </div>
  );
}

export default ChatWindow;