/** @type {import('tailwindcss').Config} */
// Same tokens as themes/azaliya95/assets/js/tailwind-config.js (the template's CDN config), compiled ahead of time.
module.exports = {
  content: ['./themes/azaliya95/layouts/**/*.html', './themes/azaliya95/assets/js/**/*.js', './layouts/**/*.html', './content/**/*.md'],
  // Hero heights are passed to partials/hero.html as numbers, so list the generated classes here.
  safelist: ['min-h-[56svh]', 'min-h-[72svh]', 'min-h-[74svh]', 'min-h-[78svh]', 'min-h-[80svh]', 'min-h-[82svh]', 'min-h-[100svh]'],
  theme: {
    extend: {
      fontFamily: {
        head: ['Montserrat', 'system-ui', 'sans-serif'],
        serif: ['"Cormorant Garamond"', 'Georgia', 'serif'],
        body: ['Inter', 'system-ui', 'sans-serif'],
      },
      colors: {
        canopy: '#0e2418', forest: '#17382a', moss: '#3f5a37', olive: '#6b7a3f',
        sand: '#e8dcc3', linen: '#f6f0e3', gold: '#d9a441', amber: '#eab656',
      },
    },
  },
  plugins: [],
}
