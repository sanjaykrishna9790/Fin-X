const axios = require('axios');

class StockService {
  constructor(apiKey) {
    this.apiKey = apiKey;
    this.baseUrl = 'https://www.alphavantage.co/query';
  }

  /**
   * Fetch daily stock data for the past year
   * @param {string} symbol - Stock symbol (e.g., 'AAPL')
   * @returns {Object} - Formatted stock data with dates and prices
   */
  async getStockData(symbol) {
    try {
      const response = await axios.get(this.baseUrl, {
        params: {
          function: 'TIME_SERIES_DAILY',
          symbol: symbol.toUpperCase(),
          apikey: this.apiKey,
          outputsize: 'full'
        }
      });

      // Check for API errors
      if (response.data['Error Message']) {
        throw new Error('Invalid stock symbol');
      }

      if (response.data['Note']) {
        throw new Error('API rate limit reached. Please try again later.');
      }

      const timeSeries = response.data['Time Series (Daily)'];
      if (!timeSeries) {
        throw new Error('No data available for this symbol');
      }

      // Get last 1 year of data (approximately 252 trading days)
      const dates = Object.keys(timeSeries).slice(0, 252).reverse();
      const prices = dates.map(date => ({
        date,
        open: parseFloat(timeSeries[date]['1. open']),
        high: parseFloat(timeSeries[date]['2. high']),
        low: parseFloat(timeSeries[date]['3. low']),
        close: parseFloat(timeSeries[date]['4. close']),
        volume: parseInt(timeSeries[date]['5. volume'])
      }));

      return {
        symbol: symbol.toUpperCase(),
        prices,
        lastUpdated: new Date().toISOString()
      };
    } catch (error) {
      if (error.response) {
        throw new Error('Failed to fetch stock data from API');
      }
      throw error;
    }
  }
}

module.exports = StockService;
