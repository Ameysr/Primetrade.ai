import React from 'react';
import { Link, Outlet, useLocation } from 'react-router-dom';
import { useAuth } from '../../context/AuthContext';

const MainLayout = () => {
    const { user, logout } = useAuth();
    const location = useLocation();

    const handleLogout = () => {
        logout();
    };

    const isActive = (path) => location.pathname === path;

    return (
        <div style={{ minHeight: '100vh', background: 'transparent' }}>
            {/* Navbar */}
            <nav className="navbar">
                <div className="container flex-between">
                    <Link to="/" className="logo">Primetrade.ai</Link>
                    <div className="flex-center" style={{ gap: '2rem' }}>
                        <div className="flex-center" style={{ gap: '1rem' }}>
                            <Link to="/dashboard" className={`nav-link ${isActive('/dashboard') ? 'active' : ''}`}>Dashboard</Link>
                            <Link to="/tasks" className={`nav-link ${isActive('/tasks') ? 'active' : ''}`}>Tasks</Link>
                        </div>

                        <div className="flex-center" style={{ gap: '1rem' }}>
                            <div className="flex-center" style={{ gap: '0.5rem', marginRight: '0.5rem' }}>
                                <div style={{ width: '32px', height: '32px', borderRadius: '50%', background: 'white', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: '14px', fontWeight: 'bold', color: 'black' }}>
                                    {user?.username?.charAt(0).toUpperCase() || 'U'}
                                </div>
                                <span style={{ fontSize: '0.875rem', fontWeight: '500' }}>{user?.username}</span>
                            </div>
                            <button
                                onClick={handleLogout}
                                className="btn btn-secondary"
                                style={{ padding: '0.5rem 1rem', fontSize: '0.75rem' }}
                            >
                                Logout
                            </button>
                        </div>
                    </div>
                </div>
            </nav>

            {/* Main Content */}
            <main className="container animate-fade-in" style={{ padding: '2rem 1rem' }}>
                <Outlet />
            </main>
        </div>
    );
};

export default MainLayout;
