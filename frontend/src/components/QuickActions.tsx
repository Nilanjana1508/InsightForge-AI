import { useNavigate } from 'react-router-dom';
import { Plus, BarChart3, FileText, Share2 } from 'lucide-react';

export default function QuickActions() {
  const navigate = useNavigate();

  const actions = [
    {
      icon: Plus,
      label: 'New Analysis',
      description: 'Upload and analyze a new document',
      action: () => navigate('/upload'),
      color: 'bg-blue-100 text-blue-600 hover:bg-blue-200',
    },
    {
      icon: BarChart3,
      label: 'View Insights',
      description: 'Review AI-generated insights',
      action: () => navigate('/dashboard'),
      color: 'bg-purple-100 text-purple-600 hover:bg-purple-200',
    },
    {
      icon: FileText,
      label: 'Generate Report',
      description: 'Create professional reports',
      action: () => navigate('/dashboard'),
      color: 'bg-green-100 text-green-600 hover:bg-green-200',
    },
    {
      icon: Share2,
      label: 'Export Data',
      description: 'Download analysis results',
      action: () => navigate('/dashboard'),
      color: 'bg-orange-100 text-orange-600 hover:bg-orange-200',
    },
  ];

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
      {actions.map((item, index) => {
        const Icon = item.icon;
        return (
          <button
            key={index}
            onClick={item.action}
            className={`p-6 rounded-lg border border-slate-200 text-left transition ${item.color}`}
          >
            <div className="flex items-start gap-3">
              <Icon size={24} className="flex-shrink-0 mt-1" />
              <div>
                <h3 className="font-semibold text-sm mb-1">{item.label}</h3>
                <p className="text-xs opacity-75">{item.description}</p>
              </div>
            </div>
          </button>
        );
      })}
    </div>
  );
}
