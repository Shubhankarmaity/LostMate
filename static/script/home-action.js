// ============== THEME SWITCHER ==============
const themeSwitcher = document.getElementById('theme-switcher');
const THEME_KEY = 'site_theme';

function setTheme(themeName) {
    document.body.className = '';
    if (themeName && themeName !== 'default')
        document.body.classList.add(`theme-${themeName}`);
    localStorage.setItem(THEME_KEY, themeName);
}
if (themeSwitcher) {
    themeSwitcher.addEventListener('change', e => setTheme(e.target.value));
    // Restore user selection on page load:
    (function() {
        let t = localStorage.getItem(THEME_KEY) || 'default';
        themeSwitcher.value = t;
        setTheme(t);
    })();
}

// ============== SLIDER LOGIC ==============
let current = 0;
const slides = document.querySelectorAll('.slide');
const dots = document.querySelectorAll('.dot');
function showSlide(idx) {
    if(!slides.length) return;
    slides.forEach((img,i) => {
        img.classList.toggle('active', i===idx);
        if (dots[i]) dots[i].classList.toggle('active', i===idx);
    });
    current = idx;
}
function nextSlide() {
    if(!slides.length) return;
    showSlide((current+1)%slides.length);
}
if(slides.length) {
    setInterval(nextSlide, 4000); // Change slide every 4 sec
    dots.forEach((dot, i) => dot.onclick = () => showSlide(i));
}

// ============== EXPLORE BUTTON LOGIC ==============
// (Replace isLoggedIn with your actual login check)
function isLoggedIn() {
    // Example: check a cookie/local/session value
    // return !!localStorage.getItem('user_session');
    // For now, always false (must login/signup)
    return false;
}
const exploreBtn = document.getElementById('explore-btn');
if(exploreBtn) {
    exploreBtn.onclick = function() {
        if (!isLoggedIn()) {
            alert('Please login or signup to explore lost items!');
            window.location.href = 'login.html';
        } else {
            window.location.href = 'explore.html';
        }
    };
}
