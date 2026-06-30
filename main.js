const hamburger = document.getElementById('hamburger');
const nav = document.getElementById('nav');
const navOverlay = document.getElementById('navOverlay');
const MOBILE_BREAKPOINT = 992;

function openMenu() {
    nav.classList.add('open');
    hamburger.classList.add('active');
    navOverlay.classList.add('active');
    hamburger.setAttribute('aria-expanded', 'true');
    hamburger.setAttribute('aria-label', '메뉴 닫기');
    navOverlay.setAttribute('aria-hidden', 'false');
    document.body.classList.add('menu-open');
}

function closeMenu() {
    nav.classList.remove('open');
    hamburger.classList.remove('active');
    navOverlay.classList.remove('active');
    hamburger.setAttribute('aria-expanded', 'false');
    hamburger.setAttribute('aria-label', '메뉴 열기');
    navOverlay.setAttribute('aria-hidden', 'true');
    document.body.classList.remove('menu-open');
}

function toggleMenu() {
    if (nav.classList.contains('open')) {
        closeMenu();
    } else {
        openMenu();
    }
}

hamburger.addEventListener('click', toggleMenu);
navOverlay.addEventListener('click', closeMenu);

nav.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', closeMenu);
});

document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') closeMenu();
});

window.addEventListener('resize', () => {
    if (window.innerWidth > MOBILE_BREAKPOINT) closeMenu();
});

// Testimonial carousel
const track = document.getElementById('testimonialTrack');
const dots = document.querySelectorAll('#testimonialDots .dot');
let currentSlide = 0;
const totalSlides = dots.length;

function goToSlide(index) {
    currentSlide = index;
    track.style.transform = `translateX(-${index * 100}%)`;
    dots.forEach((dot, i) => dot.classList.toggle('active', i === index));
}

dots.forEach((dot, i) => {
    dot.addEventListener('click', () => goToSlide(i));
});

setInterval(() => {
    goToSlide((currentSlide + 1) % totalSlides);
}, 5000);

let touchStartX = 0;

track.addEventListener('touchstart', (e) => {
    touchStartX = e.changedTouches[0].screenX;
}, { passive: true });

track.addEventListener('touchend', (e) => {
    const diff = touchStartX - e.changedTouches[0].screenX;
    if (Math.abs(diff) < 50) return;
    if (diff > 0 && currentSlide < totalSlides - 1) {
        goToSlide(currentSlide + 1);
    } else if (diff < 0 && currentSlide > 0) {
        goToSlide(currentSlide - 1);
    }
}, { passive: true });
