import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { ArrowLeft, Mail, Calendar, Lock } from 'lucide-react';
import { changePassword as changePasswordAPI } from '@/services/api';
import DashboardSidebar from '@/components/DashboardSidebar';

interface UserProfile {
  username: string;
  email: string;
  createdAt: string;
}

export default function Profile() {
  const navigate = useNavigate();
  const userEmail = localStorage.getItem('userEmail') || 'user@example.com';
  const userId = parseInt(localStorage.getItem('userId') || '0', 10);
  const username = userEmail.split('@')[0].charAt(0).toUpperCase() + userEmail.split('@')[0].slice(1);

  const [profile] = useState<UserProfile>({
    username: username,
    email: userEmail,
    createdAt: new Date().toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'long',
      day: 'numeric'
    })
  });

  const [showPasswordChange, setShowPasswordChange] = useState(false);
  const [passwordForm, setPasswordForm] = useState({
    currentPassword: '',
    newPassword: '',
    confirmPassword: ''
  });
  const [passwordError, setPasswordError] = useState('');
  const [passwordLoading, setPasswordLoading] = useState(false);

  const handlePasswordChange = async () => {
    setPasswordError('');

    if (!passwordForm.currentPassword) {
      setPasswordError('Please enter your current password');
      return;
    }

    if (!passwordForm.newPassword) {
      setPasswordError('Please enter a new password');
      return;
    }

    if (passwordForm.newPassword.length < 8) {
      setPasswordError('Password must be at least 8 characters long');
      return;
    }

    if (!/[A-Z]/.test(passwordForm.newPassword)) {
      setPasswordError('Password must contain at least one uppercase letter');
      return;
    }

    if (!/[a-z]/.test(passwordForm.newPassword)) {
      setPasswordError('Password must contain at least one lowercase letter');
      return;
    }

    if (!/[0-9]/.test(passwordForm.newPassword)) {
      setPasswordError('Password must contain at least one number');
      return;
    }

    if (!/[!@#$%^&*()_+\-=\[\]{};':"\\|,.<>\/?]/.test(passwordForm.newPassword)) {
      setPasswordError('Password must contain at least one special character (!@#$%^&* etc.)');
      return;
    }

    if (passwordForm.newPassword !== passwordForm.confirmPassword) {
      setPasswordError('New passwords do not match');
      return;
    }

    setPasswordLoading(true);
    try {
      const result = await changePasswordAPI(
        passwordForm.currentPassword,
        passwordForm.newPassword,
        userId
      );
      if (result.success) {
        alert('Password changed successfully');
        setPasswordForm({
          currentPassword: '',
          newPassword: '',
          confirmPassword: ''
        });
        setShowPasswordChange(false);
      }
    } catch (err) {
      setPasswordError(err instanceof Error ? err.message : 'Failed to change password');
    } finally {
      setPasswordLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-slate-50">
      {/* Sidebar */}
      <DashboardSidebar />

      {/* Main Content */}
      <div className="md:ml-64 flex flex-col min-h-screen">
        {/* Header */}
        <div className="bg-white border-b border-slate-200 shadow-sm">
          <div className="flex items-center gap-4 px-6 py-4">
            <button
              onClick={() => navigate(-1)}
              className="text-slate-600 hover:text-slate-900 transition"
              title="Go back"
            >
              <ArrowLeft size={24} />
            </button>
            <h1 className="text-3xl font-bold text-slate-900">Profile</h1>
          </div>
        </div>

        {/* Content */}
        <main className="flex-1 overflow-auto">
          <div className="max-w-2xl mx-auto px-6 py-8">
            {/* Profile Card */}
            <div className="bg-white rounded-lg shadow-sm border border-slate-200 p-8 space-y-6">
              {/* User Avatar */}
              <div className="flex justify-center mb-6">
                <div className="w-20 h-20 bg-slate-300 rounded-full flex items-center justify-center">
                  <span className="text-3xl font-bold text-slate-600">
                    {profile.username.charAt(0).toUpperCase()}
                  </span>
                </div>
              </div>

              {/* Profile Information */}
              <div className="space-y-4">
                <h2 className="text-2xl font-bold text-slate-900 text-center mb-6">
                  {profile.username}
                </h2>

                {/* Email */}
                <div className="flex items-center gap-3 p-4 bg-slate-50 rounded-lg">
                  <Mail size={20} className="text-slate-600" />
                  <div>
                    <p className="text-sm text-slate-600">Email</p>
                    <p className="text-slate-900 font-medium">{profile.email}</p>
                  </div>
                </div>

                {/* Member Since */}
                <div className="flex items-center gap-3 p-4 bg-slate-50 rounded-lg">
                  <Calendar size={20} className="text-slate-600" />
                  <div>
                    <p className="text-sm text-slate-600">Member Since</p>
                    <p className="text-slate-900 font-medium">{profile.createdAt}</p>
                  </div>
                </div>
              </div>

              {/* Divider */}
              <div className="border-t border-slate-200"></div>

              {/* Password Change Section */}
              <div className="space-y-4">
                <button
                  onClick={() => setShowPasswordChange(!showPasswordChange)}
                  className="flex items-center gap-3 p-4 bg-slate-50 rounded-lg hover:bg-slate-100 transition w-full text-left"
                >
                  <Lock size={20} className="text-slate-600" />
                  <div>
                    <p className="text-slate-900 font-medium">Change Password</p>
                  </div>
                </button>

                {/* Password Change Form */}
                {showPasswordChange && (
                  <div className="p-4 bg-blue-50 rounded-lg border border-blue-200 space-y-3">
                    {passwordError && (
                      <div className="p-3 bg-red-50 border border-red-200 text-red-700 rounded-lg text-sm">
                        {passwordError}
                      </div>
                    )}
                    <input
                      type="password"
                      placeholder="Current Password"
                      value={passwordForm.currentPassword}
                      onChange={(e) => setPasswordForm({...passwordForm, currentPassword: e.target.value})}
                      className="w-full px-3 py-2 border border-slate-300 rounded-lg focus:outline-none focus:border-blue-500"
                    />
                    <input
                      type="password"
                      placeholder="New Password"
                      value={passwordForm.newPassword}
                      onChange={(e) => setPasswordForm({...passwordForm, newPassword: e.target.value})}
                      className="w-full px-3 py-2 border border-slate-300 rounded-lg focus:outline-none focus:border-blue-500"
                    />
                    <input
                      type="password"
                      placeholder="Confirm New Password"
                      value={passwordForm.confirmPassword}
                      onChange={(e) => setPasswordForm({...passwordForm, confirmPassword: e.target.value})}
                      className="w-full px-3 py-2 border border-slate-300 rounded-lg focus:outline-none focus:border-blue-500"
                    />
                    <div className="flex gap-3">
                      <button
                        onClick={handlePasswordChange}
                        disabled={passwordLoading}
                        className="flex-1 bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 transition font-medium disabled:opacity-50 disabled:cursor-not-allowed"
                      >
                        {passwordLoading ? 'Updating...' : 'Update Password'}
                      </button>
                      <button
                        onClick={() => setShowPasswordChange(false)}
                        className="flex-1 bg-slate-300 text-slate-700 px-4 py-2 rounded-lg hover:bg-slate-400 transition font-medium"
                      >
                        Cancel
                      </button>
                    </div>
                  </div>
                )}
              </div>

              {/* Back Button */}
              <div className="flex gap-3 pt-6">
                <button
                  onClick={() => navigate('/dashboard')}
                  className="flex-1 bg-slate-600 text-white px-4 py-2 rounded-lg hover:bg-slate-700 transition font-medium"
                >
                  Back to Dashboard
                </button>
              </div>
            </div>
          </div>
        </main>
      </div>
    </div>
  );
}
