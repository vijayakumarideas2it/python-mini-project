
const accessToken = localStorage.getItem("access_token");

const auctionList = document.getElementById("auctionList");
const loadingMessage = document.getElementById("loadingMessage");
const errorMessage = document.getElementById("errorMessage");
const userInfo = document.getElementById("userInfo");

// Check authentication
if (!accessToken) {
    window.location.href = "login.html";
}

// Common API headers
function getHeaders() {
    return {
        "Authorization": `Bearer ${accessToken}`,
        "Content-Type": "application/json"
    };
}

// Load logged-in user
async function loadUser() {
    const response = await fetch(`${API_BASE_URL}/accounts/my-profile/`, {
        method: "GET",
        headers: getHeaders()
    });

    if (!response.ok) {
        throw new Error("Unable to load user information");
    }

    const user = await response.json();

    userInfo.textContent = `${user.username} (${user.role})`;
}

// Load auctions
async function loadAuctions() {
    const response = await fetch(`${API_BASE_URL}/auctions/`, {
        method: "GET",
        headers: getHeaders()
    });

    if (!response.ok) {
        throw new Error("Unable to load auctions");
    }

    const data = await response.json();

    // Support both normal list and DRF paginated response
    const auctions = Array.isArray(data) ? data : data.results;

    if (!Array.isArray(auctions)) {
        throw new Error("Unexpected auction API response");
    }

    auctionList.replaceChildren();

    if (auctions.length === 0) {
        auctionList.textContent = "No auctions available.";
        return;
    }

    auctions.forEach(auction => {
        createAuctionCard(auction);
    });
}

// Create auction card
function createAuctionCard(auction) {
    const column = document.createElement("div");
    column.className = "col-md-6 col-lg-4";

    const card = document.createElement("div");
    card.className = "card shadow-sm h-100";

    const cardBody = document.createElement("div");
    cardBody.className = "card-body";

    const title = document.createElement("h5");
    title.className = "card-title";
    title.textContent = auction.title;

    const description = document.createElement("p");
    description.className = "card-text text-muted";
    description.textContent = auction.description || "No description available.";

    const startingPrice = document.createElement("p");
    startingPrice.textContent = `Starting Price: ${auction.starting_price}`;

    const currentPrice = document.createElement("p");
    currentPrice.textContent = `Current Price: ${auction.current_price}`;

    const status = document.createElement("span");
    status.className = "badge bg-primary";
    status.textContent = auction.status;

    const button = document.createElement("a");
    button.className = "btn btn-dark w-100 mt-3";
    button.textContent = "View Auction";
    button.href = `auction.html?id=${encodeURIComponent(auction.id)}`;

    cardBody.append(
        title,
        description,
        startingPrice,
        currentPrice,
        status,
        button
    );

    card.appendChild(cardBody);
    column.appendChild(card);

    auctionList.appendChild(column);
}

// Logout
document.getElementById("logoutButton").addEventListener("click", function () {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");

    window.location.href = "login.html";
});

// Initialize dashboard
async function initializeDashboard() {
    try {
        await loadUser();
        await loadAuctions();

    } catch (error) {
        errorMessage.textContent = error.message;
        errorMessage.classList.remove("d-none");

        // Access token may have expired or become invalid
        if (error.message.includes("user information")) {
            localStorage.removeItem("access_token");
            localStorage.removeItem("refresh_token");
            window.location.href = "login.html";
        }

    } finally {
        loadingMessage.classList.add("d-none");
    }
}

if (accessToken) {
    initializeDashboard();
}
