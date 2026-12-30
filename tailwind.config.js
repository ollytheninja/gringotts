/** @type {import('tailwindcss').Config} */
module.exports = {
    content: [
        "./templates/*.html",
        "./templates/*/*.html",
        "./*/templates/*/*.html",
        "./*/templates/*.html",
    ],
    theme: {
        extend: {
            // fontFamily: {
            //     bebas: ['"Bebas Neue"', 'Sans-serif']
            // },
            colors: {
                primary: {
                    // '50': '#fff0f9',
                    // '100': '#ffe3f6',
                    // '200': '#ffc6ec',
                    // '300': '#ff98db',
                    // '400': '#ff58c1',
                    // '500': '#ff27a5',
                    // '600': '#ff0080', // key
                    // '700': '#df0064',
                    // '800': '#b80053',
                    // '900': '#980348',
                    // '950': '#5f0026',

                    '50': "#FFE5F2",
                    '100': "#FFCCE6",
                    '200': "#FF99CC",
                    '300': "#FF66B3",
                    '400': "#FF3399",
                    '500': "#FF0080",
                    '600': "#CC0066",
                    '700': "#99004D",
                    '800': "#660033",
                    '900': "#33001A",
                    '950': "#19000D"
                },
            }
        }
    },
    plugins: [],
}

