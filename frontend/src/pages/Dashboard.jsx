import { useEffect, useState } from "react";

import Navbar from "../components/Navbar/Navbar";
import Sidebar from "../components/Sidebar/Sidebar";
import ChatWindow from "../components/Chat/ChatWindow";
import ChatInput from "../components/Chat/ChatInput";
import UploadModal from "../components/Upload/UploadModal";

import { 
  createSession,
  askQuestion,
  getMessages
} from "../services/chatService";

import { getDocuments } from "../services/documentService";


function Dashboard() {

  const [documents, setDocuments] = useState([]);
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const [sessionId, setSessionId] = useState(null);


  useEffect(() => {
    initializeChat();
    loadDocuments();
  }, []);


  async function initializeChat() {

    let savedSession = localStorage.getItem("sessionId");


    if (!savedSession) {

      const session = await createSession(
        "Industrial AI Chat"
      );

      savedSession = session.session_id;

      localStorage.setItem(
        "sessionId",
        savedSession
      );
    }


    setSessionId(savedSession);

    loadMessages(savedSession);
  }



  async function loadDocuments() {

    const docs = await getDocuments();

    setDocuments(docs);

  }



  async function loadMessages(id) {

    if (!id) return;


    const chats = await getMessages(id);


    setMessages(chats);

  }



  async function handleUpload() {

    // Reload from backend after upload
    await loadDocuments();

  }



  async function handleSend(question) {


    if (!sessionId) return;


    setLoading(true);


    try {

      await askQuestion(
        sessionId,
        question
      );


      const chats = await getMessages(
        sessionId
      );


      setMessages(chats);


    } catch (error) {

      console.error(
        "Chat error:",
        error
      );

    }


    setLoading(false);

  }



  return (

    <div className="h-screen flex bg-slate-950 text-white">


      <Sidebar 
        documents={documents}
      />


      <div className="flex-1 flex flex-col">


        <Navbar />


        <div className="p-6">

          <UploadModal 
            onUpload={handleUpload}
          />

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