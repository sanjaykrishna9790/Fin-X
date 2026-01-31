const express = require('express');
const cors = require('cors');
const path = require('path');
const fs = require('fs').promises;
require('dotenv').config();

const StockService = require('./services/stockService');
const aiService = require('./services/aiService');

const app = express();
const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(express.json());
app.use(express.static('public'));

// Initialize services
const stockService = new StockService(process.env.ALPHA_VANTAGE_API_KEY);

// Demo credentials
const DEMO_USER = {
    username: 'demo',
    password: 'demo123'
};

// History file path
const HISTORY_FILE = path.join(__dirname, 'data', 'history.json');

/**
 * POST /api/login
 * Simple demo authentication
 */
app.post('/api/login', (req, res) => {
    const { username, password } = req.body;

    if (username === DEMO_USER.username && password === DEMO_USER.password) {
        res.json({
            success: true,
            message: 'Login successful',
            user: { username: DEMO_USER.username }
        });
    } else {
        res.status(401).json({
            success: false,
            message: 'Invalid credentials'
        });
    }
});

/**
 * POST /api/analyze
 * Analyze a stock symbol
 */
app.post('/api/analyze', async (req, res) => {
    try {
        const { symbol } = req.body;

        if (!symbol) {
            return res.status(400).json({
                success: false,
                message: 'Stock symbol is required'
            });
        }

        // Check if API key is configured
        if (!process.env.ALPHA_VANTAGE_API_KEY || process.env.ALPHA_VANTAGE_API_KEY === 'your_api_key_here') {
            return res.status(500).json({
                success: false,
                message: 'API key not configured. Please set ALPHA_VANTAGE_API_KEY in .env file'
            });
        }

        // Fetch stock data
        console.log(`Fetching stock data for ${symbol}...`);
        const stockData = await stockService.getStockData(symbol);

        // Generate AI analysis
        console.log(`Analyzing ${symbol}...`);
        const analysis = aiService.analyzeStock(stockData);

        // Save to history
        await saveToHistory({
            symbol: stockData.symbol,
            recommendation: analysis.recommendation,
            confidence: analysis.confidence,
            currentPrice: analysis.indicators.currentPrice,
            analyzedAt: analysis.analyzedAt
        });

        res.json({
            success: true,
            data: {
                stock: stockData,
                analysis
            }
        });

    } catch (error) {
        console.error('Analysis error:', error.message);
        res.status(500).json({
            success: false,
            message: error.message
        });
    }
});

/**
 * GET /api/history
 * Get analysis history
 */
app.get('/api/history', async (req, res) => {
    try {
        const history = await getHistory();
        res.json({
            success: true,
            data: history
        });
    } catch (error) {
        console.error('History error:', error.message);
        res.status(500).json({
            success: false,
            message: 'Failed to load history'
        });
    }
});

/**
 * Save analysis to history
 */
async function saveToHistory(entry) {
    try {
        const history = await getHistory();
        history.unshift(entry); // Add to beginning

        // Keep only last 50 entries
        const trimmedHistory = history.slice(0, 50);

        await fs.writeFile(HISTORY_FILE, JSON.stringify(trimmedHistory, null, 2));
    } catch (error) {
        console.error('Error saving to history:', error);
    }
}

/**
 * Get history from file
 */
async function getHistory() {
    try {
        const data = await fs.readFile(HISTORY_FILE, 'utf8');
        return JSON.parse(data);
    } catch (error) {
        // If file doesn't exist or is empty, return empty array
        return [];
    }
}

// Start server
app.listen(PORT, () => {
    console.log(`\n🚀 AI Stock Analysis Server Running!`);
    console.log(`📡 Server: http://localhost:${PORT}`);
    console.log(`\n👤 Demo Login Credentials:`);
    console.log(`   Username: ${DEMO_USER.username}`);
    console.log(`   Password: ${DEMO_USER.password}`);
    console.log(`\n⚡ Ready to analyze stocks!\n`);
});
