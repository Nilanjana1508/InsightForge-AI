import { useNavigate } from 'react-router-dom';

export default function Hero() {
  const navigate = useNavigate();

  const handleGetStarted = () => {
    navigate('/upload');
  };

  return (
    <section id="home" className="bg-gradient-to-br from-slate-50 to-slate-100 py-20 px-4 sm:px-6 lg:px-8">
      <div className="max-w-4xl mx-auto text-center">
        <h1 className="text-5xl sm:text-6xl font-bold text-slate-900 mb-6">
          InsightForge AI
        </h1>
        <p className="text-xl sm:text-2xl text-slate-600 mb-8">
          Transform Customer Feedback into Product Decisions.
        </p>
        <p className="text-lg text-slate-600 mb-12 max-w-2xl mx-auto">
          Leverage AI-powered analysis to extract actionable insights from customer feedback. Understand themes, pain points, and feature requests in seconds.
        </p>
        <div className="flex flex-col sm:flex-row gap-4 justify-center">
          <button
            onClick={handleGetStarted}
            className="bg-slate-900 text-white px-8 py-3 rounded-lg font-semibold hover:bg-slate-800 transition"
          >
            Get Started
          </button>
          <button className="border-2 border-slate-900 text-slate-900 px-8 py-3 rounded-lg font-semibold hover:bg-slate-50 transition">
            Watch Demo
          </button>
        </div>
      </div>
    </section>
  );
}