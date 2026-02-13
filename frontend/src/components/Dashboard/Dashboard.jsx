import React from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';

const Dashboard = () => {
  const { user } = useAuth();

  return (
    <div className="animate-fade-in">
      <header style={{ marginBottom: '3rem', textAlign: 'center' }}>
        <h1 style={{ marginBottom: '0.5rem' }}>Welcome Back, {user?.username}</h1>
        <p style={{ maxWidth: '600px', margin: '0 auto' }}>Manage your trading tasks and monitor your performance from your personal command center.</p>
      </header>

      <div className="grid-cols-1 md:grid-cols-2" style={{ gap: '2rem', marginBottom: '3rem' }}>
        {/* Quick Actions */}
        <Link to="/tasks" className="glass-panel card flex-between" style={{ textDecoration: 'none' }}>
          <div>
            <h3 style={{ marginBottom: '0.5rem', color: 'var(--color-primary)' }}>View All Tasks</h3>
            <p style={{ marginBottom: '0', fontSize: '0.875rem' }}>Access and manage your current list of tasks and trading activities.</p>
          </div>
          <div style={{ background: 'rgba(255, 255, 255, 0.1)', padding: '1rem', borderRadius: '50%', color: 'white' }}>
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <path d="M4 6h16M4 12h16M4 18h16"></path>
            </svg>
          </div>
        </Link>

        <Link to="/tasks/create" className="glass-panel card flex-between" style={{ textDecoration: 'none' }}>
          <div>
            <h3 style={{ marginBottom: '0.5rem', color: 'var(--color-secondary)' }}>Create New Task</h3>
            <p style={{ marginBottom: '0', fontSize: '0.875rem' }}>Start a new trading task or add a new entry to your workflow.</p>
          </div>
          <div style={{ background: 'rgba(255, 255, 255, 0.1)', padding: '1rem', borderRadius: '50%', color: 'white' }}>
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
              <line x1="12" y1="5" x2="12" y2="19"></line>
              <line x1="5" y1="12" x2="19" y2="12"></line>
            </svg>
          </div>
        </Link>
      </div>

      {/* User Profile Stats - Placeholder for future data */}
      <div className="glass-panel card" style={{ maxWidth: '800px', margin: '0 auto' }}>
        <h3 style={{ borderBottom: '1px solid var(--color-border)', paddingBottom: '1rem', marginBottom: '1.5rem' }}>Profile Information</h3>
        <div className="grid-cols-1 md:grid-cols-3" style={{ gap: '2rem' }}>
          <div>
            <label style={{ fontSize: '0.75rem', textTransform: 'uppercase', letterSpacing: '0.05em', color: 'var(--color-text-muted)', display: 'block', marginBottom: '0.25rem' }}>Username</label>
            <div style={{ fontSize: '1.125rem', fontWeight: '500' }}>{user?.username}</div>
          </div>
          <div>
            <label style={{ fontSize: '0.75rem', textTransform: 'uppercase', letterSpacing: '0.05em', color: 'var(--color-text-muted)', display: 'block', marginBottom: '0.25rem' }}>Email Account</label>
            <div style={{ fontSize: '1.125rem', fontWeight: '500' }}>{user?.email}</div>
          </div>
          <div>
            <label style={{ fontSize: '0.75rem', textTransform: 'uppercase', letterSpacing: '0.05em', color: 'var(--color-text-muted)', display: 'block', marginBottom: '0.25rem' }}>Account Role</label>
            <div style={{ display: 'inline-block', padding: '0.25rem 0.75rem', background: 'rgba(255, 255, 255, 0.1)', color: 'white', border: '1px solid rgba(255, 255, 255, 0.2)', borderRadius: '9999px', fontSize: '0.75rem', fontWeight: '600', textTransform: 'uppercase' }}>
              {user?.role || 'User'}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;