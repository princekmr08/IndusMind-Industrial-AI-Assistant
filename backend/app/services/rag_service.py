from app.services.memory import (
    MemoryService
)

from app.services.retrieval_service import (
    RetrievalService
)

from app.llm.groq_llm import GroqLLM

from app.prompts.rag_prompt import (
    RAG_PROMPT
)

from app.models.llm_response import (
    LLMResponse
)


class RAGService:

    llm = GroqLLM()

    @classmethod
    async def ask(

        cls,

        session_id,

        question

    ):

        history = await MemoryService.get_history(
            session_id
        )

        retrieved = await RetrievalService.retrieve(
            question,
            5
        )

        history_text = "\n".join(

            [

                f"{x['role']} : {x['content']}"

                for x in history

            ]

        )

        context = "\n\n".join(

            [

                x["content"]

                for x in retrieved

            ]

        )

        prompt = RAG_PROMPT.format(

            history=history_text,

            context=context,

            question=question

        )

        answer = await cls.llm.generate(
            prompt
        )

        await MemoryService.add_message(

            session_id,

            "user",

            question

        )

        await MemoryService.add_message(

            session_id,

            "assistant",

            answer

        )

        # chunks = await RetrievalService.retrieve(question, 5)
        chunks = retrieved

        if not chunks:
            return {
                "answer": "No relevant document found.",
                "sources": [],
                "confidence": 0
            }

        best_distance = chunks[0]["distance"]

        confidence = round((1 / (1 + best_distance)) * 100, 2)



        return LLMResponse(

            answer=answer,

            sources=list({
              chunk["metadata"]["filename"]
             for chunk in chunks
                }),
            confidence=confidence

        )
    