class AIService {
    /**
     * Calculate Simple Moving Average
     * @param {Array} prices - Array of price objects
     * @param {number} period - Period for SMA calculation
     * @returns {number} - SMA value
     */
    calculateSMA(prices, period) {
        if (prices.length < period) return null;

        const recentPrices = prices.slice(-period);
        const sum = recentPrices.reduce((acc, price) => acc + price.close, 0);
        return sum / period;
    }

    /**
     * Calculate Relative Strength Index
     * @param {Array} prices - Array of price objects
     * @param {number} period - Period for RSI calculation (default: 14)
     * @returns {number} - RSI value
     */
    calculateRSI(prices, period = 14) {
        if (prices.length < period + 1) return null;

        const changes = [];
        for (let i = 1; i < prices.length; i++) {
            changes.push(prices[i].close - prices[i - 1].close);
        }

        const recentChanges = changes.slice(-period);
        const gains = recentChanges.filter(change => change > 0);
        const losses = recentChanges.filter(change => change < 0).map(Math.abs);

        const avgGain = gains.length > 0 ? gains.reduce((a, b) => a + b, 0) / period : 0;
        const avgLoss = losses.length > 0 ? losses.reduce((a, b) => a + b, 0) / period : 0;

        if (avgLoss === 0) return 100;

        const rs = avgGain / avgLoss;
        const rsi = 100 - (100 / (1 + rs));

        return rsi;
    }

    /**
     * Analyze stock and generate Buy/Sell/Hold recommendation
     * @param {Object} stockData - Stock data with prices array
     * @returns {Object} - Analysis result with recommendation and reasoning
     */
    analyzeStock(stockData) {
        const { prices, symbol } = stockData;

        if (!prices || prices.length < 50) {
            return {
                recommendation: 'HOLD',
                confidence: 'LOW',
                reasoning: 'Insufficient data for reliable analysis.',
                indicators: {}
            };
        }

        // Calculate technical indicators
        const currentPrice = prices[prices.length - 1].close;
        const sma50 = this.calculateSMA(prices, 50);
        const sma200 = this.calculateSMA(prices, 200);
        const rsi = this.calculateRSI(prices, 14);

        // Price trend (last 30 days)
        const thirtyDaysAgo = prices[prices.length - 30].close;
        const priceChange = ((currentPrice - thirtyDaysAgo) / thirtyDaysAgo) * 100;

        // Analysis logic
        let recommendation = 'HOLD';
        let confidence = 'MEDIUM';
        let reasoning = [];
        let score = 0; // Positive = Buy, Negative = Sell

        // SMA Analysis
        if (sma50 && sma200) {
            if (currentPrice > sma50 && sma50 > sma200) {
                score += 2;
                reasoning.push('Price is above both 50-day and 200-day moving averages (bullish trend)');
            } else if (currentPrice < sma50 && sma50 < sma200) {
                score -= 2;
                reasoning.push('Price is below both 50-day and 200-day moving averages (bearish trend)');
            } else if (currentPrice > sma50) {
                score += 1;
                reasoning.push('Price is above 50-day moving average (short-term bullish)');
            } else {
                score -= 1;
                reasoning.push('Price is below 50-day moving average (short-term bearish)');
            }
        }

        // RSI Analysis
        if (rsi !== null) {
            if (rsi < 30) {
                score += 2;
                reasoning.push(`RSI is ${rsi.toFixed(2)} (oversold territory - potential buying opportunity)`);
            } else if (rsi > 70) {
                score -= 2;
                reasoning.push(`RSI is ${rsi.toFixed(2)} (overbought territory - potential selling opportunity)`);
            } else if (rsi >= 40 && rsi <= 60) {
                reasoning.push(`RSI is ${rsi.toFixed(2)} (neutral zone)`);
            }
        }

        // Price Trend Analysis
        if (priceChange > 10) {
            score += 1;
            reasoning.push(`Strong upward trend: +${priceChange.toFixed(2)}% in last 30 days`);
        } else if (priceChange < -10) {
            score -= 1;
            reasoning.push(`Strong downward trend: ${priceChange.toFixed(2)}% in last 30 days`);
        }

        // Determine recommendation based on score
        if (score >= 3) {
            recommendation = 'BUY';
            confidence = score >= 4 ? 'HIGH' : 'MEDIUM';
        } else if (score <= -3) {
            recommendation = 'SELL';
            confidence = score <= -4 ? 'HIGH' : 'MEDIUM';
        } else {
            recommendation = 'HOLD';
            confidence = 'MEDIUM';
            reasoning.push('Mixed signals suggest holding current position');
        }

        return {
            recommendation,
            confidence,
            reasoning: reasoning.join('. '),
            indicators: {
                currentPrice: currentPrice.toFixed(2),
                sma50: sma50 ? sma50.toFixed(2) : 'N/A',
                sma200: sma200 ? sma200.toFixed(2) : 'N/A',
                rsi: rsi ? rsi.toFixed(2) : 'N/A',
                priceChange30d: priceChange.toFixed(2) + '%'
            },
            symbol,
            analyzedAt: new Date().toISOString()
        };
    }
}

module.exports = new AIService();
