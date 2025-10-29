// ----- Section Switcher -----
const claimedBtn = document.getElementById('show-claimed-btn');
const unclaimedBtn = document.getElementById('show-unclaimed-btn');
const lostReportBtn = document.getElementById('show-lost-report-btn');
const claimedList = document.getElementById('claimed-list');
const unclaimedList = document.getElementById('unclaimed-list');
const lostReports = document.getElementById('lost-reports');

// Show/hide sections
function showSection(section) {
    claimedList.style.display     = section === 'claimed' ? 'block' : 'none';
    unclaimedList.style.display   = section === 'unclaimed' ? 'block' : 'none';
    lostReports.style.display     = section === 'lost' ? 'block' : 'none';

    claimedBtn.classList.toggle('active', section==='claimed');
    unclaimedBtn.classList.toggle('active', section==='unclaimed');
    lostReportBtn.classList.toggle('active', section==='lost');
}
claimedBtn.onclick = () => showSection('claimed');
unclaimedBtn.onclick = () => showSection('unclaimed');
lostReportBtn.onclick = () => showSection('lost');
// Default show claimed section
showSection('claimed');

// ----- Claim Modal Open -----
document.querySelectorAll('.admin-item-list').forEach(list => {
    list.addEventListener('click', function(e) {
        if (e.target.classList.contains('claim-btn') && !e.target.disabled) {
            openModal('claim-modal');
            document.getElementById('claim-modal').dataset.itemid =
                e.target.closest('.admin-item-card').dataset.itemid;
        }
    });
});

// ----- Delete Item Logic -----
document.querySelectorAll('.admin-item-list').forEach(list => {
    list.addEventListener('click', function(e) {
        if (e.target.classList.contains('delete-btn')) {
            if (confirm("Are you sure you want to delete this item and its report?")) {
                let card = e.target.closest('.admin-item-card');
                card.parentNode.removeChild(card);
                // In production: Call backend API with card.dataset.itemid to delete
            }
        }
    });
});

// ----- Modal UX Logic -----
function openModal(modalId) {
    document.getElementById(modalId).style.display = "flex";
    document.body.style.overflow = "hidden";
}
function closeModal(modalId) {
    document.getElementById(modalId).style.display = "none";
    document.body.style.overflow = "";
}
document.querySelectorAll(".modal-backdrop").forEach(backdrop => {
    backdrop.addEventListener("mousedown", function(e) {
        if (e.target === backdrop) closeModal(backdrop.id);
    });
});
window.addEventListener("keydown", function(e) {
    if (e.key === "Escape") {
        document.querySelectorAll(".modal-backdrop").forEach(backdrop => {
            if (backdrop.style.display === "flex") closeModal(backdrop.id);
        });
    }
});

// ----- Claim Modal Submit Demo -----
document.querySelectorAll('.modal-box form').forEach(form => {
    form.onsubmit = function(e){
        e.preventDefault();
        alert('Claim submitted! (Backend connect karna hoga)');
        closeModal(form.closest('.modal-backdrop').id);
        form.reset();
    };
});
// ============== show in list ==============
// // (This part is just for demo, remove in production)
// document.querySelectorAll('.admin-item-list').forEach(list => {
//     list.addEventListener('click', function(e) {
//         if (e.target.classList.contains('claim-btn') && !e.target.disabled) {
//             openModal('claim-modal');
//             document.getElementById('claim-modal').dataset.itemid =
//                 e.target.closest('.admin-item-card').dataset.itemid;
//         }
//     });
// });