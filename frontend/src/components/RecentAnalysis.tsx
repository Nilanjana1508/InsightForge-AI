import { useNavigate } from 'react-router-dom';

export default function RecentAnalysis() {
  const navigate = useNavigate();

  const recentSessions = [
    {
      id: 1,
      project: 'Q3 Customer Feedback',
      type: 'Sentiment Analysis',
      date: '2024-01-15',
      status: 'completed',
    },
    {
      id: 2,
      project: 'Product Feature Requests',
      type: 'Theme Extraction',
      date: '2024-01-14',
      status: 'completed',
    },
    {
      id: 3,
      project: 'Support Tickets Analysis',
      type: 'Summary',
      date: '2024-01-13',
      status: 'analyzing',
    },
  ];

  const getStatusBadge = (status: string) => {
    switch (status) {
      case 'completed':
        return 'bg-green-100 text-green-800';
      case 'analyzing':
        return 'bg-blue-100 text-blue-800';
      case 'failed':
        return 'bg-red-100 text-red-800';
      default:
        return 'bg-gray-100 text-gray-800';
    }
  };

  return (
    <div className="bg-white rounded-lg shadow-sm border border-slate-200 overflow-hidden">
      <div className="px-6 py-4 border-b border-slate-200">
        <h2 className="text-lg font-bold text-slate-900">Recent Sessions</h2>
      </div>
      <div className="divide-y divide-slate-200">
        {recentSessions.map((session) => (
          <div
            key={session.id}
            onClick={() => navigate(`/session/${session.id}`)}
            className="px-6 py-4 hover:bg-slate-50 cursor-pointer transition"
          >
            <div className="flex items-center justify-between">
              <div>
                <h3 className="font-semibold text-slate-900">{session.project}</h3>
                <p className="text-sm text-slate-600">{session.type}</p>
              </div>
              <div className="text-right">
                <span
                  className={`inline-block px-3 py-1 rounded-full text-xs font-semibold ${getStatusBadge(
                    session.status
                  )}`}
                >
                  {session.status.charAt(0).toUpperCase() + session.status.slice(1)}
                </span>
                <p className="text-xs text-slate-500 mt-2">{session.date}</p>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
