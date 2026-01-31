/**
 * AI Stock Analysis - Frontend JavaScript
 * Handles stock analysis, chart rendering, and UI updates
 */

const API_BASE_URL = 'http://localhost:5000/api';

let priceChart = null;

// Check authentication on page load
window.addEventListener('DOMContentLoaded', () => {
    const username = localStorage.getItem('username');
    if (!username) {
        window.location.href = 'index.html';
        return;
    }

    document.getElementById('displayUsername').textContent = username;

    // Check if there's a symbol in URL params (from history)
    const urlParams = new URLSearchParams(window.location.search);
    const symbol = urlParams.get('symbol');
    if (symbol) {
        document.getElementById('stockSymbol').value = symbol;
        // Auto-analyze
        analyzeStock(symbol);
    }
});

// Logout handler
document.getElementById('logoutLink').addEventListener('click', (e) => {
    e.preventDefault();
    localStorage.clear();
    window.location.href = 'index.html';
});

// Form submission handler
document.getElementById('analysisForm').addEventListener('submit', async (e) => {
    e.preventDefault();

    const symbol = document.getElementById('stockSymbol').value.trim().toUpperCase();

    if (!symbol) {
        showError('Please enter a stock symbol');
        return;
    }

    await analyzeStock(symbol);
});

/**
 * Analyze a stock symbol
 */
async function analyzeStock(symbol) {
    // Show loading state
    document.getElementById('loadingState').classList.remove('hidden');
    document.getElementById('errorAlert').classList.add('hidden');
    document.getElementById('resultsSection').classList.add('hidden');
    document.getElementById('analyzeBtn').disabled = true;
    document.getElementById('analyzeBtn').textContent = 'Analyzing...';

    try {
        const response = await fetch(`${API_BASE_URL}/analyze`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ symbol })
        });

        const result = await response.json();

        if (!result.success) {
            throw new Error(result.message);
        }

        // Display results
        displayResults(result.data);

    } catch (error) {
        console.error('Analysis error:', error);
        showError(error.message || 'Failed to analyze stock. Please try again.');
    } finally {
        document.getElementById('loadingState').classList.add('hidden');
        document.getElementById('analyzeBtn').disabled = false;
        document.getElementById('analyzeBtn').textContent = 'Analyze Stock';
    }
}

/**
 * Display analysis results
 */
function displayResults(data) {
    const { stock, prediction, signal } = data;

    // Update stock title
    document.getElementById('stockTitle').textContent =
        `${stock.company_name} (${stock.symbol})`;

    // Update prices
    document.getElementById('currentPrice').textContent = `₹${prediction.current_price}`;
    document.getElementById('predictedPrice').textContent = `₹${prediction.predicted_price}`;

    // Update price change
    const changePercent = prediction.percent_change > 0
        ? `+${prediction.percent_change}%`
        : `${prediction.percent_change}%`;
    const changeClass = prediction.percent_change >= 0 ? 'positive' : 'negative';
    document.getElementById('priceChange').innerHTML =
        `<span class="${changeClass}">${changePercent}</span>`;

    // Update confidence
    document.getElementById('confidence').textContent = `${prediction.confidence}%`;

    // Update new trading metrics
    document.getElementById('targetPrice').textContent = `₹${signal.target_price}`;
    document.getElementById('stopLoss').textContent = `₹${signal.stop_loss}`;
    document.getElementById('riskLevel').textContent = signal.risk_level;

    // Update signal badge
    const badge = document.getElementById('signalBadge');
    badge.textContent = signal.signal;
    badge.className = 'signal-badge';

    if (signal.signal === 'BUY') {
        badge.classList.add('badge-success');
    } else if (signal.signal === 'SELL') {
        badge.classList.add('badge-danger');
    } else {
        badge.classList.add('badge-warning');
    }

    // Update explanation
    document.getElementById('explanation').textContent = signal.explanation;

    // Render chart
    renderChart(stock.prices, stock.symbol);

    // Show results
    document.getElementById('resultsSection').classList.remove('hidden');

    // Scroll to results
    document.getElementById('resultsSection').scrollIntoView({
        behavior: 'smooth',
        block: 'start'
    });
}

/**
 * Set stock symbol in input and analyze (for quick example tags)
 */
function setSymbol(symbol) {
    const input = document.getElementById('stockSymbol');
    input.value = symbol;
    input.focus();
    analyzeStock(symbol);
}

/**
 * Render price chart using Chart.js
 */
function renderChart(prices, symbol) {
    const ctx = document.getElementById('priceChart').getContext('2d');

    // Prepare data
    const labels = prices.map(p => {
        const date = new Date(p.date);
        return date.toLocaleDateString('en-IN', { month: 'short', day: 'numeric' });
    });

    const closingPrices = prices.map(p => p.close);

    // Destroy existing chart
    if (priceChart) {
        priceChart.destroy();
    }

    // Create new chart
    priceChart = new Chart(ctx, {
        type: 'line',
        data: {
            labels: labels,
            datasets: [{
                label: 'Closing Price (₹)',
                data: closingPrices,
                borderColor: '#4f46e5',
                backgroundColor: 'rgba(79, 70, 229, 0.1)',
                borderWidth: 2,
                fill: true,
                tension: 0.1,
                pointRadius: 0,
                pointHoverRadius: 5,
                pointHoverBackgroundColor: '#4f46e5',
                pointHoverBorderColor: '#fff',
                pointHoverBorderWidth: 2
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    display: true,
                    position: 'top',
                },
                title: {
                    display: true,
                    text: `${symbol} - Last 1 Year Price History`,
                    font: {
                        size: 16,
                        weight: 'bold'
                    }
                },
                tooltip: {
                    mode: 'index',
                    intersect: false,
                    callbacks: {
                        label: function (context) {
                            return `Price: ₹${context.parsed.y.toFixed(2)}`;
                        }
                    }
                }
            },
            scales: {
                x: {
                    display: true,
                    title: {
                        display: true,
                        text: 'Date'
                    },
                    ticks: {
                        maxTicksLimit: 12
                    }
                },
                y: {
                    display: true,
                    title: {
                        display: true,
                        text: 'Price (₹)'
                    },
                    ticks: {
                        callback: function (value) {
                            return '₹' + value.toFixed(0);
                        }
                    }
                }
            },
            interaction: {
                mode: 'nearest',
                axis: 'x',
                intersect: false
            }
        }
    });
}

/**
 * Show error message
 */
function showError(message) {
    const errorAlert = document.getElementById('errorAlert');
    errorAlert.textContent = message;
    errorAlert.classList.remove('hidden');

    // Scroll to error
    errorAlert.scrollIntoView({ behavior: 'smooth', block: 'center' });

    // Hide after 5 seconds
    setTimeout(() => {
        errorAlert.classList.add('hidden');
    }, 5000);
}
