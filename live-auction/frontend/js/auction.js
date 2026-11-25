
const accessToken = localStorage.getItem("access_token");

const params = new URLSearchParams(window.location.search);
const auctionId = params.get("id");

let socket = null;
let currentPrice = 0;

const connectionStatus = document.getElementById("connectionStatus");
const errorMessage = document.getElementById("errorMessage");
const bidMessage = document.getElementById("bidMessage");
const bidButton = document.getElementById("bidButton");
const bidHistory = document.getElementById("bidHistory");

if (!accessToken) {
    window.location.href = "login.html";
}

if (!auctionId || !/^\d+$/.test(auctionId)) {
    showError("Invalid auction ID.");
    throw new Error("Invalid auction ID");
}

// Common API headers
function getHeaders() {
    return {
        "Authorization": `Bearer ${accessToken}`,
        "Content-Type": "application/json"
    };
}

// Display errors
function showError(message) {
    errorMessage.textContent = message;
    errorMessage.classList.remove("d-none");
}

// Format price
function formatPrice(amount) {
    return Number(amount).toFixed(2);
}

// Format date
function formatDate(dateString) {
    return new Date(dateString).toLocaleString();
}

// Load auction details using REST API
async function loadAuction() {

    const response = await fetch(
        `${API_BASE_URL}/auctions/${auctionId}/`,
        {
            headers: getHeaders()
        }
    );

    if (!response.ok) {
        throw new Error("Unable to load auction details");
    }

    const auction = await response.json();

    document.getElementById("auctionTitle").textContent =
        auction.title;

    document.getElementById("auctionDescription").textContent =
        auction.description || "No description available.";

    document.getElementById("startingPrice").textContent =
        formatPrice(auction.starting_price);

    document.getElementById("auctionStatus").textContent =
        auction.status;

    currentPrice = Number(auction.current_price);

    updateCurrentPrice();

    document.getElementById("startTime").textContent =
        formatDate(auction.start_time);

    document.getElementById("endTime").textContent =
        formatDate(auction.end_time);
    
    return auction;
}

// Update current price
function updateCurrentPrice() {

    document.getElementById("currentPrice").textContent =
        formatPrice(currentPrice);
}

// Load existing bid history using REST API
async function loadBidHistory() {

    const response = await fetch(
        `${API_BASE_URL}/bids/auctions/${auctionId}/history/`,
        {
            headers: getHeaders()
        }
    );

    if (!response.ok) {
        throw new Error("Unable to load bid history");
    }

    const data = await response.json();

    const bids = Array.isArray(data) ? data : data.results;

    if (!Array.isArray(bids)) {
        throw new Error("Unexpected bid history response");
    }

    bidHistory.replaceChildren();

    if (bids.length === 0) {
        showEmptyHistory();
        return;
    }

    bids.forEach(bid => {
        addBidToHistory(bid, false);
    });
}

// Show empty bid history
function showEmptyHistory() {

    bidHistory.replaceChildren();

    const row = document.createElement("tr");
    const cell = document.createElement("td");

    cell.colSpan = 3;
    cell.className = "text-muted";
    cell.textContent = "No bids placed yet.";

    row.appendChild(cell);
    bidHistory.appendChild(row);
}

// Add a bid to the history table
function addBidToHistory(bid, prepend = true) {

    // Remove empty history message if present
    if (bidHistory.children.length === 1 &&
        bidHistory.textContent.includes("No bids placed yet.")) {
        bidHistory.replaceChildren();
    }

    const row = document.createElement("tr");

    const usernameCell = document.createElement("td");
    usernameCell.textContent = bid.username;

    const amountCell = document.createElement("td");
    amountCell.textContent = formatPrice(bid.bid_amount);

    const timeCell = document.createElement("td");
    timeCell.textContent = formatDate(bid.created_at);

    row.append(usernameCell, amountCell, timeCell);

    if (prepend) {
        bidHistory.prepend(row);
    } else {
        bidHistory.appendChild(row);
    }
}

// Connect to Django WebSocket
function connectWebSocket() {

    const wsUrl =
        `${WS_BASE_URL}/auctions/${auctionId}/?token=${encodeURIComponent(accessToken)}`;

    socket = new WebSocket(wsUrl);

    socket.onopen = function () {

        connectionStatus.textContent = "Connected";
        connectionStatus.className = "badge bg-success";

        bidButton.disabled = document.getElementById("biddingSection").style.display === "none";

        console.log("Connected to auction WebSocket");
    };

    socket.onmessage = function (event) {

        const data = JSON.parse(event.data);

        console.log("WebSocket message:", data);

        if (data.type === "bid_placed") {

            const bid = data.bid;

            currentPrice = Number(bid.bid_amount);

            updateCurrentPrice();

            addBidToHistory(bid, true);

            bidMessage.textContent =
                `${bid.username} placed a bid of ${formatPrice(bid.bid_amount)}`;

            bidMessage.className = "text-success mt-3";

        } else if (data.type === "error") {

            bidMessage.textContent = data.message || "Unable to place bid.";
            bidMessage.className = "text-danger mt-3";

        }

    };

    socket.onclose = function () {

        connectionStatus.textContent = "Disconnected";
        connectionStatus.className = "badge bg-danger";

        bidButton.disabled = true;

        console.log("Auction WebSocket disconnected");
    };

    socket.onerror = function (error) {

        console.error("WebSocket error:", error);

    };
}

// Submit bid through WebSocket
document.getElementById("bidForm").addEventListener(
    "submit",
    function (event) {

        event.preventDefault();

        const amount = document.getElementById("bidAmount").value;

        if (!socket || socket.readyState !== WebSocket.OPEN) {
            bidMessage.textContent = "WebSocket is not connected.";
            bidMessage.className = "text-danger mt-3";
            return;
        }

        const bidAmount = Number(amount);

        if (!Number.isFinite(bidAmount) || bidAmount <= 0) {
            bidMessage.textContent = "Enter a valid bid amount.";
            bidMessage.className = "text-danger mt-3";
            return;
        }


        socket.send(JSON.stringify({
            action: "place_bid",
            bid_amount: bidAmount
        }));

        bidMessage.textContent = "Submitting your bid...";
        bidMessage.className = "text-muted mt-3";

        document.getElementById("bidAmount").value = "";
    }
);

async function initializeAuction() {

    try {

        const user = await loadUser();

        const auction = await loadAuction();

        updateBiddingVisibility(auction, user);

        await loadBidHistory();

        connectWebSocket();

    } catch (error) {

        showError(error.message);

        console.error(error);

    }

}

function updateBiddingVisibility(auction, user) {

    const biddingSection =
        document.getElementById("biddingSection");

    const canBid =
        auction.status === "LIVE" &&
        user.role === "BIDDER";

    biddingSection.style.display =
        canBid ? "block" : "none";
}

async function loadUser() {

    const response = await fetch(
        `${API_BASE_URL}/accounts/my-profile/`,
        {
            headers: getHeaders()
        }
    );

    if (!response.ok) {
        throw new Error("Unable to load user information");
    }

    return await response.json();
}

initializeAuction();
