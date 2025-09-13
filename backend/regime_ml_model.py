# import pandas as pd
# from sklearn.cluster import KMeans
# from sklearn.preprocessing import StandardScaler
# from indicators import rsi, sma, ema, volatility

# def detect_market_regimes_ml(df, n_clusters=3):
#     """
#     ML-based market regime detection using clustering on technical indicators.

#     Parameters:
#     -----------
#     df : pd.DataFrame
#         Must include 'close' and 'volume' columns indexed by datetime.
#     n_clusters : int
#         Number of regime clusters to identify (default 3 for Bull, Bear, Sideways).

#     Returns:
#     --------
#     pd.Series with regime labels indexed by date (e.g. 'Bull', 'Bear', 'Sideways').
#     """
#     data = df.copy()
#     data['returns'] = data['close'].pct_change()
#     data['volatility'] = volatility(data['close'])
#     data['sma_50'] = sma(data['close'], period=50)
#     data['ema_20'] = ema(data['close'], period=20)
#     data['rsi_14'] = rsi(data['close'], period=14)

#     # Normalize volume by rolling z-score
#     volume_mean = data['volume'].rolling(window=20).mean()
#     volume_std = data['volume'].rolling(window=20).std()
#     data['volume_normalized'] = (data['volume'] - volume_mean) / volume_std

#     # Select features and drop rows with NaNs due to indicator calculation
#     features = data[['returns', 'volatility', 'sma_50', 'ema_20', 'rsi_14', 'volume_normalized']].dropna()

#     # Standardize features for clustering
#     scaler = StandardScaler()
#     X_scaled = scaler.fit_transform(features)

#     # KMeans clustering to identify regimes
#     kmeans = KMeans(n_clusters=n_clusters, random_state=42)
#     cluster_labels = kmeans.fit_predict(X_scaled)

#     # Map cluster labels to regime names heuristically by cluster center returns
#     cluster_centers = kmeans.cluster_centers_
#     mean_returns = cluster_centers[:, 0]  # returns are first feature
#     sorted_indices = mean_returns.argsort()

#     regime_map = {}
#     if n_clusters >= 3:
#         regime_map[sorted_indices[-1]] = 'Bull'
#         regime_map[sorted_indices[0]] = 'Bear'
#         for idx in sorted_indices[1:-1]:
#             regime_map[idx] = 'Sideways'
#     else:
#         for idx in range(n_clusters):
#             regime_map[idx] = f"Regime_{idx}"

#     mapped_regimes = pd.Series(cluster_labels, index=features.index).map(regime_map).fillna('Unknown')
#     mapped_regimes.name = 'regime_ml'

#     return mapped_regimes











import pandas as pd
import numpy as np
from sklearn.mixture import GaussianMixture
from indicators import rsi, sma, ema, volatility

def detect_market_regimes_ml(df, n_states=3):
    """
    Detect market regimes using Gaussian Mixture Model clustering.

    Parameters:
    - df: DataFrame with 'close' prices indexed by date
    - n_states: Number of market regimes to detect (default 3)

    Returns:
    - pd.Series with regime labels indexed by df index
    """
    df = df.copy()
    df['returns'] = df['close'].pct_change()
    df['rsi'] = rsi(df['close'])
    df['sma'] = sma(df['close'])
    df['volatility'] = volatility(df['close'])

    # Prepare features, drop NA rows for fitting
    features = df[['returns', 'rsi', 'sma', 'volatility']].dropna()
    # Normalize features (mean=0, std=1)
    features_norm = (features - features.mean()) / features.std()

    # Fit GMM
    gmm = GaussianMixture(n_components=n_states, covariance_type='full', random_state=42)
    gmm.fit(features_norm)

    # Predict regime for each point
    regimes = gmm.predict(features_norm)

    # Assign NaN regime for initial rows dropped due to NA
    regime_series = pd.Series(index=df.index, dtype='object')
    regime_series.loc[features_norm.index] = regimes

    return regime_series
