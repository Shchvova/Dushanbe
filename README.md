# Dushanbe travel guide

A static website about Dushanbe, Tajikistan. GitHub Pages serves the `docs/` folder.

- `src/content.py`: all the words, facts and source links
- `src/photos.json`: photo sources, credits, licences and crops
- `src/style.css`, `src/timeline.js`: design and the scrolling timeline
- `src/grade.py`: the filters that match photos to the palette (needs Pillow and NumPy, plus the original photos)
- `src/ikat.py`: draws the ikat cloth patterns

After changing words or styles, run `python3 src/build.py` and commit `docs/`.

Photos keep their own licences. See `docs/credits.html`.
