// -------- Modal Open/Close Functions --------
function openModal(modalId) {
    document.getElementById(modalId).style.display = "flex";
    document.body.style.overflow = "hidden";
}
function closeModal(modalId) {
    document.getElementById(modalId).style.display = "none";
    document.body.style.overflow = "";
}

// -------- Modal Open Button Events --------
document.getElementById("lost-btn").onclick = function() {
    openModal("lost-modal");
};
document.getElementById("found-btn").onclick = function() {
    openModal("found-modal");
};

// -------- Modal Close on Backdrop Click --------
document.querySelectorAll(".modal-backdrop").forEach(function(backdrop) {
    backdrop.addEventListener("mousedown", function(e) {
        if (e.target === backdrop) {
            closeModal(backdrop.id);
        }
    });
});

// -------- Modal Close on Escape Key --------
window.addEventListener("keydown", function(e) {
    if (e.key === "Escape") {
        document.querySelectorAll(".modal-backdrop").forEach(function(backdrop){
            if (backdrop.style.display === "flex") {
                closeModal(backdrop.id);
            }
        });
    }
});

// -------- No PreventDefault on Form Submit --------
// Forms in modals will submit to Flask backend as normal HTML POST.
// No JS block is required—do NOT use preventDefault here.
// If you want AJAX submission in the future, ask for updated code.

