import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Menu, X, LogOut, Settings } from 'lucide-react';

export default function DashboardSidebar() {
  const [isOpen, setIsOpen] = useState(false);
  const navigate = useNavigate();

  const handleNavigation = (path: string) => {
    navigate(path);
    setIsOpen(false);
  };

  return (
    <>
      {/* Mobile Menu Button */}
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="fixed top-4 left-4 z-40 md:hidden text-slate-900"
      >
        {isOpen ? <X size={24} /> : <Menu size={24} />}
      </button>

      {/* Sidebar */}
      <div
        className={`fixed left-0 top-0 h-screen w-64 bg-slate-900 text-white shadow-lg transition-transform duration-300 z-30 ${
          isOpen ? 'translate-x-0' : '-translate-x-full'
        } md:translate-x-0`}
      >
        <div className="p-6 h-full flex flex-col">
          {/* Logo */}
          <h1 className="text-2xl font-bold mb-8">InsightForge AI</h1>

          {/* Navigation */}
          <nav className="space-y-4 flex-1">
            <button
              onClick={() => handleNavigation('/dashboard')}
              className="w-full text-left block px-4 py-2 rounded-lg bg-slate-800 hover:bg-slate-700 transition"
            >
              Dashboard
            </button>
            <button
              onClick={() => handleNavigation('/upload')}
              className="w-full text-left block px-4 py-2 rounded-lg hover:bg-slate-800 transition"
            >
              New Analysis
            </button>
          </nav>


          {/* Logout */}
          <button
            onClick={() => handleNavigation('/')}
            className="w-full flex items-center justify-center px-4 py-2 rounded-lg bg-red-600 hover:bg-red-700 transition"
          >
            <LogOut size={16} className="mr-2" />
            Logout
          </button>
        </div>
      </div>

      {/* Overlay for mobile */}
      {isOpen && (
        <div
          className="fixed inset-0 bg-black/50 z-20 md:hidden"
          onClick={() => setIsOpen(false)}
        />
      )}
    </>
  );
}