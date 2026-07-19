import { FileText, Upload, BarChart3, Share2 } from 'lucide-react';

const summaryCards = [
  {
    icon: FileText,
    label: 'Analysis Sessions',
    value: '12',
    color: 'bg-blue-100 text-blue-600',
  },
  {
    icon: Upload,
    label: 'Documents Uploaded',
    value: '48',
    color: 'bg-green-100 text-green-600',
  },
  {
    icon: BarChart3,
    label: 'AI Insights Generated',
    value: '156',
    color: 'bg-purple-100 text-purple-600',
  },
  {
    icon: Share2,
    label: 'Reports Exported',
    value: '8',
    color: 'bg-orange-100 text-orange-600',
  },
];

export default function SummaryCards() {
  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
      {summaryCards.map((card, index) => {
        const Icon = card.icon;
        return (
          <div
            key={index}
            className="bg-white rounded-lg shadow-md p-6 border border-slate-200"
          >
            <div className="flex items-center justify-between mb-4">
              <h3 className="text-slate-600 font-medium">{card.label}</h3>
              <div className={`p-3 rounded-lg ${card.color}`}>
                <Icon size={20} />
              </div>
            </div>
            <p className="text-3xl font-bold text-slate-900">{card.value}</p>
          </div>
        );
      })}
    </div>
  );
}
