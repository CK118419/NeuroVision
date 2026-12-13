"""Common raw pixel PCA display, not the original fitted clustering features."""
from pathlib import Path
import json
import numpy as np
from PIL import Image
from sklearn.decomposition import PCA
root=Path(__file__).resolve().parents[1]
for split in ('test','validation','full'):
    d=json.loads((root/'assets'/f'{split}.json').read_text())
    n=len(d['labels']); cols=d['cols']
    a=np.asarray(Image.open(root/'assets'/f'{split}.png').convert('L'))
    X=a.reshape(a.shape[0]//28,28,cols,28).transpose(0,2,1,3).reshape(-1,784)[:n].astype('float32')/255
    p=PCA(n_components=2,svd_solver='randomized',random_state=42); z=p.fit_transform(X)
    (root/'assets'/f'{split}-projection.json').write_text(json.dumps({'coordinates':z.round(4).tolist(),'variance':p.explained_variance_ratio_.tolist()},separators=(',',':')))
