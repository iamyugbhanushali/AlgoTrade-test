import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { strategyAPI } from '../services/api';
import { Target, Save, X, ArrowLeft } from 'lucide-react';
import toast from 'react-hot-toast';

const StrategyCreate = () => {
  const [formData, setFormData] = useState({
    name: '',
    description: '',
  });
  const [loading, setLoading] = useState(false);
  const [errors, setErrors] = useState({});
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
    
    if (!formData.name.trim()) {
      newErrors.name = 'Strategy name is required';
    } else if (formData.name.trim().length < 3) {
      newErrors.name = 'Strategy name must be at least 3 characters';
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
    try {
      const newStrategy = await strategyAPI.createStrategy({
        name: formData.name.trim(),
        description: formData.description.trim() || null,
      });
      
      toast.success('Strategy created successfully!');
      navigate(`/strategies/${newStrategy.id}`);
    } catch (error) {
      console.error('Failed to create strategy:', error);
      const message = error.response?.data?.detail || 'Failed to create strategy';
      toast.error(message);
    } finally {
      setLoading(false);
    }
  };

  const handleCancel = () => {
    navigate('/strategies');
  };

  return (
    <div className="p-6">
      {/* Header */}
      <div className="flex items-center justify-between mb-6">
        <div className="flex items-center">
          <button
            onClick={handleCancel}
            className="mr-4 p-2 text-gray-400 hover:text-gray-600 transition-colors"
          >
            <ArrowLeft className="h-5 w-5" />
          </button>
          <div>
            <h1 className="text-3xl font-bold text-gray-900">Create New Strategy</h1>
            <p className="text-gray-600 mt-1">
              Define your algorithmic trading strategy
            </p>
          </div>
        </div>
      </div>

      <div className="max-w-2xl">
        <div className="card">
          <div className="card-header">
            <h3 className="card-title">Strategy Details</h3>
          </div>
          
          <form onSubmit={handleSubmit} className="space-y-6">
            <div>
              <label htmlFor="name" className="form-label">
                Strategy Name *
              </label>
              <input
                type="text"
                id="name"
                name="name"
                className={`form-input ${errors.name ? 'border-red-500' : ''}`}
                value={formData.name}
                onChange={handleChange}
                placeholder="Enter strategy name (e.g., RSI Mean Reversion)"
                disabled={loading}
              />
              {errors.name && (
                <p className="form-error">{errors.name}</p>
              )}
              <p className="text-sm text-gray-500 mt-1">
                Choose a descriptive name for your trading strategy
              </p>
            </div>

            <div>
              <label htmlFor="description" className="form-label">
                Description
              </label>
              <textarea
                id="description"
                name="description"
                rows={4}
                className="form-input"
                value={formData.description}
                onChange={handleChange}
                placeholder="Describe your strategy, trading rules, and objectives..."
                disabled={loading}
              />
              <p className="text-sm text-gray-500 mt-1">
                Optional: Provide details about your strategy's logic and goals
              </p>
            </div>

            {/* Strategy Rules Placeholder */}
            <div className="border-t pt-6">
              <h4 className="text-lg font-semibold text-gray-900 mb-4">
                Strategy Rules
              </h4>
              <div className="bg-gray-50 rounded-lg p-4 text-center">
                <Target className="h-12 w-12 text-gray-400 mx-auto mb-3" />
                <p className="text-gray-600 mb-2">Strategy rules configuration coming soon</p>
                <p className="text-sm text-gray-500">
                  You'll be able to define buy/sell conditions, indicators, and risk parameters
                </p>
              </div>
            </div>

            {/* Action Buttons */}
            <div className="flex space-x-4 pt-6">
              <button
                type="submit"
                disabled={loading}
                className="btn btn-primary flex-1"
              >
                {loading ? (
                  <div className="loading-spinner w-4 h-4"></div>
                ) : (
                  <>
                    <Save className="h-4 w-4 mr-2" />
                    Create Strategy
                  </>
                )}
              </button>
              <button
                type="button"
                onClick={handleCancel}
                disabled={loading}
                className="btn btn-secondary flex-1"
              >
                <X className="h-4 w-4 mr-2" />
                Cancel
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
};

export default StrategyCreate;
