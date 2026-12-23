# J.A.R.V.I.S. Spatial HUD (Quest 3S Updated)

## No-Python Browser Use
Open `index.html` directly in your browser, or host it on an `https://` static host (GitHub Pages, Cloudflare Pages, Netlify Drop) for Meta Quest 3S permissions.

## Quest 3S Fixes Included
- Larger `56px` hex buttons, `44px` minimum action heights, `touch-action: manipulation`, and active tap states.
- Smooth Engineering Suite modal scrolling via `.modal-scroll-body` (`overscroll-behavior: contain`, `touch-action: pan-y`, no `clip-path` / `backdrop-filter` on the modal).
- `AR LIVE` performance guards that strip blur, pause reticle spin, and throttle UI/waveform redraws under `html.xr-active`.

## Optional Streamlit Wrapper
If you have Python installed:
```bash
pip install -r requirements.txt
streamlit run app.py
```
