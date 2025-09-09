document.addEventListener("DOMContentLoaded", function () {
  // Tab switching functionality
  const loginTab = document.querySelector(".login-tab");
  const signupTab = document.querySelector(".signup-tab");
  const tabSlider = document.querySelector(".tab-slider");
  const loginForm = document.querySelector(".login-form");
  const signupForm = document.querySelector(".signup-form");
  const goToSignup = document.getElementById("go-to-signup");
  const goToLogin = document.getElementById("go-to-login");

  // Function to switch to login
  function switchToLogin() {
    loginTab.classList.add("active");
    signupTab.classList.remove("active");
    tabSlider.style.transform = "translateX(0)";
    loginForm.classList.add("active");
    signupForm.classList.remove("active");
  }

  // Function to switch to signup
  function switchToSignup() {
    signupTab.classList.add("active");
    loginTab.classList.remove("active");
    tabSlider.style.transform = "translateX(100%)";
    signupForm.classList.add("active");
    loginForm.classList.remove("active");
  }

  // Event listeners for tabs
  loginTab.addEventListener("click", switchToLogin);
  signupTab.addEventListener("click", switchToSignup);
  goToSignup.addEventListener("click", function (e) {
    e.preventDefault();
    switchToSignup();
  });
  goToLogin.addEventListener("click", function (e) {
    e.preventDefault();
    switchToLogin();
  });

  // Password visibility toggle
  const togglePasswordButtons = document.querySelectorAll(".toggle-password");
  togglePasswordButtons.forEach((button) => {
    button.addEventListener("click", function () {
      const targetId = this.getAttribute("data-target");
      const passwordInput = document.getElementById(targetId);

      if (passwordInput.type === "password") {
        passwordInput.type = "text";
        this.classList.remove("fa-eye");
        this.classList.add("fa-eye-slash");
      } else {
        passwordInput.type = "password";
        this.classList.remove("fa-eye-slash");
        this.classList.add("fa-eye");
      }
    });
  });
});
