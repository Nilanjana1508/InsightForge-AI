import { Routes, Route } from 'react-router-dom';
import Home from './pages/Home';
import Login from './pages/Login';
import Signup from './pages/Signup';
import Dashboard from './pages/Dashboard';
import Insights from './pages/Insights';
import Chat from './pages/Chat';
import Report from './pages/Report';
import Upload from './pages/Upload';
import Profile from './pages/Profile';

function App() {
  return (
    <Routes>
      <Route path="/" element={<Home />} />
      <Route path="/login" element={<Login />} />
      <Route path="/signup" element={<Signup />} />
      <Route path="/dashboard" element={<Dashboard />} />
      <Route path="/session/:sessionId" element={<Insights />} />
      <Route path="/upload" element={<Upload />} />
      <Route path="/chat/:sessionId" element={<Chat />} />
      <Route path="/report/:sessionId" element={<Report />} />
      <Route path="/profile" element={<Profile />} />
    </Routes>
  );
}

export default App;
