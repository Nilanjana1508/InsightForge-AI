export default function Footer() {
  return (
    <footer className="bg-slate-950 text-slate-300 py-12 px-4 sm:px-6 lg:px-8">
      <div className="max-w-7xl mx-auto">
        <div className="flex flex-col sm:flex-row justify-between items-center">
          <div className="text-xl font-bold text-white mb-4 sm:mb-0">
            InsightForge AI
          </div>
          <div className="text-center sm:text-right">
            <p>Built for Product Teams</p>
          </div>
        </div>
        <div className="border-t border-slate-800 mt-8 pt-8 text-center text-sm text-slate-400">
          <p>&copy; 2024 InsightForge AI. All rights reserved.</p>
        </div>
      </div>
    </footer>
  );
}
