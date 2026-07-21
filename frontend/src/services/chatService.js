import api from "./api";

export const createSession = async (title = "New Chat") => {
  const res = await api.post("/chat/session", {
    title,
  });

  return res.data; // { session_id: "..." }
};

export const askQuestion = async (sessionId, question) => {
  const res = await api.post("/chat/ask", {
    session_id: sessionId,
    question,
  });

  return res.data;
};

export const getMessages = async (sessionId) => {
  const res = await api.get(`/chat/history/${sessionId}`);

  return res.data;
};