
import os

from dotenv import load_dotenv
from langchain_groq import ChatGroq

from backend.rag.retriever import get_retriever
from backend.memory.chat_memory import add_message, get_history

load_dotenv()

llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model="openai/gpt-oss-120b",
    temperature=0.3
)


def ask_llm(question):

    try:
        # Retrieve relevant developer documentation
        retriever = get_retriever()
        docs = retriever.invoke(question)

        if not docs:
            return (
                "I couldn't find relevant information in the "
                "uploaded documentation. Please upload the "
                "required developer documentation."
            )

        # Prepare document context
        context = "\n\n".join(
            doc.page_content for doc in docs
        )

        # Collect source filenames and PDF page numbers
        sources = []

        for doc in docs:
            source = doc.metadata.get("source", "Unknown")
            page = doc.metadata.get("page")

            if page is not None:
                source = f"{source} (Page {page + 1})"

            if source not in sources:
                sources.append(source)

        # Retrieve conversation history
        history = get_history()

        history_text = "\n".join(
            f"{msg['role']}: {msg['content']}"
            for msg in history
        )

        prompt = f"""
You are DevDocs AI, an intelligent developer
documentation and troubleshooting assistant.

Your purpose is to help developers understand
technical documentation, programming concepts,
frameworks, APIs, and coding errors.

Follow these instructions carefully:

1. DOCUMENT-BASED ANSWERS
- Use the retrieved document context as your
  primary source of information.
- Do not invent facts or pretend information
  exists in the documentation.
- If the answer is not available in the context,
  clearly mention that.

2. TECHNICAL EXPLANATIONS
- Explain technical concepts in simple language.
- Break complex topics into understandable steps.
- Explain technical terminology when necessary.
- Use examples when supported by the context.

3. ERROR TROUBLESHOOTING
When a user asks about an error:
- Explain what the error means.
- Identify the likely cause if the context supports it.
- Provide step-by-step troubleshooting instructions.
- Include relevant code or commands when supported.
- Do not claim an unverified solution is guaranteed.

4. PROGRAMMING QUESTIONS
- Explain code and technical workflows clearly.
- Use readable code formatting.
- Explain the purpose of important code sections.
- Avoid unnecessary complexity.

5. CONVERSATION MEMORY
- Use previous conversation history only when
  the user refers to earlier messages or context.
- Do not let unrelated previous questions affect
  the current answer.

6. RESPONSE STYLE
- Be clear, professional, and beginner-friendly.
- Use headings and numbered steps when useful.
- Avoid unnecessarily long answers.
- Never claim to have executed or tested code.

Conversation History:
{history_text}

Retrieved Developer Documentation:
{context}

User Question:
{question}

Provide your answer:
"""

        response = llm.invoke(prompt)

        add_message("User", question)
        add_message("Assistant", response.content)

        source_text = "\n".join(sources)

        return (
            f"{response.content}\n\n"
            f"Sources:\n{source_text}"
        )

    except Exception as e:

        print(f"Chat Error: {e}")

        return (
            "Sorry, I encountered an error while "
            "processing your question. Please try again."
        )
