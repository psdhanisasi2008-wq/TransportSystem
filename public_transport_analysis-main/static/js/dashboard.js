// Dashboard JavaScript - Optimized & Secure
const API_BASE = '/api';

// Helper to get CSRF token
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

// Global filters state
let currentFilters = {
    route: '',
    city: '',
    date: ''
};

// Initialize dashboard
document.addEventListener('DOMContentLoaded', () => {
    initDashboard();
});

async function initDashboard() {
    await loadFilterOptions();
    refreshDashboard();
    setupEventListeners();
}

function setupEventListeners() {
    // Dropdown filters
    document.getElementById('routeFilter').addEventListener('change', (e) => {
        currentFilters.route = e.target.value;
        refreshDashboard();
        updateDateFilter(e.target.value);
    });

    document.getElementById('cityFilter').addEventListener('change', (e) => {
        currentFilters.city = e.target.value;
        refreshDashboard();
    });

    document.getElementById('dateFilter').addEventListener('change', (e) => {
        currentFilters.date = e.target.value;
        refreshDashboard();
    });

    // Chatbot input
    document.getElementById('chatQuery').addEventListener('keypress', (e) => {
        if (e.key === 'Enter') sendChatMessage();
    });
}

// Centralized refresh
async function refreshDashboard() {
    setLoading(true);
    await Promise.all([
        loadDashboardStats(),
        loadCharts(),
        loadAnomalies()
    ]);
    setLoading(false);
}

function setLoading(isLoading) {
    const main = document.querySelector('.dashboard-content');
    if (isLoading) {
        main.style.opacity = '0.5';
        main.style.pointerEvents = 'none';
    } else {
        main.style.opacity = '1';
        main.style.pointerEvents = 'all';
    }
}

// Query param builder
function getQueryParams() {
    const params = new URLSearchParams();
    if (currentFilters.route) params.append('route', currentFilters.route);
    if (currentFilters.city) params.append('city', currentFilters.city);
    if (currentFilters.date) params.append('date', currentFilters.date);
    return params.toString();
}

// API Calls
async function loadDashboardStats() {
    try {
        const response = await fetch(`/dashboard/stats/?${getQueryParams()}`);
        const data = await response.json();
        document.getElementById('totalRecords').textContent = data.total_records.toLocaleString();
        document.getElementById('totalRoutes').textContent = data.total_routes;
        document.getElementById('avgPassengers').textContent = data.average_passengers;
    } catch (error) {
        console.error('Stats error:', error);
    }
}

async function loadFilterOptions() {
    try {
        const [routesRes, citiesRes] = await Promise.all([
            fetch(`/dashboard/routes/`),
            fetch(`/dashboard/cities/`)
        ]);
        
        const routes = await routesRes.json();
        const cities = await citiesRes.json();
        
        const routeSelect = document.getElementById('routeFilter');
        const citySelect = document.getElementById('cityFilter');
        const simRouteSelect = document.getElementById('simRoute');

        routes.routes.forEach(r => {
            const opt = new Option(r, r);
            if (routeSelect) routeSelect.add(opt.cloneNode(true));
            if (simRouteSelect) simRouteSelect.add(opt);
        });

        if (citySelect) {
            cities.cities.forEach(c => {
                citySelect.add(new Option(c, c));
            });
        }
    } catch (error) {
        console.error('Filter loading error:', error);
    }
}

async function updateDateFilter(route) {
    const dateSelect = document.getElementById('dateFilter');
    if (!dateSelect) return;
    dateSelect.innerHTML = '<option value="">All Dates</option>';
    if (!route) return;

    try {
        const res = await fetch(`/dashboard/dates/?route=${route}`);
        const data = await res.json();
        data.dates.forEach(d => dateSelect.add(new Option(d, d)));
    } catch (error) {
        console.error('Date filter error:', error);
    }
}

async function loadCharts() {
    const q = getQueryParams();
    await Promise.all([
        fetchAndPlot(`${API_BASE}/charts/line/?${q}`, 'lineChart', 'line'),
        fetchAndPlot(`${API_BASE}/charts/bar/?${q}`, 'barChart', 'bar'),
        fetchAndPlot(`${API_BASE}/charts/heatmap/?${q}`, 'heatmap', 'heatmap'),
        fetchAndPlot(`${API_BASE}/charts/time-distribution/?${q}`, 'timeChart', 'pie')
    ]);
}

