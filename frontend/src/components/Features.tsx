import {
  Zap,
  AlertCircle,
  Users,
  Lightbulb,
  MessageSquare,
  FileText,
} from 'lucide-react';

const features = [
  {
    icon: Zap,
    title: 'AI Theme Detection',
    description: 'Automatically identify recurring themes and patterns in customer feedback.',
  },
  {
    icon: AlertCircle,
    title: 'Pain Point Analysis',
    description: 'Discover and prioritize the most critical issues affecting your users.',
  },
  {
    icon: Users,
    title: 'Persona Discovery',
    description: 'Uncover distinct user personas based on feedback patterns and behaviors.',
  },
  {
    icon: Lightbulb,
    title: 'Feature Request Mining',
    description: 'Extract and categorize feature requests from unstructured feedback.',
  },
  {
    icon: MessageSquare,
    title: 'AI Chat Assistant',
    description: 'Ask questions about your feedback data with our intelligent chat interface.',
  },
  {
    icon: FileText,
    title: 'PDF Insight Reports',
    description: 'Generate comprehensive reports with visualizations and actionable insights.',
  },
];

export default function Features() {
  return (
    <section id="features" className="py-20 px-4 sm:px-6 lg:px-8 bg-white">
      <div className="max-w-7xl mx-auto">
        <h2 className="text-4xl font-bold text-center text-slate-900 mb-16">
          Powerful Features
        </h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {features.map((feature, index) => {
            const Icon = feature.icon;
            return (
              <div
                key={index}
                className="p-8 rounded-lg border border-slate-200 hover:border-slate-400 hover:shadow-lg transition"
              >
                <Icon className="w-12 h-12 text-slate-900 mb-4" />
                <h3 className="text-xl font-semibold text-slate-900 mb-3">
                  {feature.title}
                </h3>
                <p className="text-slate-600">
                  {feature.description}
                </p>
              </div>
            );
          })}
        </div>
      </div>
    </section>
  );
}
