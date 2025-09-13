import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { strategyAPI } from '../services/api';
import { 
  Target, 
  Plus, 
  Edit, 
  Trash2, 
  Calendar,
  MoreVertical,
  Search
} from 'lucide-react';
import toast from 'react-hot-toast';

const StrategyList = () => {
  const [strategies, setStrategies] = useState([]);
  const [loading, setLoading] = useState(true);
  const [searchTerm, setSearchTerm] = useState('');
  const [showDeleteModal, setShowDeleteModal] = useState(false);
  const [strategyToDelete, setStrategyToDelete] = useState(null);

  useEffect(() => {
    fetchStrategies();
  }, []);

  const fetchStrategies = async () => {
    try {
      const data = await strategyAPI.getStrategies();
      setStrategies(data);
    } catch (error) {
      console.error('Failed to fetch strategies:', error);
      toast.error('Failed to load strategies');
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (strategyId) => {
    try {
      await strategyAPI.deleteStrategy(strategyId);
      setStrategies(strategies.filter(s => s.id !== strategyId));
      toast.success('Strategy deleted successfully');
      setShowDeleteModal(false);
      setStrategyToDelete(null);
    } catch (error) {
      console.error('Failed to delete strategy:', error);
      toast.error('Failed to delete strategy');
    }
  };

  const confirmDelete = (strategy) => {
    setStrategyToDelete(strategy);
    setShowDeleteModal(true);
  };

  const filteredStrategies = strategies.filter(strategy =>
    strategy.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
    (strategy.description && strategy.description.toLowerCase().includes(searchTerm.toLowerCase()))
  );

  if (loading) {
    return (
      <div className="p-6">
        <div className="loading-container">
          <div className="loading-spinner"></div>
          <p>Loading strategies...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="p-8 relative">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between mb-12 animate-fadeInUp">
        <div>
          <h1 className="text-6xl font-black text-gradient mb-6 tracking-tight">TRADING STRATEGIES</h1>
          <p className="text-2xl text-gray-300 mb-4 font-medium">
            Manage your algorithmic trading empire
          </p>
          <p className="text-lg text-gray-400">Build, test, and optimize your AI-powered trading algorithms</p>
        </div>
        <Link
          to="/strategies/new"
          className="btn btn-primary mt-6 sm:mt-0 hover-lift btn-glow"
        >
          <Plus className="h-6 w-6 mr-3" />
          CREATE NEW STRATEGY
        </Link>
      </div>

      {/* Search and Filters */}
      <div className="mb-12">
        <div className="relative max-w-lg">
          <Search className="absolute left-5 top-1/2 transform -translate-y-1/2 h-6 w-6 text-cyan-400" />
          <input
            type="text"
            placeholder="Search strategies..."
            className="form-input pl-14 focus-ring w-full text-lg"
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </div>
      </div>

      {/* Strategies Grid */}
      {filteredStrategies.length > 0 ? (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
          {filteredStrategies.map((strategy, index) => (
            <div key={strategy.id} className="card hover-lift animate-fadeInUp" style={{animationDelay: `${index * 0.1}s`}}>
              <div className="flex items-start justify-between mb-8">
                <div className="flex items-center">
                  <div className="p-4 bg-gradient-to-r from-cyan-400 to-blue-500 rounded-2xl mr-6 shadow-glow neon-pulse">
                    <Target className="h-8 w-8 text-white" />
                  </div>
                  <div>
                    <h3 className="font-black text-white text-xl uppercase tracking-wide">{strategy.name}</h3>
                    <p className="text-sm text-gray-400 font-bold uppercase tracking-wide">
                      Created {new Date(strategy.created_at).toLocaleDateString()}
                    </p>
                  </div>
                </div>
                <div className="relative">
                  <button
                    onClick={() => confirmDelete(strategy)}
                    className="p-1 text-gray-400 hover:text-red-600 transition-colors"
                  >
                    <MoreVertical className="h-4 w-4" />
                  </button>
                </div>
              </div>

              <p className="text-gray-600 text-sm mb-4 line-clamp-2">
                {strategy.description || 'No description provided'}
              </p>

              <div className="flex items-center justify-between text-sm text-gray-500 mb-4">
                <div className="flex items-center">
                  <Calendar className="h-4 w-4 mr-1" />
                  Updated {new Date(strategy.updated_at).toLocaleDateString()}
                </div>
              </div>

              <div className="flex space-x-2">
                <Link
                  to={`/strategies/${strategy.id}`}
                  className="btn btn-outline flex-1 text-center"
                >
                  <Edit className="h-4 w-4 mr-1" />
                  View Details
                </Link>
                <Link
                  to={`/backtest?strategy=${strategy.id}`}
                  className="btn btn-primary flex-1 text-center"
                >
                  Backtest
                </Link>
              </div>
            </div>
          ))}
        </div>
      ) : (
        <div className="text-center py-12">
          <Target className="h-16 w-16 text-gray-400 mx-auto mb-4" />
          <h3 className="text-lg font-medium text-gray-900 mb-2">
            {searchTerm ? 'No strategies found' : 'No strategies yet'}
          </h3>
          <p className="text-gray-500 mb-6">
            {searchTerm 
              ? 'Try adjusting your search terms'
              : 'Get started by creating your first trading strategy'
            }
          </p>
          {!searchTerm && (
            <Link
              to="/strategies/new"
              className="btn btn-primary"
            >
              <Plus className="h-4 w-4 mr-2" />
              Create Strategy
            </Link>
          )}
        </div>
      )}

      {/* Delete Confirmation Modal */}
      {showDeleteModal && strategyToDelete && (
        <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center z-50">
          <div className="bg-white rounded-lg p-6 max-w-md w-full mx-4">
            <h3 className="text-lg font-semibold text-gray-900 mb-4">
              Delete Strategy
            </h3>
            <p className="text-gray-600 mb-6">
              Are you sure you want to delete "{strategyToDelete.name}"? This action cannot be undone.
            </p>
            <div className="flex space-x-3">
              <button
                onClick={() => {
                  setShowDeleteModal(false);
                  setStrategyToDelete(null);
                }}
                className="btn btn-secondary flex-1"
              >
                Cancel
              </button>
              <button
                onClick={() => handleDelete(strategyToDelete.id)}
                className="btn btn-danger flex-1"
              >
                <Trash2 className="h-4 w-4 mr-1" />
                Delete
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default StrategyList;
