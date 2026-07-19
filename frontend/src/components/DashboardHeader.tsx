import { useState } from 'react';
import { Search, User } from 'lucide-react';
import { useNavigate } from 'react-router-dom';

interface DashboardHeaderProps {
  onSearch?: (term: string) => void;
}

export default function DashboardHeader({ onSearch }: DashboardHeaderProps) {
  const [searchTerm, setSearchTerm] = useState('');
  const navigate = useNavigate();

  const handleProfileClick = () => {
    navigate('/profile');
  };

  const handleSearch = (e: React.ChangeEvent<HTMLInputElement>) => {
    const term = e.target.value;
    setSearchTerm(term);
    if (onSearch) {
      onSearch(term);
    }
  };

  return (
    <header className="bg-white border-b border-slate-200 shadow-sm">
      <div className="flex items-center justify-between px-6 py-4">
        <h1 className="text-3xl font-bold text-slate-900">Dashboard</h1>

        <div className="flex items-center gap-4">
          {/* Search Bar */}
          <div className="hidden sm:flex items-center bg-slate-100 rounded-lg px-4 py-2">
            <Search size={18} className="text-slate-500" />
            <input
              type="text"
              placeholder="Search sessions..."
              value={searchTerm}
              onChange={handleSearch}
              className="ml-2 bg-transparent outline-none text-slate-700 placeholder-slate-500 w-48"
            />
          </div>

          {/* User Avatar - Clickable */}
          <button
            onClick={handleProfileClick}
            className="w-10 h-10 bg-slate-300 rounded-full flex items-center justify-center hover:bg-slate-400 transition cursor-pointer"
            title="Go to profile"
          >
            <User size={20} className="text-slate-600" />
          </button>
        </div>
      </div>
    </header>
  );
}
