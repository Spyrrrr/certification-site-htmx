/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./frontend/**/*.py", "./backend/**/*.py", "./*.py"],
  theme: {
    extend: {},
  },
  plugins: [require("daisyui")],
  daisyui: {
    themes: ["corporate"],
  },
};
