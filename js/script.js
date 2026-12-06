const hamburger = document.querySelector(".hamburger");
const navLinks = document.querySelector(".nav-links");

hamburger.addEventListener("click", function () {
  navLinks.classList.toggle("active");
  if (navLinks.classList.contains("active") === true) {
    hamburger.setAttribute("aria-expanded", "true");
  } else {
    hamburger.setAttribute("aria-expanded", "false");
  }
});

navLinks.querySelectorAll("a").forEach(function (link) {
  link.addEventListener("click", function () {
    navLinks.classList.remove("active");
    hamburger.setAttribute("aria-expanded", "false");
  });
});
