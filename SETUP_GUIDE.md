# AlgoPlayground Setup Guide

This guide will help you set up and run the complete AlgoPlayground application with both backend and frontend.

## Prerequisites

Before starting, ensure you have the following installed:

- **Python 3.8+** with pip
- **Node.js 14+** with npm
- **PostgreSQL** (or access to a PostgreSQL database)
- **Git** (for cloning the repository)

## Quick Start

### 1. Clone and Setup Backend

```bash
# Navigate to the user_service directory
cd user_service

# Install Python dependencies
pip install -r requirements.txt

# Set up environment variables
# Create a .env file with your database URL and JWT secret
echo "DATABASE_URL=postgresql+asyncpg://username:password@localhost:5432/algo_playground" > .env
echo "JWT_SECRET=your-super-secret-jwt-key-here" >> .env
```

### 2. Setup Frontend

```bash
# Navigate to the frontend directory
cd frontend

# Install Node.js dependencies
npm install

# Create environment file
echo "REACT_APP_API_URL=http://localhost:8000" > .env
```

### 3. Start the Application

**Option A: Use the provided batch file (Windows)**
```bash
# From the root directory
start_dev.bat
```

**Option B: Start manually**

Terminal 1 (Backend):
```bash
cd user_service
python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

Terminal 2 (Frontend):
```bash
cd frontend
npm start
```

## Detailed Setup

### Backend Configuration

1. **Database Setup**:
   - Create a PostgreSQL database named `algo_playground`
   - Update the `DATABASE_URL` in your `.env` file
   - The application will automatically create the required tables

2. **Environment Variables**:
   ```env
   DATABASE_URL=postgresql+asyncpg://username:password@localhost:5432/algo_playground
   JWT_SECRET=your-super-secret-jwt-key-here
   ACCESS_TOKEN_EXPIRE_MINUTES=1440
   ```

3. **Install Dependencies**:
   ```bash
   cd user_service
   pip install -r requirements.txt
   ```

### Frontend Configuration

1. **Environment Variables**:
   ```env
   REACT_APP_API_URL=http://localhost:8000
   ```

2. **Install Dependencies**:
   ```bash
   cd frontend
   npm install
   ```

## Accessing the Application

Once both services are running:

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## First Time Setup

1. **Register a new account**:
   - Go to http://localhost:3000/register
   - Create your account with email, username, and password

2. **Login**:
   - Use your credentials to log in at http://localhost:3000/login

3. **Create your first strategy**:
   - Navigate to the Strategies page
   - Click "New Strategy" to create your first trading strategy

4. **Run a backtest**:
   - Go to the Backtest page
   - Select a strategy and configure parameters
   - Click "Run Backtest" to see results

## Troubleshooting

### Common Issues

1. **CORS Errors**:
   - Ensure the backend is running on port 8000
   - Check that CORS is properly configured in `user_service/main.py`

2. **Database Connection Issues**:
   - Verify PostgreSQL is running
   - Check your DATABASE_URL in the .env file
   - Ensure the database exists

3. **Token Authentication Issues**:
   - Clear browser localStorage
   - Check that JWT_SECRET is set in backend .env
   - Verify the frontend is pointing to the correct API URL

4. **Port Already in Use**:
   - Backend: Change port in uvicorn command
   - Frontend: React will prompt to use a different port

### Debug Mode

Enable debug logging:

**Backend**:
```python
# In user_service/main.py, add:
import logging
logging.basicConfig(level=logging.DEBUG)
```

**Frontend**:
```javascript
// In browser console:
localStorage.setItem('debug', 'true');
```

## Development Tips

1. **Hot Reload**: Both backend and frontend support hot reload during development
2. **API Testing**: Use the Swagger UI at http://localhost:8000/docs
3. **Database Management**: Use pgAdmin or similar tools for database management
4. **Logs**: Check terminal output for both services for error messages

## Production Deployment

### Backend Deployment

1. Set production environment variables
2. Use a production WSGI server (e.g., Gunicorn with Uvicorn workers)
3. Set up reverse proxy (e.g., Nginx)
4. Configure SSL certificates

### Frontend Deployment

1. Build the production bundle:
   ```bash
   cd frontend
   npm run build
   ```

2. Serve the `build` folder with a web server
3. Update `REACT_APP_API_URL` to point to production API

## Support

If you encounter issues:

1. Check the terminal output for error messages
2. Verify all environment variables are set correctly
3. Ensure all dependencies are installed
4. Check that both services are running on the correct ports

## Features Overview

- **User Authentication**: Secure login/register with JWT tokens
- **Strategy Management**: Create, edit, and delete trading strategies
- **Backtesting**: Test strategies with historical data
- **Performance Analytics**: View detailed performance metrics
- **Responsive Design**: Works on desktop and mobile devices

The application is now ready to use! Start by creating an account and exploring the features.
