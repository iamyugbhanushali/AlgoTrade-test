import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import { strategyAPI } from '../services/api';
import { 
  Target, 
  TrendingUp, 
  BarChart3, 
  Plus,
  Activity,
  DollarSign,
  ArrowUpRight,
  ArrowDownRight
} from 'lucide-react';

const Dashboard = () => {
  const { user } = useAuth();
  const [strategies, setStrategies] = useState([]);
  const [loading, setLoading] = useState(true);
  const [stats, setStats] = useState({
    totalStrategies: 0,
    activeStrategies: 0,
    totalPnL: 0,
    winRate: 0,
  });

  useEffect(() => {
    fetchStrategies();
  }, []);

  const fetchStrategies = async () => {
    try {
      const data = await strategyAPI.getStrategies();
      setStrategies(data);
      
      // Calculate basic stats
      setStats({
        totalStrategies: data.length,
        activeStrategies: data.length, // For now, all strategies are considered active
        totalPnL: 0, // This would come from backtest results
        winRate: 0, // This would come from backtest results
      });
    } catch (error) {
      console.error('Failed to fetch strategies:', error);
    } finally {
      setLoading(false);
    }
  };

  const StatCard = ({ title, value, icon: Icon, change, changeType, gradient, type }) => (
    <div className={`metric-card ${type || ''} hover-lift animate-fadeInUp`}>
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm font-bold text-gray-400 mb-3 uppercase tracking-wide">{title}</p>
          <p className="text-4xl font-black text-gradient mb-3">{value}</p>
          {change && (
            <div className={`flex items-center text-sm font-bold ${
              changeType === 'positive' ? 'text-green-400' : 'text-red-400'
            }`}>
              {changeType === 'positive' ? (
                <ArrowUpRight className="h-5 w-5 mr-2" />
              ) : (
                <ArrowDownRight className="h-5 w-5 mr-2" />
              )}
              {change}
            </div>
          )}
        </div>
        <div className={`p-5 rounded-3xl ${gradient || 'bg-gradient-to-r from-cyan-400 to-blue-500'} shadow-glow neon-pulse`}>
          <Icon className="h-10 w-10 text-white" />
        </div>
      </div>
    </div>
  );

  if (loading) {
    return (
      <div className="p-6">
        <div className="loading-container">
          <div className="loading-spinner"></div>
          <p className="text-lg text-gray-600">Loading your dashboard...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="p-8 relative">
      {/* Header */}
      <div className="mb-12 animate-fadeInUp">
        <h1 className="text-6xl font-black text-gradient mb-6 tracking-tight">
          WELCOME BACK, {user?.display_name || user?.username || 'TRADER'}! 🚀
        </h1>
        <p className="text-2xl text-gray-300 mb-4 font-medium">
          Your algorithmic trading empire awaits
        </p>
        <p className="text-lg text-gray-400">Ready to dominate the markets with AI-powered strategies?</p>
      </div>

      {/* Stats Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-8 mb-12">
        <StatCard
          title="Total Strategies"
          value={stats.totalStrategies}
          icon={Target}
          gradient="bg-gradient-to-r from-cyan-400 to-blue-500"
          type="strategies"
        />
        <StatCard
          title="Active Strategies"
          value={stats.activeStrategies}
          icon={Activity}
          gradient="bg-gradient-to-r from-green-400 to-cyan-500"
          type="active"
        />
        <StatCard
          title="Total P&L"
          value={`$${stats.totalPnL.toFixed(2)}`}
          icon={DollarSign}
          change="+12.5%"
          changeType="positive"
          gradient="bg-gradient-to-r from-yellow-400 to-orange-500"
          type="portfolio"
        />
        <StatCard
          title="Win Rate"
          value={`${stats.winRate.toFixed(1)}%`}
          icon={TrendingUp}
          change="+2.1%"
          changeType="positive"
          gradient="bg-gradient-to-r from-purple-400 to-pink-500"
          type="performance"
        />
      </div>

      {/* Quick Actions */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8">
        <div className="card hover-lift animate-fadeInUp">
          <div className="flex items-center justify-between mb-6">
            <h3 className="text-xl font-bold text-gradient">Quick Actions</h3>
            <div className="h-1 w-12 bg-gradient-to-r from-blue-500 to-purple-600 rounded-full"></div>
          </div>
          <div className="space-y-4">
            <Link
              to="/strategies"
              className="flex items-center p-4 bg-gradient-to-r from-blue-50 to-purple-50 rounded-xl hover:from-blue-100 hover:to-purple-100 transition-all duration-300 hover-lift border border-blue-100"
            >
              <div className="p-3 bg-gradient-to-r from-blue-500 to-purple-600 rounded-xl mr-4 shadow-glow">
                <Target className="h-6 w-6 text-white" />
              </div>
              <div>
                <p className="font-semibold text-gray-900 text-lg">Manage Strategies</p>
                <p className="text-sm text-gray-600">View and edit your trading strategies</p>
              </div>
            </Link>
            <Link
              to="/backtest"
              className="flex items-center p-4 bg-gradient-to-r from-green-50 to-teal-50 rounded-xl hover:from-green-100 hover:to-teal-100 transition-all duration-300 hover-lift border border-green-100"
            >
              <div className="p-3 bg-gradient-to-r from-green-500 to-teal-600 rounded-xl mr-4 shadow-glow">
                <BarChart3 className="h-6 w-6 text-white" />
              </div>
              <div>
                <p className="font-semibold text-gray-900 text-lg">Run Backtest</p>
                <p className="text-sm text-gray-600">Test your strategies with historical data</p>
              </div>
            </Link>
            <Link
              to="/strategies/new"
              className="flex items-center p-4 bg-gradient-to-r from-purple-50 to-pink-50 rounded-xl hover:from-purple-100 hover:to-pink-100 transition-all duration-300 hover-lift border border-purple-100"
            >
              <div className="p-3 bg-gradient-to-r from-purple-500 to-pink-600 rounded-xl mr-4 shadow-glow">
                <Plus className="h-6 w-6 text-white" />
              </div>
              <div>
                <p className="font-semibold text-gray-900 text-lg">Create New Strategy</p>
                <p className="text-sm text-gray-600">Build a new algorithmic trading strategy</p>
              </div>
            </Link>
          </div>
        </div>

        <div className="card hover-lift animate-fadeInUp">
          <div className="flex items-center justify-between mb-6">
            <h3 className="text-xl font-bold text-gradient">Recent Strategies</h3>
            <Link
              to="/strategies"
              className="text-sm text-blue-600 hover:text-purple-600 font-medium transition-colors duration-300"
            >
              View all →
            </Link>
          </div>
          <div className="space-y-4">
            {strategies.length > 0 ? (
              strategies.slice(0, 3).map((strategy) => (
                <div key={strategy.id} className="flex items-center justify-between p-4 bg-gradient-to-r from-gray-50 to-blue-50 rounded-xl border border-gray-100 hover:shadow-md transition-all duration-300">
                  <div className="flex items-center">
                    <div className="p-2 bg-gradient-to-r from-blue-500 to-purple-600 rounded-lg mr-4">
                      <Target className="h-5 w-5 text-white" />
                    </div>
                    <div>
                      <p className="font-semibold text-gray-900 text-lg">{strategy.name}</p>
                      <p className="text-sm text-gray-600 line-clamp-2">
                        {strategy.description || 'No description available'}
                      </p>
                    </div>
                  </div>
                  <div className="text-sm text-gray-500 font-medium">
                    {new Date(strategy.created_at).toLocaleDateString()}
                  </div>
                </div>
              ))
            ) : (
              <div className="text-center py-8">
                <div className="h-16 w-16 bg-gradient-to-r from-blue-500 to-purple-600 rounded-full flex items-center justify-center mx-auto mb-4 shadow-glow">
                  <Target className="h-8 w-8 text-white" />
                </div>
                <p className="text-gray-500 mb-4 text-lg">No strategies yet</p>
                <p className="text-gray-400 mb-6">Start building your algorithmic trading empire!</p>
                <Link
                  to="/strategies/new"
                  className="btn btn-primary hover-lift"
                >
                  <Plus className="h-5 w-5 mr-2" />
                  Create your first strategy
                </Link>
              </div>
            )}
          </div>
        </div>
      </div>

      {/* Market Overview Placeholder */}
      <div className="card hover-lift animate-fadeInUp">
        <div className="flex items-center justify-between mb-6">
          <h3 className="text-xl font-bold text-gradient">Market Overview</h3>
          <div className="h-1 w-12 bg-gradient-to-r from-green-500 to-teal-600 rounded-full"></div>
        </div>
        <div className="text-center py-12">
          <div className="h-20 w-20 bg-gradient-to-r from-green-500 to-teal-600 rounded-full flex items-center justify-center mx-auto mb-6 shadow-glow">
            <BarChart3 className="h-10 w-10 text-white" />
          </div>
          <p className="text-gray-500 mb-4 text-lg font-medium">Market data visualization coming soon</p>
          <p className="text-sm text-gray-400 max-w-md mx-auto">
            This section will display real-time market data, performance metrics, and advanced analytics
          </p>
          <div className="mt-6 flex justify-center space-x-4">
            <div className="px-4 py-2 bg-gradient-to-r from-blue-50 to-purple-50 rounded-lg border border-blue-100">
              <span className="text-sm font-medium text-gray-600">📊 Live Charts</span>
            </div>
            <div className="px-4 py-2 bg-gradient-to-r from-green-50 to-teal-50 rounded-lg border border-green-100">
              <span className="text-sm font-medium text-gray-600">📈 Real-time Data</span>
            </div>
            <div className="px-4 py-2 bg-gradient-to-r from-purple-50 to-pink-50 rounded-lg border border-purple-100">
              <span className="text-sm font-medium text-gray-600">🎯 Analytics</span>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Dashboard;
