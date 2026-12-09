# Code

> Code and data from my papers.

## Diffusion-Nano-TO

Code for the atom-by-atom inverse design of metallic nanostructures, as presented in [Materials Horizons 2026](https://doi.org/10.1039/D6MH00986G). It lets you run nano-topology optimization on an atomistic model, train conditional diffusion models on the optimized designs, and generate new nanostructures for a specified stiffness and mass ratio. The repository consists of three components:

- **Nano-TO**: Atomistic topology optimization driven by LAMMPS input scripts. It uses the embedded-atom potential for aluminum described in the paper and is configured for three examples: a finite beam, a periodic beam, and a nanopillar.
- **c-DDPM**: Conditional denoising diffusion models implemented in PyTorch, with scripts for training and sampling.
- **GRF-Generator**: MATLAB scripts that generate random baseline structures for comparison and convert designs into LAMMPS data files.

| Code | [GitHub repository](https://github.com/chunteh/Diffusion-Nano-TO) | Requires LAMMPS with the MANYBODY package, Python 3.8 or later with PyTorch, and MATLAB for the baseline generator. MIT License. |
| Code and data | [OSF project](https://osf.io/6fnjg/) | The complete package (approximately 5 GB), including files too large to host on GitHub: neighbor and distance lists for the three Nano-TO examples and the diffusion-model training data. |

## ElastNet

Code for physics-informed deep learning in elasticity, as presented in [Advanced Science 2023](https://doi.org/10.1002/advs.202300439). This version of ElastNet couples a displacement network with an elasticity network to reconstruct Young's modulus, and Poisson's ratio for compressible materials, from a measured displacement field, even when only the axial displacement is known. The [research page](research.html) describes the original 2021 formulation. The included demonstration reproduces Supplementary Figure 3 of the paper and takes approximately 2.5 hours to run on an NVIDIA Tesla V100 GPU.

| Code and data | [OSF project](https://osf.io/bqu4h/) | Includes the ElastNet script, which requires Python with TensorFlow, NumPy, and scikit-learn, as well as the models studied in the paper: 13 incompressible models (21 MB) and 146 compressible models with varying Poisson's ratios (246 MB). MIT License. |

## Other Papers

My [OSF profile](https://osf.io/user/p7buj) lists all of my public projects. To request code for a paper not listed here, please [email me](mailto:chunteh@berkeley.edu).
