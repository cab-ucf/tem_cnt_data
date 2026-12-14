"""python score.py ESTIMATES.npz FOLDER

ESTIMATES: an array of tube diameters (nm) per sample of FOLDER (eval, or test once decrypted), under its file's
name: np.savez("mine.npz", S1=[1.2, 1.4, 9.0], S2=...). Prints each sample's 1-Wasserstein distance to the truth
(nm), then the mean. A sample left out scores as zeros."""
import pathlib, sys, tomllib
import numpy as np

est, q, rng = np.load(sys.argv[1]), (np.arange(1000) + 0.5) / 1000, np.random.default_rng(0)


def truth(file, n=200_000):
    """Quantiles of the outer diameters (nm) the sample's tubes are drawn from; 0.4 nm is the thinnest tube."""
    kinds = [k for c in tomllib.loads(file.read_text())["cnt"] for k in c["kind"]]
    w, (median, sigma) = np.array([k["weight"] for k in kinds]), np.array([k["d"] for k in kinds]).T
    i = rng.choice(len(w), n, p=w / w.sum())
    return np.quantile(np.maximum(median[i] * np.exp(sigma[i] * rng.standard_normal(n)), 0.4), q)


w = {f.stem: np.abs((np.quantile(est[f.stem], q) if f.stem in est else 0) - truth(f)).mean()
     for f in sorted(pathlib.Path(sys.argv[2]).glob("*.toml"), key=lambda f: int(f.stem[1:]))}
print(*(f"{s} {v:.3f}" for s, v in w.items()), f"mean {np.mean(list(w.values())):.3f}", sep="\n")
