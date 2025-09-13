# AlgoPlayground Testing Guide

This guide will help you test the complete AlgoPlayground application with strategy creation and backtesting.

## Quick Start

### Option 1: Use the Complete Setup Script
```bash
# Run the complete setup script
start_complete.bat
```

### Option 2: Manual Setup

1. **Start Backend**:
   ```bash
   cd user_service
   python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
   ```

2. **Start Frontend** (in new terminal):
   ```bash
   cd frontend
   npm install
   npm start
   ```

## Testing the Complete Flow

### 1. User Registration & Login

1. Go to `http://localhost:3000`
2. Click "Create a new account"
3. Fill in the registration form:
   - Email: `test@example.com`
   - Username: `testuser`
   - Password: `password123`
4. Click "Create account"
5. You should be automatically logged in and redirected to the dashboard

### 2. Create Your First Strategy

1. From the dashboard, click "New Strategy" or go to "Strategies" → "New Strategy"
2. Fill in the strategy form:
   - **Strategy Name**: `RSI Mean Reversion`
   - **Description**: `Buy when RSI < 30, sell when RSI > 70`
3. Click "Create Strategy"
4. You should be redirected to the strategy detail page

### 3. Create Additional Strategies

1. Go to "Strategies" page
2. Click "New Strategy" again
3. Create a few more strategies:
   - **Strategy Name**: `Moving Average Crossover`
   - **Description**: `Buy when SMA(20) > SMA(50), sell when SMA(20) < SMA(50)`
   
   - **Strategy Name**: `Bollinger Bands`
   - **Description**: `Buy when price touches lower band, sell when price touches upper band`

### 4. Test Backtesting

1. Go to "Backtest" page
2. Select one of your strategies from the dropdown
3. Configure backtest parameters:
   - **Symbol**: Choose from AAPL, GOOGL, MSFT, TSLA, AMZN
   - **Start Date**: `2020-01-01`
   - **End Date**: `2023-01-01`
   - **Initial Capital**: `10000`
4. Click "Run Backtest"
5. Wait for results (should take 2-3 seconds)
6. Review the results:
   - Performance metrics (Final Value, Total Return, Sharpe Ratio, etc.)
   - Equity curve chart
   - Recent trades table

### 5. Test Strategy Management

1. Go to "Strategies" page
2. You should see all your created strategies
3. Test the following actions:
   - **View Details**: Click on any strategy to view details
   - **Edit Strategy**: Click "Edit" button, modify name/description, save
   - **Delete Strategy**: Click the three dots menu, then "Delete"
   - **Search**: Use the search box to filter strategies

### 6. Test Profile Management

1. Go to "Profile" page
2. Click "Edit Profile"
3. Update your display name
4. Click "Save Changes"
5. Verify the changes are reflected

## Expected Results

### Dashboard
- Shows total number of strategies created
- Displays recent strategies
- Quick action buttons work

### Strategy Management
- Can create new strategies
- Can edit existing strategies
- Can delete strategies
- Search functionality works
- All CRUD operations work correctly

### Backtesting
- Can select strategies from dropdown
- Can configure backtest parameters
- Generates realistic mock results
- Shows performance metrics
- Displays equity curve chart
- Shows trade history

### Authentication
- Registration works
- Login works
- Logout works
- Protected routes work
- Token management works

## Troubleshooting

### Common Issues

1. **"Strategies table doesn't exist"**:
   - The database tables need to be created
   - Run the backend once to create tables automatically
   - Or run: `python test_backend.py`

2. **"Cannot create strategy"**:
   - Check if you're logged in
   - Check browser console for errors
   - Verify backend is running on port 8000

3. **"Backtest fails"**:
   - Make sure you've selected a strategy
   - Check that the backend is running
   - Verify the backtest API endpoint is working

4. **CORS errors**:
   - Backend CORS is configured for localhost:3000
   - Make sure frontend is running on port 3000

### Debug Mode

1. **Backend Logs**: Check the terminal where you started the backend
2. **Frontend Logs**: Open browser DevTools (F12) → Console tab
3. **Network Tab**: Check API calls in browser DevTools → Network tab

### API Testing

You can test the API directly using the Swagger UI:
- Go to `http://localhost:8000/docs`
- Test the endpoints manually
- Check authentication flow

## Success Criteria

✅ **User can register and login**  
✅ **User can create multiple strategies**  
✅ **User can edit and delete strategies**  
✅ **User can run backtests on strategies**  
✅ **Backtest results are displayed correctly**  
✅ **All API endpoints work correctly**  
✅ **Frontend and backend communicate properly**  
✅ **Authentication is secure and working**  

## Next Steps

Once everything is working:

1. **Add Real Data**: Replace mock backtest data with real market data
2. **Strategy Rules**: Implement actual strategy rule configuration
3. **Advanced Analytics**: Add more detailed performance metrics
4. **Real-time Data**: Add live market data feeds
5. **Paper Trading**: Implement paper trading functionality

The application is now fully functional for strategy creation and backtesting!
