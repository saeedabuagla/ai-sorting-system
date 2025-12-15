/**
 * Dashboard Controller
 * Handles interactions for the date sorting dashboard
 */

document.addEventListener('DOMContentLoaded', () => {
    initializeDashboard();
});

function initializeDashboard() {
    const videoFeed = document.querySelector('.video-feed');
    const startBtn = document.querySelector('button:has(ion-icon[name="play-outline"])') ||
        document.evaluate("//button[contains(., 'Start')]", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;
    const stopBtn = document.querySelector('button:has(ion-icon[name="stop-outline"])') ||
        document.evaluate("//button[contains(., 'Stop')]", document, null, XPathResult.FIRST_ORDERED_NODE_TYPE, null).singleNodeValue;

    // Fallback selectors if the text-based ones fail (relying on structure)
    // Based on template: Start is first button, Stop is second in the container
    const buttons = document.querySelectorAll('.card .btn');
    const actualStartBtn = startBtn || buttons[0];
    const actualStopBtn = stopBtn || buttons[1];

    if (actualStartBtn) {
        actualStartBtn.addEventListener('click', () => {
            logSystem('Starting detection stream...');
            if (videoFeed) {
                // Add timestamp to prevent caching
                videoFeed.src = `/dashboard/video_feed?t=${new Date().getTime()}`;
                videoFeed.alt = "Connecting...";
            }
        });
    }

    if (actualStopBtn) {
        actualStopBtn.addEventListener('click', () => {
            logSystem('Stopping detection stream...');
            if (videoFeed) {
                videoFeed.src = '';
                videoFeed.alt = "Stream Stopped";
            }
        });
    }

    logSystem('Dashboard controls initialized.');
}

function logSystem(message) {
    const logContainer = document.getElementById('system-log');
    if (!logContainer) return;

    const entry = document.createElement('div');
    const time = new Date().toLocaleTimeString();
    entry.textContent = `[${time}] ${message}`;

    // Insert at top or bottom? Template has existing items at top. Let's append.
    logContainer.appendChild(entry);

    // Auto scroll to bottom
    logContainer.scrollTop = logContainer.scrollHeight;
}
