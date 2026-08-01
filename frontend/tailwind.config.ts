import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{ts,tsx}",
    "./components/**/*.{ts,tsx}",
    "./lib/**/*.{ts,tsx}",
    "./services/**/*.{ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        atlas: {
          50: "#eef7ff",
          100: "#d9ebff",
          200: "#b8dcff",
          300: "#83c6ff",
          400: "#49a7ff",
          500: "#1f84ff",
          600: "#0d63e6",
          700: "#0c4eb8",
          800: "#103f92",
          900: "#123578"
        }
      },
      boxShadow: {
        glow: "0 0 0 1px rgba(31, 132, 255, 0.15), 0 12px 40px rgba(15, 23, 42, 0.12)"
      }
    }
  },
  plugins: []
};

export default config;
