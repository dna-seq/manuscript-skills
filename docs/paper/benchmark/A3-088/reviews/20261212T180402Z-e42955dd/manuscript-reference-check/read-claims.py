import re, yaml
from pathlib import Path
w=Path(__file__).parent
rows=yaml.safe_load((w/'claims-all.yaml').read_text())['claims']
chosen={
2:(4,'confirmed','This technique is ubiquitous because of its great advantages in achieving high performance while saving training time, memory, and effort in network design. In this paper, we investigate how to select the best pre-trained model that meets the target domain requirements for image classification tasks. In our study, we refined the output layers and general network parameters to apply the knowledge of eleven image processing models, pre-trained on ImageNet, to five different target domain datasets.'),
11:(24,'confirmed','To obtain a model that generalizes better we adapted the pretrained transformer backbone of a foundation model (SAM) to the Cellpose framework.'),
22:(43,'confirmed','using not only the outputs but also the intermediate representations learned by the teacher as hints to improve the training process and final performance of the student.'),
27:(28,'partial','The Vision-xLSTM blocks capture the temporal and global relationships within the patches extracted from the CNN feature maps.'),
37:(47,'partial','dynamically adjusts dropout rates based on the spectral characteristics of network gradients.')}
for k,x in enumerate(rows,1):
 x['priority']='other' if k in [1,2,3,4,5,6,9,15,16,17,31] else 'load-bearing'
 x['outcome']='blocked'
 if k in chosen:
  n,x['outcome'],x['quote']=chosen[k]
  x['source']=f'sources/{n}.txt'
  x['reference']=str(n)
(w/'claims.yaml').write_text(yaml.safe_dump({'claims':rows},sort_keys=False,allow_unicode=True))
