import React, { useState, useEffect } from 'react';
import { useSearchParams, Link } from 'react-router-dom';
import { strategyAPI, backtestAPI } from '../services/api';
import { 
  BarChart3, 
  Play, 
  Settings, 
  TrendingUp,
  Calendar,
  DollarSign,
  Target,
  ArrowLeft
} from 'lucide-react';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import toast from 'react-hot-toast';

const BacktestInterface = () => {
  const [searchParams] = useSearchParams();
  const [strategies, setStrategies] = useState([]);
  const [selectedStrategy, setSelectedStrategy] = useState('');
  const [backtestParams, setBacktestParams] = useState({
    symbol: 'AAPL',
    startDate: '2020-01-01',
    endDate: '2023-01-01',
    initialCapital: 10000,
  });
  const [backtestResults, setBacktestResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [strategiesLoading, setStrategiesLoading] = useState(true);

  useEffect(() => {
    fetchStrategies();
    const strategyId = searchParams.get('strategy');
    if (strategyId) {
      setSelectedStrategy(strategyId);
    }
  }, [searchParams]);

  const fetchStrategies = async () => {
    try {
      const data = await strategyAPI.getStrategies();
      setStrategies(data);
    } catch (error) {
      console.error('Failed to fetch strategies:', error);
      toast.error('Failed to load strategies');
    } finally {
      setStrategiesLoading(false);
    }
  };

  const runBacktest = async () => {
    if (!selectedStrategy) {
      toast.error('Please select a strategy');
      return;
    }

    setLoading(true);
    try {
      const backtestData = {
        strategy_id: selectedStrategy,
        symbol: backtestParams.symbol,
        start_date: backtestParams.startDate,
        end_date: backtestParams.endDate,
        initial_capital: backtestParams.initialCapital,
      };
      
      const results = await backtestAPI.runBacktest(backtestData);
      
      // Transform the results to match our component's expected format
      const transformedResults = {
        finalValue: results.final_value,
        totalReturn: results.total_return,
        sharpeRatio: results.sharpe_ratio,
        maxDrawdown: results.max_drawdown,
        winRate: results.win_rate,
        totalTrades: results.total_trades,
        equityCurve: results.equity_curve,
        trades: results.trades,
      };
      
      setBacktestResults(transformedResults);
      toast.success('Backtest completed successfully!');
    } catch (error) {
      console.error('Backtest failed:', error);
      const message = error.response?.data?.detail || 'Backtest failed. Please try again.';
      toast.error(message);
    } finally {
      setLoading(false);
    }
  };

  const generateMockEquityCurve = () => {
    const data = [];
    const startValue = backtestParams.initialCapital;
    const endValue = startValue * 1.25;
    const days = 365;
    
    for (let i = 0; i < days; i++) {
      const date = new Date('2020-01-01');
      date.setDate(date.getDate() + i);
      
      // Generate realistic equity curve with some volatility
      const progress = i / days;
      const baseValue = startValue + (endValue - startValue) * progress;
      const noise = (Math.random() - 0.5) * 500;
      const value = Math.max(baseValue + noise, startValue * 0.8);
      
      data.push({
        date: date.toISOString().split('T')[0],
        value: Math.round(value),
      });
    }
    
    return data;
  };

  const generateMockTrades = () => {
    const trades = [];
    const symbols = ['AAPL', 'GOOGL', 'MSFT', 'TSLA', 'AMZN'];
    
    for (let i = 0; i < 10; i++) {
      const date = new Date('2020-01-01');
      date.setDate(date.getDate() + i * 30);
      
      trades.push({
        id: i + 1,
        date: date.toISOString().split('T')[0],
        symbol: symbols[Math.floor(Math.random() * symbols.length)],
        action: Math.random() > 0.5 ? 'BUY' : 'SELL',
        quantity: Math.floor(Math.random() * 100) + 10,
        price: Math.round((Math.random() * 200 + 50) * 100) / 100,
        pnl: Math.round((Math.random() - 0.3) * 1000),
      });
    }
    
    return trades;
  };

  const StatCard = ({ title, value, icon: Icon, color = 'blue' }) => (
    <div className="card">
      <div className="flex items-center">
        <div className={`p-3 bg-${color}-100 rounded-full mr-4`}>
          <Icon className={`h-6 w-6 text-${color}-600`} />
        </div>
        <div>
          <p className="text-sm font-medium text-gray-600">{title}</p>
          <p className="text-2xl font-bold text-gray-900">{value}</p>
        </div>
      </div>
    </div>
  );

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
            <h1 className="text-3xl font-bold text-gray-900">Backtest Interface</h1>
            <p className="text-gray-600 mt-1">
              Test your trading strategies with historical data
            </p>
          </div>
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Configuration Panel */}
        <div className="lg:col-span-1">
          <div className="card">
            <div className="card-header">
              <h3 className="card-title">Backtest Configuration</h3>
            </div>
            
            <div className="space-y-4">
              <div>
                <label className="form-label">Strategy</label>
                <select
                  className="form-input"
                  value={selectedStrategy}
                  onChange={(e) => setSelectedStrategy(e.target.value)}
                  disabled={strategiesLoading}
                >
                  <option value="">Select a strategy</option>
                  {strategies.map((strategy) => (
                    <option key={strategy.id} value={strategy.id}>
                      {strategy.name}
                    </option>
                  ))}
                </select>
              </div>

              <div>
                <label className="form-label">Symbol</label>
                <select
                  className="form-input"
                  value={backtestParams.symbol}
                  onChange={(e) => setBacktestParams(prev => ({
                    ...prev,
                    symbol: e.target.value
                  }))}
                >
                  <option value="AAPL">AAPL - Apple Inc.</option>
                  <option value="GOOGL">GOOGL - Alphabet Inc.</option>
                  <option value="MSFT">MSFT - Microsoft Corporation</option>
                  <option value="TSLA">TSLA - Tesla Inc.</option>
                  <option value="AMZN">AMZN - Amazon.com Inc.</option>
                </select>
              </div>

              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="form-label">Start Date</label>
                  <input
                    type="date"
                    className="form-input"
                    value={backtestParams.startDate}
                    onChange={(e) => setBacktestParams(prev => ({
                      ...prev,
                      startDate: e.target.value
                    }))}
                  />
                </div>
                <div>
                  <label className="form-label">End Date</label>
                  <input
                    type="date"
                    className="form-input"
                    value={backtestParams.endDate}
                    onChange={(e) => setBacktestParams(prev => ({
                      ...prev,
                      endDate: e.target.value
                    }))}
                  />
                </div>
              </div>

              <div>
                <label className="form-label">Initial Capital ($)</label>
                <input
                  type="number"
                  className="form-input"
                  value={backtestParams.initialCapital}
                  onChange={(e) => setBacktestParams(prev => ({
                    ...prev,
                    initialCapital: parseInt(e.target.value)
                  }))}
                  min="1000"
                  step="1000"
                />
              </div>

              <button
                onClick={runBacktest}
                disabled={loading || !selectedStrategy}
                className="btn btn-primary w-full"
              >
                {loading ? (
                  <div className="loading-spinner w-4 h-4"></div>
                ) : (
                  <>
                    <Play className="h-4 w-4 mr-2" />
                    Run Backtest
                  </>
                )}
              </button>
            </div>
          </div>
        </div>

        {/* Results Panel */}
        <div className="lg:col-span-2">
          {backtestResults ? (
            <div className="space-y-6">
              {/* Performance Metrics */}
              <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                <StatCard
                  title="Final Value"
                  value={`$${backtestResults.finalValue.toLocaleString()}`}
                  icon={DollarSign}
                  color="green"
                />
                <StatCard
                  title="Total Return"
                  value={`${backtestResults.totalReturn.toFixed(1)}%`}
                  icon={TrendingUp}
                  color="blue"
                />
                <StatCard
                  title="Sharpe Ratio"
                  value={backtestResults.sharpeRatio.toFixed(2)}
                  icon={BarChart3}
                  color="purple"
                />
                <StatCard
                  title="Max Drawdown"
                  value={`${backtestResults.maxDrawdown.toFixed(1)}%`}
                  icon={Target}
                  color="red"
                />
              </div>

              {/* Equity Curve Chart */}
              <div className="card">
                <div className="card-header">
                  <h3 className="card-title">Equity Curve</h3>
                </div>
                <div className="h-80">
                  <ResponsiveContainer width="100%" height="100%">
                    <LineChart data={backtestResults.equityCurve}>
                      <CartesianGrid strokeDasharray="3 3" />
                      <XAxis 
                        dataKey="date" 
                        tickFormatter={(value) => new Date(value).toLocaleDateString()}
                      />
                      <YAxis tickFormatter={(value) => `$${value.toLocaleString()}`} />
                      <Tooltip 
                        labelFormatter={(value) => new Date(value).toLocaleDateString()}
                        formatter={(value) => [`$${value.toLocaleString()}`, 'Portfolio Value']}
                      />
                      <Line 
                        type="monotone" 
                        dataKey="value" 
                        stroke="#3b82f6" 
                        strokeWidth={2}
                        dot={false}
                      />
                    </LineChart>
                  </ResponsiveContainer>
                </div>
              </div>

              {/* Recent Trades */}
              <div className="card">
                <div className="card-header">
                  <h3 className="card-title">Recent Trades</h3>
                </div>
                <div className="overflow-x-auto">
                  <table className="w-full">
                    <thead>
                      <tr className="border-b border-gray-200">
                        <th className="text-left py-2">Date</th>
                        <th className="text-left py-2">Symbol</th>
                        <th className="text-left py-2">Action</th>
                        <th className="text-left py-2">Quantity</th>
                        <th className="text-left py-2">Price</th>
                        <th className="text-left py-2">P&L</th>
                      </tr>
                    </thead>
                    <tbody>
                      {backtestResults.trades.slice(0, 10).map((trade) => (
                        <tr key={trade.id} className="border-b border-gray-100">
                          <td className="py-2">{trade.date}</td>
                          <td className="py-2 font-medium">{trade.symbol}</td>
                          <td className="py-2">
                            <span className={`px-2 py-1 text-xs rounded-full ${
                              trade.action === 'BUY' 
                                ? 'bg-green-100 text-green-800' 
                                : 'bg-red-100 text-red-800'
                            }`}>
                              {trade.action}
                            </span>
                          </td>
                          <td className="py-2">{trade.quantity}</td>
                          <td className="py-2">${trade.price}</td>
                          <td className={`py-2 font-medium ${
                            trade.pnl >= 0 ? 'text-green-600' : 'text-red-600'
                          }`}>
                            ${trade.pnl}
                          </td>
                        </tr>
                      ))}
                    </tbody>
                  </table>
                </div>
              </div>
            </div>
          ) : (
            <div className="card">
              <div className="text-center py-12">
                <BarChart3 className="h-16 w-16 text-gray-400 mx-auto mb-4" />
                <h3 className="text-lg font-medium text-gray-900 mb-2">
                  No Backtest Results
                </h3>
                <p className="text-gray-500 mb-6">
                  Configure your backtest parameters and run a backtest to see results
                </p>
                <div className="text-sm text-gray-400">
                  <p>Select a strategy and click "Run Backtest" to get started</p>
                </div>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default BacktestInterface;
