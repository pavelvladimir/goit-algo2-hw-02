document.addEventListener("DOMContentLoaded", () => {
  const root = document.documentElement;
  const media = window.matchMedia("(prefers-color-scheme: dark)");

  const applyTheme = () => {
    try {
      const storedTheme = window.localStorage.getItem("theme");
      const theme = storedTheme === "light" || storedTheme === "dark"
        ? storedTheme
        : media.matches
          ? "dark"
          : "light";
      root.setAttribute("data-theme", theme);
    } catch (error) {
      root.setAttribute("data-theme", "light");
    }
  };

  applyTheme();
  if (typeof media.addEventListener === "function") {
    media.addEventListener("change", applyTheme);
  }
});
