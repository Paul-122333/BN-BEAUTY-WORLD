document.addEventListener("DOMContentLoaded", () => {
    // Mobile navigation
    const menuButton = document.querySelector(".menu-toggle");
    const nav = document.querySelector(".main-nav");

    if (menuButton && nav) {
        menuButton.addEventListener("click", () => {
            const isOpen = nav.classList.toggle("is-open");
            menuButton.setAttribute("aria-expanded", String(isOpen));
        });

        nav.querySelectorAll("a").forEach(link => {
            link.addEventListener("click", () => {
                nav.classList.remove("is-open");
                menuButton.setAttribute("aria-expanded", "false");
            });
        });
    }

    // Homepage carousel
    const carousel = document.getElementById("home-carousel");
    if (!carousel) return;

    const slides = Array.from(carousel.querySelectorAll(".hero-slide"));
    const dots = Array.from(carousel.querySelectorAll(".carousel-indicator"));
    const previousButton = carousel.querySelector(".previous");
    const nextButton = carousel.querySelector(".next");

    if (slides.length < 2) {
        console.info("BN Beauty World carousel: add at least two active slides in Django Admin.");
        return;
    }

    let currentSlide = Math.max(0, slides.findIndex(slide => slide.classList.contains("is-active")));
    let timerId = null;
    const interval = 5000;

    function showSlide(index) {
        currentSlide = (index + slides.length) % slides.length;

        slides.forEach((slide, slideIndex) => {
            const isActive = slideIndex === currentSlide;
            slide.classList.toggle("is-active", isActive);
            slide.setAttribute("aria-hidden", String(!isActive));
        });

        dots.forEach((dot, dotIndex) => {
            const isActive = dotIndex === currentSlide;
            dot.classList.toggle("is-active", isActive);
            dot.setAttribute("aria-current", isActive ? "true" : "false");
        });
    }

    function stopAutoSlide() {
        if (timerId !== null) {
            window.clearInterval(timerId);
            timerId = null;
        }
    }

    function startAutoSlide() {
        stopAutoSlide();
        if (!document.hidden) {
            timerId = window.setInterval(() => showSlide(currentSlide + 1), interval);
        }
    }

    nextButton?.addEventListener("click", () => {
        showSlide(currentSlide + 1);
        startAutoSlide();
    });

    previousButton?.addEventListener("click", () => {
        showSlide(currentSlide - 1);
        startAutoSlide();
    });

    dots.forEach((dot, index) => {
        dot.addEventListener("click", () => {
            showSlide(index);
            startAutoSlide();
        });
    });

    // Pause while a visitor is interacting with the carousel.
    carousel.addEventListener("mouseenter", stopAutoSlide);
    carousel.addEventListener("mouseleave", startAutoSlide);
    carousel.addEventListener("focusin", stopAutoSlide);
    carousel.addEventListener("focusout", event => {
        if (!carousel.contains(event.relatedTarget)) startAutoSlide();
    });

    document.addEventListener("visibilitychange", () => {
        if (document.hidden) stopAutoSlide();
        else startAutoSlide();
    });

    showSlide(currentSlide);
    startAutoSlide();
});
