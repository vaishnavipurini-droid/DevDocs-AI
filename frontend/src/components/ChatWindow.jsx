import { useState, useEffect, useRef } from "react";
import MessageBubble from "./MessageBubble";
import PromptCards from "./PromptCards";
import { sendMessage } from "../services/api";
import LoadingDots from "./LoadingDots";
import ExportChatButton from "./ExportChatButton";
import { typeWriter } from "../utils/typewriter";

export default function ChatWindow() {

  const [messages, setMessages] = useState(() => {

    try {

      const saved =
        localStorage.getItem(
          "chat_history"
        );

      return saved
        ? JSON.parse(saved)
        : [];

    } catch {

      return [];

    }

  });

  const [input, setInput] = useState("");

  const [loading, setLoading] = useState(false);

  const messagesEndRef = useRef(null);

  useEffect(() => {

    localStorage.setItem(
      "chat_history",
      JSON.stringify(messages)
    );

  }, [messages]);

  useEffect(() => {

    messagesEndRef.current?.scrollIntoView({
      behavior: "smooth",
    });

  }, [messages, loading]);

  const handleSend = async (customPrompt = null) => {

    const userMessage =
      customPrompt || input;

    if (!userMessage.trim()) return;

    setMessages((prev) => [
      ...prev,
      {
        sender: "user",
        text: userMessage,
      },
    ]);

    setInput("");

    setLoading(true);

    try {

      const answer =
        await sendMessage(
          userMessage
        );

      let botMessageIndex;

      setMessages((prev) => {

        botMessageIndex =
          prev.length;

        return [
          ...prev,
          {
            sender: "bot",
            text: "",
          },
        ];

      });

      await typeWriter(
        answer,
        (currentText) => {

          setMessages((prev) => {

            const updated =
              [...prev];

            if (
              updated[
                botMessageIndex
              ]
            ) {

              updated[
                botMessageIndex
              ] = {
                sender: "bot",
                text: currentText,
              };

            }

            return updated;

          });

        },
        5
      );

    } catch (error) {

      console.error(
        "Frontend Error:",
        error
      );

      setMessages((prev) => [
        ...prev,
        {
          sender: "bot",
          text:
            "Error connecting to backend.",
        },
      ]);

    } finally {

      setLoading(false);

    }
  };

  const handlePromptClick = (
    prompt
  ) => {

    handleSend(prompt);

  };

  const handleKeyDown = (e) => {

    if (e.key === "Enter") {

      handleSend();

    }

  };

  return (
    <div className="flex flex-col flex-1 bg-white rounded-xl overflow-hidden shadow">

      <div className="p-4 border-b bg-gray-50 flex justify-end">

        <ExportChatButton
          messages={messages}
        />

      </div>

      <div className="flex-1 overflow-y-auto p-6">

        {messages.length === 0 && (

          <div className="text-center text-gray-500 mt-20">

            <h2 className="text-3xl font-bold mb-3 text-gray-800">
              DevDocs AI
            </h2>

            <p className="mb-6">
              <p className="mb-6">
  Your AI-powered developer assistant.
  Ask questions about documentation,
  understand technical concepts, and
  troubleshoot coding errors.
</p>
            </p>

            <PromptCards
              onSelect={
                handlePromptClick
              }
            />

          </div>

        )}

        {messages.map(
          (msg, index) => (

            <MessageBubble
              key={index}
              message={msg.text}
              sender={msg.sender}
            />

          )
        )}

        {loading && (

          <div className="my-4 flex justify-start">

            <div className="bg-white border border-gray-200 rounded-2xl px-4 py-3 shadow-sm">

              <div className="text-xs font-semibold text-blue-600 mb-2">
                🤖 DevDocs AI
              </div>

              <LoadingDots />

            </div>

          </div>

        )}

        <div ref={messagesEndRef} />

      </div>

      <div className="border-t border-gray-300 bg-gray-100 p-4">

        <div className="flex gap-2">

          <input
            type="text"
            value={input}
            onChange={(e) =>
              setInput(
                e.target.value
              )
            }
            onKeyDown={
              handleKeyDown
            }
            placeholder="Ask anything..."
            className="
              flex-1
              border
              border-gray-300
              rounded-lg
              p-3
              outline-none
              bg-white
              text-black
              placeholder-gray-500
            "
          />

          <button
            onClick={() =>
              handleSend()
            }
            className="
              bg-blue-600
              hover:bg-blue-700
              text-white
              px-6
              py-3
              rounded-lg
              transition
            "
          >
            Send
          </button>

        </div>

      </div>

    </div>
  );
}