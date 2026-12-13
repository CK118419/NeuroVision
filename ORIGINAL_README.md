# Neuro Vision — MNIST Machine Learning Lab

**Team Neuro Vision · University of Ruhuna · EE5130**

Comparative Study of Supervised Classification and Unsupervised Clustering Techniques Using the MNIST Dataset.

[Exhibition website (after deployment)](https://piyuminipunika.github.io/Neuro-Vision-MNIST/) · [GitHub repository](https://github.com/piyuminipunika/Neuro-Vision-MNIST)

## Research overview

MNIST: 70,000 grayscale digit images; 50,000 training, 10,000 validation, 10,000 test. Six supervised algorithms (LR, k-NN, RF, SVM, MLP, CNN) and three clustering algorithms (K-Means, Hierarchical, GMM). Raw, PCA and HOG features are compared. CNN-03 achieved 99.11% test accuracy. HOG + Ward achieved ARI 0.68630 and NMI 0.78712 on a 3,000-image transductive test subset. Frozen HOG K-Means is used for live cluster assignment.

## Research notebooks

| Notebook | Purpose | Output availability | Colab |
|---|---|---|---|
| [01_Data_Preparation.ipynb](notebooks/01_Data_Preparation.ipynb) | Dataset preparation and feature extraction | Saved outputs included | [Open in Colab](https://colab.research.google.com/github/piyuminipunika/Neuro-Vision-MNIST/blob/main/notebooks/01_Data_Preparation.ipynb) |
| [02_Supervised_ML.ipynb](notebooks/02_Supervised_ML.ipynb) | Classical supervised learning experiments | Saved outputs included | [Open in Colab](https://colab.research.google.com/github/piyuminipunika/Neuro-Vision-MNIST/blob/main/notebooks/02_Supervised_ML.ipynb) |
| [03_Deep_Learning.ipynb](notebooks/03_Deep_Learning.ipynb) | MLP and CNN experiments | Saved outputs included | [Open in Colab](https://colab.research.google.com/github/piyuminipunika/Neuro-Vision-MNIST/blob/main/notebooks/03_Deep_Learning.ipynb) |
| [04_Unsupervised_Learning.ipynb](notebooks/04_Unsupervised_Learning.ipynb) | K-Means and feature-space analysis | Saved outputs included | [Open in Colab](https://colab.research.google.com/github/piyuminipunika/Neuro-Vision-MNIST/blob/main/notebooks/04_Unsupervised_Learning.ipynb) |
| [04_Unsupervised_Learning_Continuation.ipynb](notebooks/04_Unsupervised_Learning_Continuation.ipynb) | Hierarchical clustering, GMM and final comparison | Code only; see exported results | [Open in Colab](https://colab.research.google.com/github/piyuminipunika/Neuro-Vision-MNIST/blob/main/notebooks/04_Unsupervised_Learning_Continuation.ipynb) |
| [05_Supervised_Test_Evaluation.ipynb](notebooks/05_Supervised_Test_Evaluation.ipynb) | Independent supervised test evaluation | Saved outputs included | [Open in Colab](https://colab.research.google.com/github/piyuminipunika/Neuro-Vision-MNIST/blob/main/notebooks/05_Supervised_Test_Evaluation.ipynb) |
| [06_Browser_Model_Export.ipynb](notebooks/06_Browser_Model_Export.ipynb) | ONNX export and reference verification | Code only; see exported results | [Open in Colab](https://colab.research.google.com/github/piyuminipunika/Neuro-Vision-MNIST/blob/main/notebooks/06_Browser_Model_Export.ipynb) |

Run the project notebooks in numerical order, with the unsupervised continuation after 04. They expect the original Google Drive project directory and saved intermediate features/checkpoints. The full dataset and original training checkpoints are not bundled; browser ONNX files are not substitutes for those checkpoints. See notebook setup cells for paths. `requirements.txt` lists Python dependencies, not a fully locked environment. The supervised evaluation notebook uses the previously supplied executed copy with identical cell sources.

## Repository contents

- `notebooks/`: eight research notebooks.
- `models/`: six verified ONNX exports (five classifiers and K-Means).
- `results/`: supervised and clustering metrics, figures and methodology.
- `assets/`: browser dashboard data and reference samples.
- `index.html`, `style.css`, `app.js`, `hog.js`: static website.

## Publish to GitHub Pages
1. Extract this ZIP. Create a **public** GitHub repository named `Neuro-Vision-MNIST`.
2. Use GitHub Desktop (recommended because SVM/RF files exceed the browser upload limit) or Git CLI. Clone the repository, copy **all extracted files and folders** into its root, commit, and push to `main`. Do not upload the ZIP itself. `index.html` must be at the repository root.
3. In GitHub repository Settings → Pages → Build and deployment, choose Deploy from a branch, `main`, `/ (root)`, Save. Wait for the deployment to succeed.
4. Open the URL shown by Pages, normally `https://piyuminipunika.github.io/Neuro-Vision-MNIST/`. Share that link with visitors.

Git CLI alternative, from the extracted directory:
```
git init -b main
git add .
git commit -m "Publish Neuro Vision"
git remote add origin https://github.com/piyuminipunika/Neuro-Vision-MNIST.git
git push -u origin main
```
Use an empty repository for these commands. GitHub authentication is needed only for the publisher.

## Test locally
Run `python -m http.server 8000` from the extracted folder, then open `http://localhost:8000`. Do not double-click index.html because fetch requests may be blocked by file:// restrictions. The ONNX runtime is loaded from a pinned jsDelivr CDN; internet is required for live inference in this version. Dashboard data and images are local assets. This is not a fully offline live-inference bundle.

## Acceptance checks before exhibition
- Open the published URL on desktop and phone; confirm the dashboard shows six supervised models and nine clustering configurations.
- Click MNIST sample, then Run selected models. Check the reference gate and prediction results. Draw digits and repeat.
- Select SVM and RF individually; allow time for their large downloads. If the runtime cannot load an ONNX operator or the gate fails, the model reports unavailable rather than fabricating a prediction.
- Explore test, validation and frozen K-Means cluster sets; switch configurations, clusters and pages. Check confusion matrices and CSV links.
- KNN-03 is research-only: 127/128 agreement and 247.25 MiB export, so its ONNX file is deliberately omitted. Its original evaluation results remain in the dashboard.

## Verification and limitations
Python ONNX export reports 128/128 label agreement for the six packaged models. JavaScript HOG was compared against all 128 supplied reference vectors with zero observed difference. JavaScript syntax was checked. Actual browser ONNX inference and full UI execution could not be tested in the build environment because browser navigation was blocked. The site checks the first eight reference labels per model at runtime before enabling predictions; this is a smoke test, not a full accuracy benchmark. CNN/MLP softmax is not calibrated confidence. Drawn input normalization is an approximate MNIST-style crop, resize and centering; the saved MNIST samples use exact original pixels. Classical models show labels only. SVM and RF load on demand. No live Hierarchical/GMM prediction is claimed. Clustering subset results are transductive; frozen K-Means results are separate. See methodology.json and the original CSVs for details.
