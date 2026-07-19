import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { AlertCircle, Loader, Trash2 } from 'lucide-react';
import DashboardHeader from '@/components/DashboardHeader';
import DashboardSidebar from '@/components/DashboardSidebar';
import SummaryCards from '@/components/SummaryCards';
import QuickActions from '@/components/QuickActions';
import * as api from '@/services/api';

interface Session {
  id: number;
  project_name: string;
  analysis_type: string;
  priority: string;
  status: string;
  uploaded_file_name?: string | null;
  created_at: string;
  analysis_completed_at?: string | null;
}

export default function Dashboard() {
  const navigate = useNavigate();
  const [sessions, setSessions] = useState<Session[]>([]);
  const [filteredSessions, setFilteredSessions] = useState<Session[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState("");
  const [searchTerm, setSearchTerm] = useState("");

  useEffect(() => {
    const fetchSessions = async () => {
      try {
        setIsLoading(true);
        setError("");
        const data = await api.getSessions();
        setSessions(data || []);
        setFilteredSessions(data || []);
      } catch (err) {
        const errorMessage =
          err instanceof Error ? err.message : "Failed to fetch sessions";
        setError(errorMessage);
        setSessions([]);
        setFilteredSessions([]);
      } finally {
        setIsLoading(false);
      }
    };

    fetchSessions();
  }, []);

  useEffect(() => {
    const filtered = sessions.filter(session =>
      session.project_name.toLowerCase().includes(searchTerm.toLowerCase()) ||
      session.analysis_type.toLowerCase().includes(searchTerm.toLowerCase())
    );
    setFilteredSessions(filtered);
  }, [searchTerm, sessions]);

  const handleSessionClick = (sessionId: number) => {
    navigate(`/session/${sessionId}`);
  };

  const handleDeleteSession = async (e: React.MouseEvent, sessionId: number) => {
    e.stopPropagation();
    if (confirm('Are you sure you want to delete this session?')) {
      try {
        await api.deleteSession(sessionId);
        setSessions(sessions.filter(s => s.id !== sessionId));
      } catch (err) {
        alert('Failed to delete session');
      }
    }
  };

  const handleSearch = (term: string) => {
    setSearchTerm(term);
  };

  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    return date.toLocaleDateString("en-US", {
      month: "short",
      day: "numeric",
      year: "numeric",
    });
  };

  const getStatusColor = (status: string) => {
    switch (status) {
      case "completed":
        return "bg-green-100 text-green-800";
      case "analyzing":
        return "bg-blue-100 text-blue-800";
      case "failed":
        return "bg-red-100 text-red-800";
      case "pending":
      default:
        return "bg-yellow-100 text-yellow-800";
    }
  };

  const getPriorityColor = (priority: string) => {
    switch (priority) {
      case "critical":
        return "text-red-600";
      case "high":
        return "text-orange-600";
      case "medium":
        return "text-blue-600";
      case "low":
        return "text-green-600";
      default:
        return "text-gray-600";
    }
  };

  return (
    <div className="min-h-screen bg-slate-50">
      <DashboardSidebar />
      <div className="md:ml-64 flex flex-col min-h-screen">
        <DashboardHeader onSearch={handleSearch} />
        <main className="flex-1 overflow-auto">
          <div className="max-w-7xl mx-auto px-6 py-8 space-y-8">
            <SummaryCards />
            <QuickActions />

            <div className="bg-white rounded-lg shadow-sm border border-slate-200 overflow-hidden">
              <div className="px-6 py-6 border-b border-slate-200">
                <h2 className="text-xl font-bold text-slate-900">
                  Analysis Sessions
                </h2>
              </div>

              {isLoading && (
                <div className="flex items-center justify-center py-12">
                  <div className="flex flex-col items-center gap-3">
                    <Loader className="w-8 h-8 text-blue-600 animate-spin" />
                    <p className="text-slate-600">Loading sessions...</p>
                  </div>
                </div>
              )}

              {error && !isLoading && (
                <div className="flex items-start gap-3 p-6 bg-red-50 border-l-4 border-red-500">
                  <AlertCircle className="w-5 h-5 text-red-600 flex-shrink-0 mt-0.5" />
                  <div>
                    <p className="text-red-800 font-semibold">Error loading sessions</p>
                    <p className="text-red-700 text-sm mt-1">{error}</p>
                  </div>
                </div>
              )}

              {!isLoading && !error && sessions.length === 0 && (
                <div className="flex flex-col items-center justify-center py-16 px-6">
                  <div className="text-center max-w-md">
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
                          d="M12 6v6m0 0v6m0-6h6m0 0h6M6 12a6 6 0 11-12 0 6 6 0 0112 0z"
                        />
                      </svg>
                    </div>
                    <h3 className="text-lg font-semibold text-slate-900 mb-2">
                      No analysis sessions yet
                    </h3>
                    <p className="text-slate-600 text-sm mb-6">
                      Get started by uploading a document to create your first
                      analysis session.
                    </p>
                    <button
                      onClick={() => navigate("/upload")}
                      className="inline-block bg-blue-600 text-white px-6 py-2 rounded-lg hover:bg-blue-700 transition font-medium"
                    >
                      Upload & Analyze
                    </button>
                  </div>
                </div>
              )}

              {!isLoading && !error && sessions.length > 0 && filteredSessions.length === 0 && (
                <div className="flex flex-col items-center justify-center py-16 px-6">
                  <p className="text-slate-600 text-lg">No sessions match your search</p>
                </div>
              )}

              {!isLoading && !error && filteredSessions.length > 0 && (
                <div className="overflow-x-auto">
                  <table className="w-full">
                    <thead>
                      <tr className="border-b border-slate-200 bg-slate-50">
                        <th className="px-6 py-3 text-left text-xs font-semibold text-slate-700 uppercase">
                          Project
                        </th>
                        <th className="px-6 py-3 text-left text-xs font-semibold text-slate-700 uppercase">
                          Type
                        </th>
                        <th className="px-6 py-3 text-left text-xs font-semibold text-slate-700 uppercase">
                          Priority
                        </th>
                        <th className="px-6 py-3 text-left text-xs font-semibold text-slate-700 uppercase">
                          Status
                        </th>
                        <th className="px-6 py-3 text-left text-xs font-semibold text-slate-700 uppercase">
                          File
                        </th>
                        <th className="px-6 py-3 text-left text-xs font-semibold text-slate-700 uppercase">
                          Date
                        </th>
                        <th className="px-6 py-3 text-left text-xs font-semibold text-slate-700 uppercase">
                          Action
                        </th>
                      </tr>
                    </thead>
                    <tbody>
                      {filteredSessions.map((session) => (
                        <tr
                          key={session.id}
                          onClick={() => handleSessionClick(session.id)}
                          className="border-b border-slate-200 hover:bg-slate-50 cursor-pointer transition"
                        >
                          <td className="px-6 py-4">
                            <p className="font-medium text-slate-900">
                              {session.project_name}
                            </p>
                          </td>
                          <td className="px-6 py-4">
                            <p className="text-slate-600 text-sm">
                              {session.analysis_type}
                            </p>
                          </td>
                          <td className="px-6 py-4">
                            <p className={`text-sm font-semibold ${getPriorityColor(session.priority)}`}>
                              {session.priority.charAt(0).toUpperCase() +
                                session.priority.slice(1)}
                            </p>
                          </td>
                          <td className="px-6 py-4">
                            <span
                              className={`px-3 py-1 rounded-full text-xs font-semibold ${getStatusColor(
                                session.status
                              )}`}
                            >
                              {session.status.charAt(0).toUpperCase() +
                                session.status.slice(1)}
                            </span>
                          </td>
                          <td className="px-6 py-4">
                            <p className="text-slate-600 text-sm">
                              {session.uploaded_file_name || "—"}
                            </p>
                          </td>
                          <td className="px-6 py-4">
                            <p className="text-slate-600 text-sm">
                              {formatDate(session.created_at)}
                            </p>
                          </td>
                          <td className="px-6 py-4">
                            <button
                              onClick={(e) => handleDeleteSession(e, session.id)}
                              className="text-red-600 hover:text-red-800 transition"
                              title="Delete session"
                            >
                              <Trash2 size={18} />
                            </button>
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              )}
            </div>
          </div>
        </main>
      </div>
    </div>
  );
}
