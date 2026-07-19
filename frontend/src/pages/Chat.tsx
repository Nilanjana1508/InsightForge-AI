import { useEffect, useState, useRef } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { Send, AlertCircle, Loader, ArrowLeft } from 'lucide-react';
import * as api from '@/services/api';

interface ChatMessage {
  id: string;
  role: 'user' | 'assistant';
  content: string;
  timestamp: Date;
}

export default function Chat() {
  const { sessionId } = useParams<{ sessionId: string }>();
  const navigate = useNavigate();
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState('');
  const [sessionNotFound, setSessionNotFound] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  // Scroll to bottom of chat
  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  // Validate session exists on mount
  useEffect(() => {
    if (!sessionId) {
      setSessionNotFound(true);
      return;
    }

    const validateSession = async () => {
      try {
        await api.getSession(parseInt(sessionId));
      } catch (err) {
        // Distinguish between session not found (404) and other errors
        if (err instanceof Error && err.message.includes('404')) {
          setSessionNotFound(true);
        } else {
          setError(
            err instanceof Error ? err.message : 'Failed to load session'
          );
          setSessionNotFound(true);
        }
      }
    };

    validateSession();
  }, [sessionId]);

  const handleSendMessage = async () => {
    // Validate question is not empty
    if (!inputValue.trim()) {
      setError('Please enter a question');
      return;
    }

    if (!sessionId) {
      setError('Session ID not available');
      return;
    }

    const userQuestion = inputValue;
    setInputValue('');
    setError('');

    // Add user message to chat history
    const userMessage: ChatMessage = {
      id: Date.now().toString(),
      role: 'user',
      content: userQuestion,
      timestamp: new Date(),
    };

    setMessages((prev) => [...prev, userMessage]);

    // Disable input and show loading
    setIsLoading(true);

    try {
      // Send question to backend
      const response = await api.askQuestion(parseInt(sessionId), userQuestion);

      // Add AI response to chat history
      const assistantMessage: ChatMessage = {
        id: (Date.now() + 1).toString(),
        role: 'assistant',
        content: response.answer,
        timestamp: new Date(),
      };

      setMessages((prev) => [...prev, assistantMessage]);
    } catch (err) {
      // Handle API errors
      const errorMessage =
        err instanceof Error ? err.message : 'Failed to get response from AI';
      setError(errorMessage);

      // Remove user message if request failed
      setMessages((prev) => prev.slice(0, -1));
    } finally {
      // Clear loading state
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === 'Enter' && !e.shiftKey && !isLoading) {
      e.preventDefault();
      handleSendMessage();
    }
  };

  if (sessionNotFound) {
    return (
      <div className="min-h-screen bg-slate-50 flex items-center justify-center p-4">
        <div className="max-w-md w-full bg-white rounded-lg shadow-md border border-slate-200 p-8 text-center">
          <AlertCircle className="w-12 h-12 text-red-500 mx-auto mb-4" />
          <h2 className="text-xl font-bold text-slate-900 mb-2">
            Session Not Found
          </h2>
          <p className="text-slate-600 mb-4">
            Unable to load the chat session. Please go back to the dashboard
            and select a valid session.
          </p>
          <button
            onClick={() => navigate('/dashboard')}
            className="inline-block bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 transition font-medium"
          >
            Back to Dashboard
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-slate-50 flex flex-col">
      {/* Header */}
      <div className="bg-white border-b border-slate-200 shadow-sm">
        <div className="max-w-7xl mx-auto px-6 py-6">
          <button
            onClick={() => navigate(`/session/${sessionId}`)}
            className="flex items-center gap-2 text-blue-600 hover:text-blue-700 mb-3 transition"
          >
            <ArrowLeft className="w-4 h-4" />
            Back to Insights
          </button>
          <h1 className="text-3xl font-bold text-slate-900">Ask AI Questions</h1>
          <p className="text-slate-600 mt-2">
            Ask questions about your analysis results and get instant insights.
          </p>
        </div>
      </div>

      {/* Main Chat Area */}
      <main className="flex-1 flex flex-col max-w-4xl w-full mx-auto px-6 py-8 gap-6">
        {/* Chat Messages */}
        <div className="flex-1 bg-white rounded-lg shadow-md border border-slate-200 p-6 overflow-y-auto">
          {messages.length === 0 ? (
            <div className="flex flex-col items-center justify-center h-full text-center">
              <div className="w-16 h-16 mx-auto mb-4 rounded-full bg-slate-100 flex items-center justify-center">
                <svg
                  className="w-8 h-8 text-slate-400"
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M8 12h.01M12 12h.01M16 12h.01M21 12c0 4.418-4.03 8-9 8a9.863 9.863 0 01-4.255-.949L3 20l1.395-3.72C3.512 15.042 3 13.574 3 12c0-4.418 4.03-8 9-8s9 3.582 9 8z"
                  />
                </svg>
              </div>
              <h3 className="text-lg font-semibold text-slate-900 mb-2">
                Start a Conversation
              </h3>
              <p className="text-slate-600 max-w-sm">
                Ask questions about your analysis, insights, and
                recommendations. I&apos;m here to help!
              </p>
            </div>
          ) : (
            <div className="space-y-4">
              {messages.map((message) => (
                <div
                  key={message.id}
                  className={`flex ${
                    message.role === 'user' ? 'justify-end' : 'justify-start'
                  }`}
                >
                  <div
                    className={`max-w-xl px-4 py-3 rounded-lg ${
                      message.role === 'user'
                        ? 'bg-blue-600 text-white rounded-br-none'
                        : 'bg-slate-100 text-slate-900 rounded-bl-none'
                    }`}
                  >
                    <p className="text-sm whitespace-pre-wrap">
                      {message.content}
                    </p>
                    <p
                      className={`text-xs mt-2 ${
                        message.role === 'user'
                          ? 'text-blue-100'
                          : 'text-slate-500'
                      }`}
                    >
                      {message.timestamp.toLocaleTimeString([], {
                        hour: '2-digit',
                        minute: '2-digit',
                      })}
                    </p>
                  </div>
                </div>
              ))}

              {/* Loading indicator */}
              {isLoading && (
                <div className="flex justify-start">
                  <div className="max-w-xl px-4 py-3 rounded-lg bg-slate-100 text-slate-900 rounded-bl-none">
                    <div className="flex items-center gap-2">
                      <Loader className="w-4 h-4 animate-spin text-slate-600" />
                      <p className="text-sm text-slate-600">AI is thinking...</p>
                    </div>
                  </div>
                </div>
              )}

              <div ref={messagesEndRef} />
            </div>
          )}
        </div>

        {/* Error Message */}
        {error && (
          <div className="bg-red-50 border border-red-200 rounded-lg p-4 flex items-start gap-3">
            <AlertCircle className="w-5 h-5 text-red-600 flex-shrink-0 mt-0.5" />
            <div>
              <p className="text-red-800 font-semibold text-sm">Error</p>
              <p className="text-red-700 text-sm mt-1">{error}</p>
            </div>
          </div>
        )}

        {/* Input Area */}
        <div className="bg-white rounded-lg shadow-md border border-slate-200 p-4">
          <div className="flex gap-3">
            <input
              type="text"
              value={inputValue}
              onChange={(e) => {
                setInputValue(e.target.value);
                setError('');
              }}
              onKeyPress={handleKeyPress}
              disabled={isLoading}
              placeholder="Ask a question about the analysis..."
              className="flex-1 px-4 py-3 border border-slate-300 rounded-lg focus:outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-200 disabled:bg-slate-50 disabled:text-slate-500 disabled:cursor-not-allowed"
            />
            <button
              onClick={handleSendMessage}
              disabled={isLoading || !inputValue.trim()}
              className="bg-blue-600 hover:bg-blue-700 disabled:bg-slate-300 disabled:cursor-not-allowed text-white px-6 py-3 rounded-lg transition font-medium flex items-center gap-2"
            >
              {isLoading ? (
                <>
                  <Loader className="w-4 h-4 animate-spin" />
                  <span>Sending...</span>
                </>
              ) : (
                <>
                  <Send className="w-4 h-4" />
                  <span>Send</span>
                </>
              )}
            </button>
          </div>
          <p className="text-xs text-slate-500 mt-2">
            Press Enter to send • Shift + Enter for new line
          </p>
        </div>
      </main>
    </div>
  );
}
