import { useEffect, useState } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { AlertCircle, Loader, ArrowLeft } from 'lucide-react';
import * as api from '@/services/api';

interface AnalysisResult {
  summary: string;
  overall_sentiment?: {
    positive: number;
    neutral: number;
    negative: number;
  };
  themes?: string[];
  pain_points?: string[];
  personas?: string[];
  feature_requests?: string[];
  recommendations?: string[];
  [key: string]: any;
}

interface Session {
  id: number;
  project_name: string;
  description?: string | null;
  analysis_type: string;
  priority: string;
  status: string;
  uploaded_file_name?: string | null;
  analysis_completed_at?: string | null;
  analysis_result?: AnalysisResult | string | null;
}

export default function Insights() {
  const { sessionId } = useParams<{ sessionId: string }>();
  const navigate = useNavigate();
  const [session, setSession] = useState<Session | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const fetchSession = async () => {
      if (!sessionId) {
        setError("Session ID not provided");
        setIsLoading(false);
        return;
      }

      try {
        setIsLoading(true);
        setError("");
        const data = await api.getSession(parseInt(sessionId));
        
        // Parse analysis_result if it's a string
        if (data.analysis_result && typeof data.analysis_result === 'string') {
          try {
            data.analysis_result = JSON.parse(data.analysis_result);
          } catch {
            // Failed to parse analysis_result, use as-is
          }
        }
        
        setSession(data);
      } catch (err) {
        const errorMessage =
          err instanceof Error ? err.message : "Failed to fetch session";
        setError(errorMessage);
        setSession(null);
      } finally {
        setIsLoading(false);
      }
    };

    fetchSession();
  }, [sessionId]);

  const formatDate = (dateString: string | null) => {
    if (!dateString) return "N/A";
    const date = new Date(dateString);
    return date.toLocaleDateString("en-US", {
      month: "short",
      day: "numeric",
      year: "numeric",
      hour: "2-digit",
      minute: "2-digit",
    });
  };

  const getPriorityColor = (priority: string) => {
    switch (priority) {
      case "critical":
        return "text-red-600 bg-red-50";
      case "high":
        return "text-orange-600 bg-orange-50";
      case "medium":
        return "text-blue-600 bg-blue-50";
      case "low":
        return "text-green-600 bg-green-50";
      default:
        return "text-gray-600 bg-gray-50";
    }
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case "completed":
        return "text-green-600 bg-green-50";
      case "analyzing":
        return "text-blue-600 bg-blue-50";
      case "failed":
        return "text-red-600 bg-red-50";
      case "pending":
        return "text-yellow-600 bg-yellow-50";
      default:
        return "text-gray-600 bg-gray-50";
    }
  };

  if (isLoading) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-900 to-slate-800 flex items-center justify-center">
        <div className="flex flex-col items-center gap-3">
          <Loader className="w-8 h-8 text-blue-400 animate-spin" />
          <p className="text-slate-300">Loading analysis...</p>
        </div>
      </div>
    );
  }

  if (error || !session) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-slate-900 to-slate-800 py-12 px-4">
        <div className="max-w-2xl mx-auto">
          <button
            onClick={() => navigate("/dashboard")}
            className="flex items-center gap-2 text-blue-400 hover:text-blue-300 mb-6 transition"
          >
            <ArrowLeft className="w-4 h-4" />
            Back to Dashboard
          </button>

          <div className="bg-slate-800 rounded-lg border border-slate-700 p-8">
            <div className="flex items-start gap-4">
              <AlertCircle className="w-6 h-6 text-red-500 flex-shrink-0 mt-1" />
              <div>
                <h2 className="text-xl font-bold text-white mb-2">
                  Unable to Load Analysis
                </h2>
                <p className="text-slate-300 mb-4">
                  {error || "Session not found"}
                </p>
                <button
                  onClick={() => navigate("/dashboard")}
                  className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded transition"
                >
                  Return to Dashboard
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    );
  }

  const analysis = session.analysis_result;
  const hasAnalysis = analysis && Object.keys(analysis).length > 0;

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 to-slate-800 py-12 px-4">
      <div className="max-w-4xl mx-auto space-y-6">
        {/* Header with Back Button */}
        <button
          onClick={() => navigate("/dashboard")}
          className="flex items-center gap-2 text-blue-400 hover:text-blue-300 transition"
        >
          <ArrowLeft className="w-4 h-4" />
          Back to Dashboard
        </button>

        {/* Session Info Card */}
        <div className="bg-slate-800 rounded-lg border border-slate-700 p-8 space-y-6">
          {/* Title and Status */}
          <div>
            <h1 className="text-3xl font-bold text-white mb-2">
              {session.project_name}
            </h1>
            {session.description && (
              <p className="text-slate-400 mb-4">{session.description}</p>
            )}
            <div className="flex flex-wrap gap-3">
              <span
                className={`px-4 py-2 rounded-lg font-semibold text-sm ${getStatusColor(
                  session.status
                )}`}
              >
                Status: {session.status.charAt(0).toUpperCase() + session.status.slice(1)}
              </span>
              <span
                className={`px-4 py-2 rounded-lg font-semibold text-sm ${getPriorityColor(
                  session.priority
                )}`}
              >
                Priority: {session.priority.charAt(0).toUpperCase() + session.priority.slice(1)}
              </span>
            </div>
          </div>

          {/* Session Details Grid */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6 pt-6 border-t border-slate-700">
            <div>
              <p className="text-slate-400 text-sm mb-2">Analysis Type</p>
              <p className="text-white font-semibold">
                {session.analysis_type.charAt(0).toUpperCase() +
                  session.analysis_type.slice(1)}
              </p>
            </div>
            <div>
              <p className="text-slate-400 text-sm mb-2">Uploaded File</p>
              <p className="text-white font-semibold">
                {session.uploaded_file_name || "—"}
              </p>
            </div>
            <div>
              <p className="text-slate-400 text-sm mb-2">Analysis Completed</p>
              <p className="text-white font-semibold">
                {formatDate(session.analysis_completed_at)}
              </p>
            </div>
            <div>
              <p className="text-slate-400 text-sm mb-2">Session Status</p>
              <p className="text-white font-semibold">
                {session.status === "completed"
                  ? "Ready for Review"
                  : session.status === "failed"
                  ? "Analysis Failed"
                  : "Processing"}
              </p>
            </div>
          </div>

          {/* Navigation Buttons */}
          {session.status === "completed" && (
            <div className="flex flex-wrap gap-3 pt-6 border-t border-slate-700">
              <button
                onClick={() => navigate(`/chat/${session.id}`)}
                className="bg-blue-600 hover:bg-blue-700 text-white px-4 py-2 rounded-lg transition font-medium"
              >
                Chat with AI
              </button>
              <button
                onClick={() => navigate(`/report/${session.id}`)}
                className="bg-purple-600 hover:bg-purple-700 text-white px-4 py-2 rounded-lg transition font-medium"
              >
                Generate Report
              </button>
            </div>
          )}
        </div>

        {/* Analysis Results */}
        {session.status === "completed" && hasAnalysis ? (
          <div className="space-y-6">
            {/* Summary */}
            {analysis.summary && (
              <div className="bg-slate-800 rounded-lg border border-slate-700 p-8">
                <h2 className="text-2xl font-bold text-white mb-4">Summary</h2>
                <p className="text-slate-300 leading-relaxed">
                  {analysis.summary}
                </p>
              </div>
            )}

            {/* Sentiment Analysis */}
            {analysis.overall_sentiment && (
              <div className="bg-slate-800 rounded-lg border border-slate-700 p-8">
                <h2 className="text-2xl font-bold text-white mb-6">
                  Sentiment Analysis
                </h2>
                <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                  <div className="bg-green-900 bg-opacity-30 rounded-lg p-4 border border-green-700">
                    <p className="text-green-400 text-sm mb-2">Positive</p>
                    <p className="text-3xl font-bold text-green-300">
                      {analysis.overall_sentiment.positive}
                    </p>
                  </div>
                  <div className="bg-blue-900 bg-opacity-30 rounded-lg p-4 border border-blue-700">
                    <p className="text-blue-400 text-sm mb-2">Neutral</p>
                    <p className="text-3xl font-bold text-blue-300">
                      {analysis.overall_sentiment.neutral}
                    </p>
                  </div>
                  <div className="bg-red-900 bg-opacity-30 rounded-lg p-4 border border-red-700">
                    <p className="text-red-400 text-sm mb-2">Negative</p>
                    <p className="text-3xl font-bold text-red-300">
                      {analysis.overall_sentiment.negative}
                    </p>
                  </div>
                </div>
              </div>
            )}

            {/* Themes */}
            {analysis.themes && analysis.themes.length > 0 && (
              <div className="bg-slate-800 rounded-lg border border-slate-700 p-8">
                <h2 className="text-2xl font-bold text-white mb-4">
                  Key Themes
                </h2>
                <div className="space-y-2">
                  {analysis.themes.map((theme, index) => (
                    <div key={index} className="flex items-start gap-3">
                      <span className="text-blue-400 font-bold">•</span>
                      <p className="text-slate-300">{theme}</p>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Pain Points */}
            {analysis.pain_points && analysis.pain_points.length > 0 && (
              <div className="bg-slate-800 rounded-lg border border-slate-700 p-8">
                <h2 className="text-2xl font-bold text-white mb-4">
                  Pain Points
                </h2>
                <div className="space-y-2">
                  {analysis.pain_points.map((point, index) => (
                    <div key={index} className="flex items-start gap-3">
                      <span className="text-red-400 font-bold">•</span>
                      <p className="text-slate-300">{point}</p>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Personas */}
            {analysis.personas && analysis.personas.length > 0 && (
              <div className="bg-slate-800 rounded-lg border border-slate-700 p-8">
                <h2 className="text-2xl font-bold text-white mb-4">
                  User Personas
                </h2>
                <div className="space-y-2">
                  {analysis.personas.map((persona, index) => (
                    <div key={index} className="flex items-start gap-3">
                      <span className="text-purple-400 font-bold">•</span>
                      <p className="text-slate-300">{persona}</p>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Feature Requests */}
            {analysis.feature_requests && analysis.feature_requests.length > 0 && (
              <div className="bg-slate-800 rounded-lg border border-slate-700 p-8">
                <h2 className="text-2xl font-bold text-white mb-4">
                  Feature Requests
                </h2>
                <div className="space-y-2">
                  {analysis.feature_requests.map((request, index) => (
                    <div key={index} className="flex items-start gap-3">
                      <span className="text-yellow-400 font-bold">•</span>
                      <p className="text-slate-300">{request}</p>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {/* Recommendations */}
            {analysis.recommendations && analysis.recommendations.length > 0 && (
              <div className="bg-slate-800 rounded-lg border border-slate-700 p-8">
                <h2 className="text-2xl font-bold text-white mb-4">
                  Recommendations
                </h2>
                <ol className="space-y-3">
                  {analysis.recommendations.map((rec, index) => (
                    <li key={index} className="flex gap-3">
                      <span className="text-green-400 font-bold flex-shrink-0">
                        {index + 1}.
                      </span>
                      <p className="text-slate-300">{rec}</p>
                    </li>
                  ))}
                </ol>
              </div>
            )}
          </div>
        ) : !hasAnalysis && session.status !== "completed" ? (
          <div className="bg-slate-800 rounded-lg border border-slate-700 p-8">
            <div className="text-center">
              <h2 className="text-2xl font-bold text-white mb-2">
                Analysis Not Available
              </h2>
              <p className="text-slate-400 mb-4">
                This session is still processing. Please check back later.
              </p>
              <p className="text-slate-500 text-sm">
                Current status: {session.status}
              </p>
            </div>
          </div>
        ) : !hasAnalysis ? (
          <div className="bg-slate-800 rounded-lg border border-slate-700 p-8">
            <div className="text-center">
              <AlertCircle className="w-12 h-12 text-yellow-500 mx-auto mb-4" />
              <h2 className="text-2xl font-bold text-white mb-2">
                No Analysis Results
              </h2>
              <p className="text-slate-400">
                The analysis results are not available for this session.
              </p>
            </div>
          </div>
        ) : null}
      </div>
    </div>
  );
}
