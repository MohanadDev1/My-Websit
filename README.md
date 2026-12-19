# Mohanad Hani · مهند هاني

Bilingual web, mobile and UI design portfolio. Read about [Jadeed Market](jadeed-en.html) and the team’s Agile process for planning a Flutter and Dart app. Explore [Dalilak](https://dalilak-ye.vercel.app/), [EMT](https://github.com/MohanadDev1/EMT-Website) and [CoderaTube](https://github.com/MohanadDev1/CoderaTube).

## Local preview

Open `index.html` (Arabic) or `en.html` (English). For a local HTTP preview run:

```sh
python -m http.server 8000
```

Visit http://localhost:8000/ in your browser. The committed pages work on static hosting from the repository root without a build step.

## Edit and verify

Use Python 3.9 or newer. Change shared copy and markup in `build.py` and the Jadeed case study in `jadeed.py`, then regenerate and check all six pages:

```sh
python build.py
python verify.py
```

- `style.css` and `motion.css` define the RTL/LTR layouts, color themes and motion.
- `theme.js`, `script.js` and `motion.js` handle saved preferences, navigation, clipboard feedback and progressive animation. The pages remain readable without scripts.
- Test keyboard focus, mobile navigation, language switching, the PDF link and reduced motion before publishing.
- Original photography and logos belong to their owners. Cairo is served locally in Arabic and Latin. See [font license](assets/Cairo-OFL.txt).
