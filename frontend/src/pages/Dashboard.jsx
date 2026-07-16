import { useEffect, useState } from "react";

import Navbar from "../components/Navbar/Navbar";
import Sidebar from "../components/Sidebar/Sidebar";
import ChatWindow from "../components/Chat/ChatWindow";
import ChatInput from "../components/Chat/ChatInput";
import UploadModal from "../components/Upload/UploadModal";

import { getDocuments } from "../services/documentService";
import { askQuestion, getMessages } from "../services/chatService";

function Dashboard() {

  const [documents, setDocuments] = useState([]);
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    loadDocuments();
    loadMessages();
  }, []);

  async function loadDocuments() {
    const docs = await getDocuments();
    setDocuments(docs);
  }

  async function loadMessages() {
    const chats = await getMessages();
    setMessages(chats);
  }

  function handleUpload(doc) {
    setDocuments((prev) => [...prev, doc]);
  }

  async function handleSend(question) {

    setLoading(true);

    await askQuestion(question);

    const chats = await getMessages();

    setMessages([...chats]);

    setLoading(false);
  }

  return (
    <div className="h-screen flex bg-slate-950 text-white">

      <Sidebar documents={documents} />

      <div className="flex-1 flex flex-col">

        <Navbar />

        <div className="p-6">

          <UploadModal onUpload={handleUpload} />

        </div>

       <ChatWindow
  messages={messages}
  loading={loading}
/>

        <ChatInput
          onSend={handleSend}
          loading={loading}
        />

      </div>

    </div>
  );
}

export default Dashboard;