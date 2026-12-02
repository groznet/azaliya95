/* Tailwind (CDN) theme extension shared by every page */
tailwind.config = {
  theme: {
    extend: {
      fontFamily: {
        head: ['Montserrat', 'system-ui', 'sans-serif'],
        serif: ['"Cormorant Garamond"', 'Georgia', 'serif'],
        body: ['Inter', 'system-ui', 'sans-serif']
      },
      colors: {
        canopy: '#0e2418', forest: '#17382a', moss: '#3f5a37', olive: '#6b7a3f',
        sand: '#e8dcc3', linen: '#f6f0e3', gold: '#d9a441', amber: '#eab656'
      }
    }
  }
};
