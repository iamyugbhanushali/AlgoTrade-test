import React, { useState } from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import { 
  Menu, 
  X, 
  BarChart3, 
  Target, 
  Settings, 
  LogOut, 
  User,
  TrendingUp
} from 'lucide-react';

const Navbar = () => {
  const [isOpen, setIsOpen] = useState(false);
  const { user, logout } = useAuth();
  const location = useLocation();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/login');
  };

  const navigation = [
    { name: 'Dashboard', href: '/dashboard', icon: BarChart3 },
    { name: 'Strategies', href: '/strategies', icon: Target },
    { name: 'Backtest', href: '/backtest', icon: TrendingUp },
    { name: 'Profile', href: '/profile', icon: User },
  ];

  const isActive = (path) => location.pathname === path;

  return (
    <nav className="glass-effect shadow-soft border-b border-cyan-400/20 sticky top-0 z-50 backdrop-blur-xl">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between h-20">
          <div className="flex items-center">
            <Link to="/dashboard" className="flex items-center hover:scale-110 transition-all duration-300 group">
              <div className="flex-shrink-0 flex items-center">
                <div className="h-12 w-12 rounded-full bg-gradient-to-r from-cyan-400 to-blue-500 flex items-center justify-center shadow-glow neon-pulse group-hover:shadow-glow-green transition-all duration-300">
                  <TrendingUp className="h-7 w-7 text-white" />
                </div>
                <span className="ml-4 text-3xl font-black text-gradient tracking-tight">
                  ALGOPLAYGROUND
                </span>
              </div>
            </Link>
          </div>

          {/* Desktop Navigation */}
          <div className="hidden md:flex items-center space-x-3">
            {navigation.map((item) => {
              const Icon = item.icon;
              return (
                <Link
                  key={item.name}
                  to={item.href}
                  className={`flex items-center px-6 py-3 rounded-2xl text-sm font-bold transition-all duration-300 hover-lift uppercase tracking-wide ${
                    isActive(item.href)
                      ? 'text-white bg-gradient-to-r from-cyan-400 to-blue-500 shadow-glow neon-pulse'
                      : 'text-gray-300 hover:text-cyan-400 hover:bg-cyan-400/10 backdrop-blur-sm border border-transparent hover:border-cyan-400/30'
                  }`}
                >
                  <Icon className="h-5 w-5 mr-3" />
                  {item.name}
                </Link>
              );
            })}
          </div>

          {/* User Menu */}
          <div className="hidden md:flex items-center space-x-4">
            <div className="flex items-center space-x-4 px-6 py-3 rounded-2xl bg-gradient-to-r from-cyan-400/10 to-blue-500/10 backdrop-blur-sm border border-cyan-400/20">
              <div className="h-10 w-10 rounded-full bg-gradient-to-r from-green-400 to-cyan-500 flex items-center justify-center shadow-glow-green">
                <User className="h-5 w-5 text-white" />
              </div>
              <span className="text-sm font-bold text-gray-200 uppercase tracking-wide">
                {user?.display_name || user?.username || 'Trader'}
              </span>
            </div>
            <button
              onClick={handleLogout}
              className="flex items-center px-6 py-3 rounded-2xl text-sm font-bold text-gray-300 hover:text-white hover:bg-gradient-to-r hover:from-red-500 hover:to-pink-500 transition-all duration-300 hover-lift uppercase tracking-wide border border-transparent hover:border-red-500/30"
            >
              <LogOut className="h-5 w-5 mr-3" />
              Logout
            </button>
          </div>

          {/* Mobile menu button */}
          <div className="md:hidden flex items-center">
            <button
              onClick={() => setIsOpen(!isOpen)}
              className="inline-flex items-center justify-center p-3 rounded-xl text-gray-700 hover:text-blue-600 hover:bg-white/20 backdrop-blur-sm transition-all duration-300"
            >
              {isOpen ? (
                <X className="h-6 w-6" />
              ) : (
                <Menu className="h-6 w-6" />
              )}
            </button>
          </div>
        </div>
      </div>

      {/* Mobile Navigation */}
      {isOpen && (
        <div className="md:hidden animate-fadeIn">
          <div className="px-4 pt-4 pb-6 space-y-2 bg-white/95 backdrop-blur-lg border-t border-white/20">
            {navigation.map((item) => {
              const Icon = item.icon;
              return (
                <Link
                  key={item.name}
                  to={item.href}
                  className={`flex items-center px-4 py-3 rounded-xl text-base font-medium transition-all duration-300 hover-lift ${
                    isActive(item.href)
                      ? 'text-white bg-gradient-to-r from-blue-500 to-purple-600 shadow-glow'
                      : 'text-gray-700 hover:text-blue-600 hover:bg-white/20'
                  }`}
                  onClick={() => setIsOpen(false)}
                >
                  <Icon className="h-5 w-5 mr-3" />
                  {item.name}
                </Link>
              );
            })}
            <div className="border-t border-gray-200 pt-4 mt-4">
              <div className="flex items-center px-4 py-3 rounded-xl bg-white/10 backdrop-blur-sm mb-2">
                <div className="h-8 w-8 rounded-full bg-gradient-to-r from-green-400 to-blue-500 flex items-center justify-center mr-3">
                  <User className="h-4 w-4 text-white" />
                </div>
                <span className="text-base font-medium text-gray-700">
                  {user?.display_name || user?.username || 'User'}
                </span>
              </div>
              <button
                onClick={() => {
                  handleLogout();
                  setIsOpen(false);
                }}
                className="flex items-center w-full px-4 py-3 rounded-xl text-base font-medium text-gray-700 hover:text-white hover:bg-gradient-to-r hover:from-red-500 hover:to-pink-500 transition-all duration-300 hover-lift"
              >
                <LogOut className="h-5 w-5 mr-3" />
                Logout
              </button>
            </div>
          </div>
        </div>
      )}
    </nav>
  );
};

export default Navbar;
