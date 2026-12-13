"""Reproduce display-only t-SNE from saved raw MNIST sprites; no labels used."""
import json
from pathlib import Path
import numpy as np
from PIL import Image
from sklearn.decomposition import PCA
from sklearn.manifold import TSNE
from threadpoolctl import threadpool_limits
ROOT=Path(__file__).resolve().parents[1]
for split in ('test','full'):
    d=json.loads((ROOT/f'assets/{split}.json').read_text())
    ids=np.sort(np.random.default_rng(42).choice(len(d['labels']),1500,replace=False))
    im=np.asarray(Image.open(ROOT/f'assets/{split}.png').convert('L'))
    x=np.stack([im[i//d['cols']*28:i//d['cols']*28+28,i%d['cols']*28:i%d['cols']*28+28].reshape(-1) for i in ids]).astype('float32')/255
    with threadpool_limits(limits=2):
        x=PCA(n_components=50,random_state=42).fit_transform(x)
        z=TSNE(n_components=2,perplexity=30,init='pca',learning_rate='auto',max_iter=750,random_state=42,n_jobs=2).fit_transform(x)
    (ROOT/f'assets/{split}-tsne.json').write_text(json.dumps({'indices':ids.tolist(),'coordinates':np.round(z.astype(float),4).tolist(),'seed':42,'perplexity':30,'source':'raw pixels, PCA-50 then t-SNE'},separators=(',',':')))
    print(split,len(ids),flush=True)
