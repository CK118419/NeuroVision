# NeuroVision 2.0 — EE5130 exhibition

Static website built on the supplied Neuro-Vision-MNIST repository. The original ONNX models, HOG implementation, reference inputs, research notebooks and saved results are preserved. The original project's README is `ORIGINAL_README.md`. Original Gradio CNN plots are under `assets/original-cnn/`, with separate provenance. No retraining or new performance metrics are claimed.

## Preview on Windows
1. Extract this ZIP to a folder. Install Python 3 if needed.
2. Double-click `START_WINDOWS.bat` or open a terminal in this folder and run `py -m http.server 8000 --bind 127.0.0.1` (macOS/Linux: `python3 -m http.server 8000 --bind 127.0.0.1`).
3. Open http://localhost:8000. Do not open index.html with file:// because JSON/model fetches may fail. Online preview loads the pinned ONNX runtime from jsDelivr.

## Deploy to GitHub Pages
Create a new repository (recommended for testing) or a new branch/backup of the existing repository. Upload the **contents** of this directory, not a nested parent directory, preserving all paths and `.nojekyll`. For the large models, use Git from your computer rather than the browser upload. From a new repository, `git init`, `git add .`, `git commit -m "NeuroVision 2.0"`, `git branch -M main`, `git remote add origin YOUR_REPOSITORY_URL`, `git push -u origin main`. Set Settings → Pages → Deploy from a branch → main / (root). Visit the URL GitHub provides. No Colab required. GitHub credentials and repository access are not included.

## Offline exhibition preparation (requires one internet-connected setup)
Run `py tools/prepare_offline.py` (or `python3 tools/prepare_offline.py`). It fetches ONNX Runtime Web 1.22.0 assets into `vendor/`. Then launch the local HTTP server above. Disconnect internet and test all selected models before exhibition. The delivered archive does **not** include the runtime files because network downloads were blocked in the development environment. Do not commit vendor files to the online repo unless checked against GitHub file limits. The page prefers local runtime if available. Fonts fall back to installed system fonts; no external fonts are required.

## Scientific provenance
- Classification: 10,000 independent MNIST test samples; macro precision/recall/F1. LR-HOG reconstructed; see source CSV and notebooks. Five browser classifiers packaged; k-NN research only. Eight reference labels verified in browser before enabling each model; HOG reference feature check across 128 samples. Probabilities displayed only if valid output shape and values; models may expose no probability chart. Browser timing excludes loading/reference checks and is not a batch research timing.
- Clustering: independent 3,000-image fits on validation/test splits; frozen train-fitted k-Means is a separate protocol. Only KM-14 supports live assignment. The 2D maps are **new descriptive PCA projections of raw sprite pixels**, fitted separately to each displayed split, with original saved assignments overlaid. This common display is not the original PCA-50 or HOG space and should not be used to measure clustering quality or tune parameters. Regenerate with `python tools/generate_projections.py` (requires numpy, Pillow, scikit-learn).
- Original Gradio CNN error images and training history are not attributed to CNN-03. See `assets/original-cnn/cnn_learning_source.txt` and the original records.
- Original project attribution in `ORIGINAL_README.md` is unchanged; institutional affiliation removed from the new footer pending team confirmation.

## Acceptance checklist
- Confirm that the reference feature check succeeds, then predict several real MNIST samples with CNN/MLP/LR/SVM/RF; verify loading and error handling. Test drawn and uploaded white-on-black and black-on-white digits. Try touch on mobile.
- Compare multiple models; inspect probability charts and agreement. Confirm confusion matrices and original CNN graphics.
- Assign a sample with KM-14 and inspect the matching frozen cluster. Switch all test/validation configurations, color mode, zoom, cluster galleries and parameter filters.
- Check charts, notebook downloads, narrow layouts and offline mode. Browser inference must be verified on the actual exhibition machine before relying on the demo.
