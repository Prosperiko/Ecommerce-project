// Initialize Feather Icons
feather.replace();

// Mobile menu toggle
const menuToggle = document.querySelector(".menu-toggle");
const navLinks = document.querySelector(".nav-links");

menuToggle.addEventListener("click", () => {
  navLinks.classList.toggle("active");
  const icon = menuToggle.querySelector("i");
  if (navLinks.classList.contains("active")) {
    icon.classList.remove("bx-menu");
    icon.classList.add("bx-x");
  } else {
    icon.classList.remove("bx-x");
    icon.classList.add("bx-menu");
  }
});

// On document ready
document.addEventListener("DOMContentLoaded", function () {
  // Parallax effect for floating circles
  document.addEventListener("mousemove", function (e) {
    const x = (window.innerWidth - e.pageX * 0.02) / 100;
    const y = (window.innerHeight - e.pageY * 0.02) / 100;

    document.querySelector(
      ".circle-1"
    ).style.transform = `translate(${x}px, ${y}px)`;
    document.querySelector(
      ".circle-2"
    ).style.transform = `translate(${-x}px, ${-y}px)`;
  });

  // Navbar scroll effect
  window.addEventListener("scroll", function () {
    const navbar = document.getElementById("navbar");
    if (window.scrollY > 50) {
      navbar.classList.add("scrolled");
    } else {
      navbar.classList.remove("scrolled");
    }
  });

  // Initialize animations with anime.js
  anime({
    targets: [".hero-icon", ".hero-content"],
    translateY: 0,
    opacity: 1,
    duration: 1200,
    easing: "easeOutExpo",
  });

  anime({
    targets: ".hero-img",
    translateY: 0,
    opacity: 1,
    duration: 1400,
    delay: 300,
    easing: "easeOutExpo",
  });

  anime({
    targets: ".section-header",
    translateY: 0,
    opacity: 1,
    duration: 1000,
    delay: 200,
    easing: "easeOutExpo",
  });

  // Founder animations
  anime({
    targets: ".founder-card",
    translateY: 0,
    opacity: 1,
    delay: anime.stagger(200),
    duration: 1000,
    easing: "easeOutExpo",
  });

  // Contact form animation
  anime({
    targets: ".contact-container",
    translateY: 0,
    opacity: 1,
    delay: 300,
    duration: 1000,
    easing: "easeOutExpo",
  });

  // Product card animations with staggered delay
  anime({
    targets: ".product-card",
    translateY: 0,
    opacity: 1,
    delay: anime.stagger(200),
    duration: 1000,
    easing: "easeOutExpo",
  });

  // Newsletter content animation
  anime({
    targets: ".newsletter-content",
    translateY: 0,
    opacity: 1,
    delay: 400,
    duration: 1000,
    easing: "easeOutExpo",
  });

  // Floating animation
  function animateloop() {
    anime({
      targets: ".animated",
      translateY: [0, -20],
      easing: "easeInOutSine",
      direction: "alternate",
      loop: true,
      duration: 3000,
    });
  }
  animateloop();

  // Hover animations for glass cards
  const glassCards = document.querySelectorAll(".glass-card");
  glassCards.forEach((card) => {
    card.addEventListener("mouseenter", () => {
      anime({
        targets: card,
        scale: 1.03,
        boxShadow: "0 20px 50px rgba(0, 0, 0, 0.3)",
        duration: 500,
      });
    });

    card.addEventListener("mouseleave", () => {
      anime({
        targets: card,
        scale: 1,
        boxShadow: "0 8px 32px rgba(31, 38, 135, 0.2)",
        duration: 500,
      });
    });
  });
});
