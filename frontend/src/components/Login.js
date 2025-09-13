import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import { Eye, EyeOff, LogIn } from 'lucide-react';

const Login = () => {
  const [formData, setFormData] = useState({
    username: '',
    password: '',
  });
  const [showPassword, setShowPassword] = useState(false);
  const [loading, setLoading] = useState(false);
  const [errors, setErrors] = useState({});

  const { login } = useAuth();
  const navigate = useNavigate();

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
    // Clear error when user starts typing
    if (errors[name]) {
      setErrors(prev => ({
        ...prev,
        [name]: ''
      }));
    }
  };

  const validateForm = () => {
    const newErrors = {};
    
    if (!formData.username.trim()) {
      newErrors.username = 'Username or email is required';
    }
    
    if (!formData.password) {
      newErrors.password = 'Password is required';
    }
    
    setErrors(newErrors);
    return Object.keys(newErrors).length === 0;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!validateForm()) {
      return;
    }

    setLoading(true);
    const result = await login(formData.username, formData.password);
    setLoading(false);

    if (result.success) {
      navigate('/dashboard');
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center py-12 px-4 sm:px-6 lg:px-8 relative">
      <div className="max-w-md w-full space-y-8 animate-fadeInUp">
        <div className="text-center">
          <div className="mx-auto h-20 w-20 flex items-center justify-center rounded-full bg-gradient-to-r from-cyan-400 to-blue-500 shadow-glow neon-pulse">
            <LogIn className="h-10 w-10 text-white" />
          </div>
          <h2 className="mt-8 text-center text-5xl font-black text-gradient">
            WELCOME BACK
          </h2>
          <p className="mt-4 text-center text-xl text-gray-300 font-medium">
            Access your algorithmic trading empire
          </p>
          <p className="mt-6 text-center text-sm text-gray-400">
            New to AlgoPlayground?{' '}
            <Link
              to="/register"
              className="font-bold text-cyan-400 hover:text-green-400 transition-all duration-300 hover:neon-glow"
            >
              Create your account →
            </Link>
          </p>
        </div>
        
        <div className="card glass-effect gradient-border">
          <form className="space-y-8" onSubmit={handleSubmit}>
            <div className="space-y-6">
              <div>
                <label htmlFor="username" className="form-label">
                  Username or Email
                </label>
                <input
                  id="username"
                  name="username"
                  type="text"
                  autoComplete="username"
                  required
                  className={`form-input focus-ring ${errors.username ? 'border-red-500 shadow-glow-red' : ''}`}
                  placeholder="Enter your username or email"
                  value={formData.username}
                  onChange={handleChange}
                />
                {errors.username && (
                  <p className="form-error">{errors.username}</p>
                )}
              </div>
              
              <div>
                <label htmlFor="password" className="form-label">
                  Password
                </label>
                <div className="relative">
                  <input
                    id="password"
                    name="password"
                    type={showPassword ? 'text' : 'password'}
                    autoComplete="current-password"
                    required
                    className={`form-input pr-14 focus-ring ${errors.password ? 'border-red-500 shadow-glow-red' : ''}`}
                    placeholder="Enter your password"
                    value={formData.password}
                    onChange={handleChange}
                  />
                  <button
                    type="button"
                    className="absolute inset-y-0 right-0 pr-4 flex items-center hover:text-cyan-400 transition-all duration-300"
                    onClick={() => setShowPassword(!showPassword)}
                  >
                    {showPassword ? (
                      <EyeOff className="h-6 w-6 text-gray-400 hover:text-cyan-400" />
                    ) : (
                      <Eye className="h-6 w-6 text-gray-400 hover:text-cyan-400" />
                    )}
                  </button>
                </div>
                {errors.password && (
                  <p className="form-error">{errors.password}</p>
                )}
              </div>
            </div>

            <div className="pt-4">
              <button
                type="submit"
                disabled={loading}
                className="btn btn-primary w-full flex justify-center hover-lift btn-glow"
              >
                {loading ? (
                  <div className="loading-spinner w-6 h-6"></div>
                ) : (
                  <>
                    <LogIn className="h-6 w-6" />
                    ACCESS TRADING DASHBOARD
                  </>
                )}
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
};

export default Login;
