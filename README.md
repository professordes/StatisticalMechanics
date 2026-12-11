# Computational Statistical Mechanics — JupyterLite

## Deploy
1. Create a public GitHub repository named StatisticalMechanics, with a README and default branch main.
2. Extract this ZIP. Upload the contents of this folder (not the folder itself) to the repository root. Ensure `.github/workflows/deploy.yml` is present; hidden folders may be omitted by browser upload. If missing, use Add file > Create new file and enter that exact path, then paste the workflow from the archive.
3. Settings > Pages > Build and deployment > Source > GitHub Actions.
4. Actions > Build and deploy JupyterLite > Run workflow > main. Wait for both jobs to succeed.
5. Open https://USERNAME.github.io/StatisticalMechanics/ and test Browser_Check before running the simulations.

## Google Sites
Insert > Embed > By URL, paste the Pages URL, or add a button linking to it. Direct notebook URL: https://USERNAME.github.io/StatisticalMechanics/notebooks/index.html?path=TASEP_Simulator.ipynb . A separate-tab button is recommended on phones or if embedded storage is blocked.

## Add notebooks
Upload .ipynb files into contents/; commits to main trigger a rebuild. Add a card in landing.html if desired. For browser notebooks use the Python (Pyodide) kernel and piplite.install for additional compatible packages. No arbitrary native binaries, subprocesses or FFmpeg.

## Local build (optional)
Use Python 3.12 in a virtual environment:
```
python -m pip install -r requirements.txt
jupyter lite build --contents contents --output-dir dist
cp landing.html dist/index.html
python -m http.server 8000 --directory dist
```
Open http://localhost:8000/.

## Validation and limitations
Five existing simulation notebooks were retained, with a browser package setup cell and Pyodide kernel metadata added. Code syntax and notebook format were checked; the GitHub deployment and WebAssembly execution have not been tested. The animation notebooks may be slow on mobile. The browser check provides a simple first test. The pinned version ranges target the JupyterLite 0.6 generation; if dependency resolution fails consult https://jupyterlite.readthedocs.io/ .
