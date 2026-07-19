import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Menu, X } from 'lucide-react';

export default function Navbar() {
  const [isOpen, setIsOpen] = useState(false);
  const navigate = useNavigate();

  const handleLoginClick = () => {
    navigate('/login');
    setIsOpen(false);
  };

  return (
    <nav className="sticky top-0 z-50 bg-white shadow-md">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          {/* Logo */}
          <div className="flex-shrink-0 font-bold text-2xl text-slate-900">
            InsightForge AI
          </div>

          {/* Desktop Menu */}
          <div className="hidden md:flex items-center space-x-8">
            <a href="#home" className="text-slate-700 hover:text-slate-900 transition">
              Home
            </a>
            <a href="#features" className="text-slate-700 hover:text-slate-900 transition">
              Features
            </a>
            <a href="#about" className="text-slate-700 hover:text-slate-900 transition">
              About
            </a>
            <button
              onClick={handleLoginClick}
              className="bg-slate-900 text-white px-6 py-2 rounded-lg hover:bg-slate-800 transition"
            >
              Login
            </button>
          </div>

          {/* Mobile Menu Button */}
          <div className="md:hidden">
            <button
              onClick={() => setIsOpen(!isOpen)}
              className="text-slate-900 hover:text-slate-700 transition"
            >
              {isOpen ? <X size={24} /> : <Menu size={24} />}
            </button>
          </div>
        </div>

        {/* Mobile Menu */}
        {isOpen && (
          <div className="md:hidden pb-4 border-t">
            <a href="#home" className="block py-2 text-slate-700 hover:text-slate-900">
              Home
            </a>
            <a href="#features" className="block py-2 text-slate-700 hover:text-slate-900">
              Features
            </a>
            <a href="#about" className="block py-2 text-slate-700 hover:text-slate-900">
              About
            </a>
            <button
              onClick={handleLoginClick}
              className="w-full mt-2 bg-slate-900 text-white px-6 py-2 rounded-lg hover:bg-slate-800 transition"
            >
              Login
            </button>
          </div>
        )}
      </div>
    </nav>
  );
}