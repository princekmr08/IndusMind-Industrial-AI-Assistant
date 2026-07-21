import api from "./api";


export const semanticSearch = async (
  query,
  topK = 5
) => {

  const res = await api.post("/search", {

    query,

    top_k: topK,

  });


  return res.data;

};