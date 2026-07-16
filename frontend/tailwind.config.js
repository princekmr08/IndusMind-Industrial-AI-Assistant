/** @type {import('tailwindcss').Config} */
export default {

  content:[
    "./index.html",
    "./src/**/*.{js,jsx}",
  ],

  theme:{

    extend:{

      colors:{

        primary:"#22d3ee",
        background:"#020617",
        card:"#0f172a",

      },

      borderRadius:{

        xl2:"20px",

      },

    },

  },

  plugins:[
    require("@tailwindcss/typography"),
  ],

}
