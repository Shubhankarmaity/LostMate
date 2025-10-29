// ------------------- MODAL OPEN/CLOSE LOGIC -------------------

// Modal open
function openModal(modalId) {
    document.getElementById(modalId).style.display = "flex";
    document.body.style.overflow = "hidden";
}

// Modal close
function closeModal(modalId) {
    document.getElementById(modalId).style.display = "none";
    document.body.style.overflow = "";
}

// Backdrop click pe close
document.querySelectorAll(".modal-backdrop").forEach(function (backdrop) {
    backdrop.addEventListener("mousedown", function (e) {
        if (e.target === backdrop) closeModal(backdrop.id);
    });
});

// Escape key to close
window.addEventListener("keydown", function (e) {
    if (e.key === "Escape") {
        document.querySelectorAll(".modal-backdrop").forEach(function (backdrop) {
            if (backdrop.style.display === "flex") closeModal(backdrop.id);
        });
    }
});


// ------------------- CLAIM BUTTON LOGIC -------------------

// Sahi: Every Claim btn sets modal form action and item_id
document.querySelectorAll('.explore-claim-btn').forEach(function (btn) {
    btn.addEventListener('click', function () {
        var itemId = btn.getAttribute('data-itemid');
        // Form action set karo Flask route pe
        var claimForm = document.getElementById('claim-form');
        claimForm.action = '/claim/' + itemId;
        document.getElementById('modal-item-id').value = itemId;
        openModal('claim-modal');
    });
});

// ------------------- FORM SUBMIT LOGIC -------------------
// Do NOT preventDefault. Let form submit to Flask backend.


// ------------------- SEARCH & FILTER FUNCTIONALITY -------------------

// Main filtering function
function filterExploreItems() {
    const searchVal = document.getElementById('search-input').value.toLowerCase();
    const typeVal = document.getElementById('filter-type').value;
    const statusVal = document.getElementById('filter-status').value;

    document.querySelectorAll('.explore-card').forEach(function (card) {
        const matchName = card.querySelector('.explore-name').textContent.toLowerCase().includes(searchVal);
        const matchType = !typeVal || card.dataset.type === typeVal;
        const matchStatus = !statusVal || card.dataset.status === statusVal;
        card.style.display = (matchName && matchType && matchStatus) ? '' : 'none';
    });
}

// Search/filter events
document.getElementById('search-input').addEventListener('input', filterExploreItems);
document.getElementById('search-btn').addEventListener('click', filterExploreItems);
document.getElementById('filter-type').addEventListener('change', filterExploreItems);
document.getElementById('filter-status').addEventListener('change', filterExploreItems);
