# tem_cnt_data

Carbon nanotube samples for the [Machine Learning for Microscopy Hackathon
3](https://kaliningroup.github.io/mic_hackathon_3/) challenge *Sample-Efficient Carbon Nanotube Characterization
Using Autonomous TEM*: image each sample in [tem_sim](https://github.com/cab-ucf/tem_sim), estimate its tube
diameter distribution, and be scored by Wasserstein distance to the truth.

One file per sample: single-, double-, few- and multi-walled tubes from one CVD synthesis, spread on holey carbon.
Its first line is the reactor log, which is what a lab would know. The rest is the truth: for the microscope to
read, not the agent.

| ![single-walled](demo/single.png) | ![few-walled](demo/few.png) | ![multi-walled](demo/multi.png) |
|:-:|:-:|:-:|
| `train/S12` | `train/S7` | `train/S4` |

Each 102 nm across: 100 000 x, 4 s.

| | |
|---|---|
| `train/` | 33 samples |
| `eval/` | 25 samples from other syntheses |
| `test.tar.age` | 28 held out, from others again; encrypted with [age](https://age-encryption.org), the passphrase published here when the challenge ends |

Drop a file on [the microscope](https://cab-ucf.github.io/tem/) and load it as a specimen, or:

```python
import temtwin
scope, truth = temtwin.open("train-S1", samples=[open("train/S1.toml").read()])
scope.set("mag", 5000)
image = scope.acquire()
```

```
python -c "import numpy as np; np.savez('mine.npz', S1=[1.2, 1.4, 9.0], S2=[2.1])"   # your diameters (nm) per sample
python score.py mine.npz eval
age -d test.tar.age | tar x && python score.py mine.npz test                         # asks for the passphrase
```

GPL-3.0-or-later.
