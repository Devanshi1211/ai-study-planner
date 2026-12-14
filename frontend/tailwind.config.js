/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{js,jsx,ts,tsx}"],
  theme: {
    extend: {
      fontFamily: {
        sans: ['"Plus Jakarta Sans"', "Inter", "system-ui", "sans-serif"],
      },
      colors: {
        brand: {
          bg: "#F7F8FC",
          purple: "#6344F5",
          violet: "#9333EA",
          emerald: "#10B981",
          orange: "#F59E0B",
          sky: "#38BDF8",
          pink: "#EC4899",
          cyan: "#06B6D4",
          lavender: "#F1EBFF",
          peach: "#FFF1E5",
          mint: "#E6F8F1",
          softblue: "#EAF4FF",
          softpink: "#FCEAF4",
          softyellow: "#FFF8DD",
          border: "#E2E8F0",
          ink: "#111827",
          muted: "#64748B",
        },
      },
    },
  },
  plugins: [],
};
