# AlgoPlayground Frontend

A modern React frontend for the AlgoPlayground algorithmic trading platform. This frontend provides a complete user interface for managing trading strategies, running backtests, and analyzing performance.

## Features

- **Authentication System**: Secure login and registration with JWT token management
- **Dashboard**: Overview of strategies, performance metrics, and quick actions
- **Strategy Management**: Create, edit, delete, and view trading strategies
- **Backtesting Interface**: Test strategies with historical data and visualize results
- **Profile Management**: Update user profile and account settings
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Real-time Notifications**: Toast notifications for user feedback

## Tech Stack

- **React 18**: Modern React with hooks and functional components
- **React Router**: Client-side routing
- **Axios**: HTTP client with interceptors for token management
- **Recharts**: Data visualization for charts and graphs
- **Lucide React**: Modern icon library
- **React Hot Toast**: Toast notifications
- **CSS3**: Custom styling with modern CSS features

## Getting Started

### Prerequisites

- Node.js (v14 or higher)
- npm or yarn
- Running FastAPI backend (see backend setup)

### Installation

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Create environment file (optional):
   ```bash
   cp .env.example .env
   ```

4. Start the development server:
   ```bash
   npm start
   ```

The application will open at `http://localhost:3000`.

### Environment Variables

Create a `.env` file in the frontend directory:

```env
REACT_APP_API_URL=http://localhost:8000
```

## Project Structure

```
frontend/
├── public/
│   ├── index.html
│   └── manifest.json
├── src/
│   ├── components/
│   │   ├── Login.js
│   │   ├── Register.js
│   │   ├── Dashboard.js
│   │   ├── Navbar.js
│   │   ├── StrategyList.js
│   │   ├── StrategyDetail.js
│   │   ├── BacktestInterface.js
│   │   └── Profile.js
│   ├── contexts/
│   │   └── AuthContext.js
│   ├── services/
│   │   └── api.js
│   ├── App.js
│   ├── App.css
│   ├── index.js
│   └── index.css
├── package.json
└── README.md
```

## Key Components

### Authentication
- **AuthContext**: Global authentication state management
- **Login/Register**: Secure authentication forms with validation
- **Token Management**: Automatic token handling and refresh

### API Service
- **Axios Configuration**: Pre-configured HTTP client
- **Request/Response Interceptors**: Automatic token attachment and error handling
- **API Methods**: Organized API calls for auth and strategies

### Dashboard
- **Performance Metrics**: Key statistics and KPIs
- **Quick Actions**: Easy access to common tasks
- **Recent Activity**: Latest strategies and updates

### Strategy Management
- **Strategy List**: Grid view of all strategies with search
- **Strategy Detail**: Detailed view with edit capabilities
- **CRUD Operations**: Create, read, update, delete strategies

### Backtesting
- **Configuration Panel**: Set backtest parameters
- **Results Visualization**: Charts and performance metrics
- **Trade History**: Detailed trade log

## API Integration

The frontend integrates with the FastAPI backend through the following endpoints:

### Authentication
- `POST /api/auth/login` - User login
- `POST /api/auth/register` - User registration
- `GET /api/auth/profile` - Get user profile
- `PUT /api/auth/profile` - Update user profile

### Strategies
- `GET /strategies/` - List all strategies
- `POST /strategies/` - Create new strategy
- `GET /strategies/{id}` - Get strategy details
- `PUT /strategies/{id}` - Update strategy
- `DELETE /strategies/{id}` - Delete strategy

## Error Handling

- **Network Errors**: Automatic retry and user feedback
- **Authentication Errors**: Automatic logout on token expiration
- **Validation Errors**: Form validation with helpful messages
- **Toast Notifications**: User-friendly error messages

## Security Features

- **JWT Token Management**: Secure token storage and handling
- **Automatic Logout**: Session timeout and token expiration handling
- **Protected Routes**: Authentication-required pages
- **Input Validation**: Client-side form validation

## Development

### Available Scripts

- `npm start` - Start development server
- `npm build` - Build for production
- `npm test` - Run tests
- `npm eject` - Eject from Create React App

### Code Style

- Functional components with hooks
- Consistent naming conventions
- Modular component structure
- Responsive design principles

## Deployment

### Build for Production

```bash
npm run build
```

This creates a `build` folder with optimized production files.

### Environment Configuration

Set the `REACT_APP_API_URL` environment variable to point to your production API:

```env
REACT_APP_API_URL=https://your-api-domain.com
```

## Troubleshooting

### Common Issues

1. **CORS Errors**: Ensure backend CORS is configured for your frontend URL
2. **Token Issues**: Check token storage and API configuration
3. **Build Errors**: Verify all dependencies are installed

### Debug Mode

Enable debug logging by adding to your browser console:
```javascript
localStorage.setItem('debug', 'true');
```

## Contributing

1. Follow the existing code style
2. Add proper error handling
3. Include responsive design
4. Test on multiple browsers
5. Update documentation as needed

## License

This project is part of the AlgoPlayground platform.