async function fetchAndPlot(url, elementId, type) {
    try {
        const res = await fetch(url);
        const data = await res.json();
        
        let traces = [];
        let layout = {
            paper_bgcolor: 'transparent',
            plot_bgcolor: 'transparent',
            font: { color: '#94a3b8' },
            margin: { l: 40, r: 20, t: 40, b: 40 }
        };

        if (type === 'line') {
            traces = [{
                x: data.hours, y: data.passengers, type: 'scatter', mode: 'lines+markers',
                line: { color: '#6366f1', width: 3 },
                marker: { color: '#818cf8' }
            }];
        } else if (type === 'bar') {
            traces = [{
                x: data.routes, y: data.passengers, type: 'bar',
                marker: { color: 'rgba(99, 102, 241, 0.6)', line: { color: '#6366f1', width: 1 } }
            }];
        } else if (type === 'heatmap') {
            traces = [{
                z: data.z, x: data.x, y: data.y, type: 'heatmap',
                colorscale: [[0, '#0f172a'], [1, '#6366f1']]
            }];
        } else if (type === 'pie') {
            traces = [{
                labels: data.labels, values: data.values, type: 'pie',
                hole: 0.4, marker: { colors: ['#6366f1', '#ec4899', '#06b6d4', '#f59e0b'] }
            }];
        }

        Plotly.newPlot(elementId, traces, layout, {responsive: true, displayModeBar: false});
    } catch (e) {
        document.getElementById(elementId).innerHTML = '<div class="error">Data Unavailable</div>';
    }
}

async function loadAnomalies() {
    try {
        const response = await fetch(`${API_BASE}/anomalies/active/?${getQueryParams()}`);
        const data = await response.json();
        const container = document.getElementById('anomaliesList');
        
        if (!data.anomalies || data.anomalies.length === 0) {
            container.innerHTML = '<p style="color: var(--text-muted); font-size: 0.875rem;">No active anomalies in the current view.</p>';
            return;
        }
        
        container.innerHTML = data.anomalies.map(a => `
            <div class="glass-card" style="padding: 1rem; margin-bottom: 0.75rem; border-left: 4px solid var(--${a.severity === 'high' ? 'danger' : 'accent'});">
                <div style="display: flex; justify-content: space-between;">
                    <strong>${a.route}</strong>
                    <span style="font-size: 0.75rem; color: var(--text-muted);">${a.hour}:00</span>
                </div>
                <p style="font-size: 0.875rem; margin-top: 0.5rem;">${a.passengers} passengers (Expected: ${a.expected})</p>
            </div>
        `).join('');
    } catch (error) {
        console.error('Anomalies error:', error);
    }
}

async function runSimulation(event) {
    event.preventDefault();
    const btn = event.target.querySelector('button');
    const originalText = btn.innerHTML;
    btn.innerHTML = 'Analyzing...';
    btn.disabled = true;

    try {
        const response = await fetch(`${API_BASE}/simulation/run/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken')
            },
            body: JSON.stringify({
                route: document.getElementById('simRoute').value,
                factor: parseFloat(document.getElementById('simFactor').value),
                type: document.getElementById('simType').value,
                scenario_name: document.getElementById('simName').value
            })
        });
        const data = await response.json();
        
        document.getElementById('simResults').innerHTML = `
            <div class="glass-card" style="background: rgba(99,102,241,0.1);">
                <h4 style="color: var(--primary); margin-bottom: 0.5rem;">${data.scenario_name}</h4>
                <p style="font-size: 0.875rem;">${data.recommendation}</p>
                <div style="margin-top: 1rem; display: grid; grid-template-columns: 1fr 1fr; gap: 1rem;">
                    <div><small>Original Avg</small><br><strong>${data.original_avg}</strong></div>
                    <div><small>Simulated Avg</small><br><strong>${data.simulated_avg}</strong></div>
                </div>
            </div>
        `;
    } catch (error) {
        alert('Simulation failed: Check your parameters or data.');
    } finally {
        btn.innerHTML = originalText;
        btn.disabled = false;
    }
}

async function detectAnomalies() {
    try {
        const response = await fetch(`${API_BASE}/anomalies/detect/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken')
            },
            body: JSON.stringify({threshold: 2.0})
        });
        const data = await response.json();
        alert(`Detection complete! Analyzed ${data.total_processed} records.`);
        refreshDashboard();
    } catch (error) {
        alert('Detection failed. Please try again.');
    }
}

async function sendChatMessage() {
    const input = document.getElementById('chatQuery');
    const query = input.value.trim();
    if (!query) return;

    addChatMessage(query, 'user');
    input.value = '';

    try {
        const response = await fetch(`${API_BASE}/chat/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCookie('csrftoken')
            },
            body: JSON.stringify({query})
        });
        const data = await response.json();
        addChatMessage(data.response, 'bot');
    } catch (error) {
        addChatMessage('I encountered an error processing your request.', 'bot');
    }
}

function addChatMessage(message, sender) {
    const container = document.getElementById('chatMessages');
    const msgDiv = document.createElement('div');
    msgDiv.style.cssText = `
        padding: 0.75rem 1rem;
        border-radius: 0.75rem;
        margin-bottom: 0.75rem;
        max-width: 85%;
        font-size: 0.875rem;
        ${sender === 'user' ? 'background: var(--primary); color: white; margin-left: auto;' : 'background: var(--glass); color: var(--text);'}
    `;
    msgDiv.textContent = message;
    container.appendChild(msgDiv);
    container.scrollTop = container.scrollHeight;
}

// Modal management
function showSimulationModal() {
    document.getElementById('simulationModal').style.display = 'block';
}

function closeSimulationModal() {
    document.getElementById('simulationModal').style.display = 'none';
}

window.onclick = function(event) {
    if (event.target.className === 'modal') {
        closeSimulationModal();
    }
}
