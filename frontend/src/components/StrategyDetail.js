import React, { useState, useEffect } from 'react';
import { useParams, useNavigate, Link } from 'react-router-dom';
import { strategyAPI } from '../services/api';
import { 
  Target, 
  Edit, 
  Trash2, 
  Calendar,
  ArrowLeft,
  BarChart3,
  Save,
  X
} from 'lucide-react';
import toast from 'react-hot-toast';

const StrategyDetail = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const [strategy, setStrategy] = useState(null);
  const [loading, setLoading] = useState(true);
  const [editing, setEditing] = useState(false);
  const [formData, setFormData] = useState({
    name: '',
    description: '',
  });
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    if (id) {
      fetchStrategy();
    }
  }, [id]);

  const fetchStrategy = async () => {
    try {
      const data = await strategyAPI.getStrategy(id);
      setStrategy(data);
      setFormData({
        name: data.name,
        description: data.description || '',
      });
    } catch (error) {
      console.error('Failed to fetch strategy:', error);
      toast.error('Failed to load strategy');
      navigate('/strategies');
    } finally {
      setLoading(false);
    }
  };

  const handleEdit = () => {
    setEditing(true);
  };

  const handleCancel = () => {
    setEditing(false);
    setFormData({
      name: strategy.name,
      description: strategy.description || '',
    });
  };

  const handleSave = async () => {
    if (!formData.name.trim()) {
      toast.error('Strategy name is required');
      return;
    }

    setSaving(true);
    try {
      const updatedStrategy = await strategyAPI.updateStrategy(id, formData);
      setStrategy(updatedStrategy);
      setEditing(false);
      toast.success('Strategy updated successfully');
    } catch (error) {
      console.error('Failed to update strategy:', error);
      toast.error('Failed to update strategy');
    } finally {
      setSaving(false);
    }
  };

  const handleDelete = async () => {
    if (window.confirm('Are you sure you want to delete this strategy?')) {
      try {
        await strategyAPI.deleteStrategy(id);
        toast.success('Strategy deleted successfully');
        navigate('/strategies');
      } catch (error) {
        console.error('Failed to delete strategy:', error);
        toast.error('Failed to delete strategy');
      }
    }
  };

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({
      ...prev,
      [name]: value
    }));
  };

  if (loading) {
    return (
      <div className="p-6">
        <div className="loading-container">
          <div className="loading-spinner"></div>
          <p>Loading strategy...</p>
        </div>
      </div>
    );
  }

  if (!strategy) {
    return (
      <div className="p-6">
        <div className="text-center py-12">
          <Target className="h-16 w-16 text-gray-400 mx-auto mb-4" />
          <h3 className="text-lg font-medium text-gray-900 mb-2">Strategy not found</h3>
          <p className="text-gray-500 mb-6">The strategy you're looking for doesn't exist.</p>
          <Link to="/strategies" className="btn btn-primary">
            <ArrowLeft className="h-4 w-4 mr-2" />
            Back to Strategies
          </Link>
        </div>
      </div>
    );
  }

  return (
    <div className="p-6">
      {/* Header */}
      <div className="flex items-center justify-between mb-6">
        <div className="flex items-center">
          <Link
            to="/strategies"
            className="mr-4 p-2 text-gray-400 hover:text-gray-600 transition-colors"
          >
            <ArrowLeft className="h-5 w-5" />
          </Link>
          <div>
            <h1 className="text-3xl font-bold text-gray-900">
              {editing ? 'Edit Strategy' : strategy.name}
            </h1>
            <p className="text-gray-600 mt-1">
              {editing ? 'Update your strategy details' : 'Strategy details and configuration'}
            </p>
          </div>
        </div>
        
        {!editing && (
          <div className="flex space-x-2">
            <button
              onClick={handleEdit}
              className="btn btn-outline"
            >
              <Edit className="h-4 w-4 mr-2" />
              Edit
            </button>
            <button
              onClick={handleDelete}
              className="btn btn-danger"
            >
              <Trash2 className="h-4 w-4 mr-2" />
              Delete
            </button>
          </div>
        )}
      </div>

      {/* Strategy Details */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2">
          <div className="card">
            <div className="card-header">
              <h3 className="card-title">Strategy Information</h3>
            </div>
            
            {editing ? (
              <div className="space-y-4">
                <div>
                  <label htmlFor="name" className="form-label">
                    Strategy Name
                  </label>
                  <input
                    type="text"
                    id="name"
                    name="name"
                    className="form-input"
                    value={formData.name}
                    onChange={handleChange}
                    placeholder="Enter strategy name"
                  />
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
                    placeholder="Enter strategy description"
                  />
                </div>
                
                <div className="flex space-x-3">
                  <button
                    onClick={handleSave}
                    disabled={saving}
                    className="btn btn-primary"
                  >
                    {saving ? (
                      <div className="loading-spinner w-4 h-4"></div>
                    ) : (
                      <>
                        <Save className="h-4 w-4 mr-2" />
                        Save Changes
                      </>
                    )}
                  </button>
                  <button
                    onClick={handleCancel}
                    className="btn btn-secondary"
                  >
                    <X className="h-4 w-4 mr-2" />
                    Cancel
                  </button>
                </div>
              </div>
            ) : (
              <div className="space-y-4">
                <div>
                  <h4 className="font-semibold text-gray-900 mb-2">Name</h4>
                  <p className="text-gray-700">{strategy.name}</p>
                </div>
                
                <div>
                  <h4 className="font-semibold text-gray-900 mb-2">Description</h4>
                  <p className="text-gray-700">
                    {strategy.description || 'No description provided'}
                  </p>
                </div>
              </div>
            )}
          </div>
        </div>

        <div className="space-y-6">
          {/* Strategy Stats */}
          <div className="card">
            <div className="card-header">
              <h3 className="card-title">Strategy Stats</h3>
            </div>
            <div className="space-y-3">
              <div className="flex justify-between">
                <span className="text-gray-600">Created</span>
                <span className="font-medium">
                  {new Date(strategy.created_at).toLocaleDateString()}
                </span>
              </div>
              <div className="flex justify-between">
                <span className="text-gray-600">Last Updated</span>
                <span className="font-medium">
                  {new Date(strategy.updated_at).toLocaleDateString()}
                </span>
              </div>
              <div className="flex justify-between">
                <span className="text-gray-600">Status</span>
                <span className="px-2 py-1 bg-green-100 text-green-800 text-xs rounded-full">
                  Active
                </span>
              </div>
            </div>
          </div>

          {/* Quick Actions */}
          <div className="card">
            <div className="card-header">
              <h3 className="card-title">Quick Actions</h3>
            </div>
            <div className="space-y-3">
              <Link
                to={`/backtest?strategy=${strategy.id}`}
                className="btn btn-primary w-full"
              >
                <BarChart3 className="h-4 w-4 mr-2" />
                Run Backtest
              </Link>
              <button
                onClick={() => {
                  // Copy strategy ID to clipboard
                  navigator.clipboard.writeText(strategy.id);
                  toast.success('Strategy ID copied to clipboard');
                }}
                className="btn btn-outline w-full"
              >
                Copy Strategy ID
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Backtest Results Placeholder */}
      <div className="mt-6">
        <div className="card">
          <div className="card-header">
            <h3 className="card-title">Backtest Results</h3>
          </div>
          <div className="text-center py-8">
            <BarChart3 className="h-16 w-16 text-gray-400 mx-auto mb-4" />
            <p className="text-gray-500 mb-4">No backtest results available</p>
            <p className="text-sm text-gray-400 mb-4">
              Run a backtest to see performance metrics and charts
            </p>
            <Link
              to={`/backtest?strategy=${strategy.id}`}
              className="btn btn-primary"
            >
              <BarChart3 className="h-4 w-4 mr-2" />
              Run Backtest
            </Link>
          </div>
        </div>
      </div>
    </div>
  );
};

export default StrategyDetail;
