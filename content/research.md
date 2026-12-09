# Research

> Multiscale modeling and machine learning for the design of materials and structures.

My research addresses two questions: Given a material structure, how will it behave? Given a desired behavior, what material structure should be designed? The first is a forward-modeling problem, whereas the second is an inverse-design problem. I investigate both across length scales, from electrons and atoms to composites and structures. Machine learning is a common thread across these scales in my work, both as a faster way to evaluate designs and as a new way to solve problems that are difficult to pose with conventional methods.

Let $x$ denote a material or structure (its atoms, microstructure, or property field), and let $y$ denote its response. A physical model $\mathcal{F}$ answers the first question. Running the model in reverse takes two forms: identifying an unknown material from an observed response $y^{\text{obs}}$, or finding the design in the design space $\mathcal{X}$ that optimizes the performance objective $J$.

$$
\begin{aligned}
\text{forward modeling:} \quad & y = \mathcal{F}(x) \\
\text{inverse characterization:} \quad & \text{find } x \text{ such that } \mathcal{F}(x) = y^{\text{obs}} \\
\text{inverse design:} \quad & x^{*} = \arg\max_{x \in \mathcal{X}} \; J\big(\mathcal{F}(x)\big)
\end{aligned}
$$

The forward problem typically has a unique solution, even when obtaining it requires a large-scale simulation. Recovering or designing a structure involves solving an inverse problem, which is usually harder: different structures can produce nearly identical responses, measurements may be noisy or incomplete, and the number of candidate designs grows exponentially. A composite model with just 300 elements, each made of one of two base materials, has $2^{300} \approx 10^{90}$ possible designs, far more than the roughly $10^{80}$ atoms in the observable universe. Consequently, simulating every candidate is feasible only for small design spaces.

## Physics-Informed Learning for Inverse Problems

Diseased tissue is often stiffer than healthy tissue, making maps of elasticity within the body valuable for diagnosis. However, only deformation can be measured directly. ElastNet is a deep-learning elastography method that estimates the hidden elasticity of a body from measured strains. The network is supervised by the theory of elasticity, so it needs no labeled training data. In simulated test cases with complete strain data, the reconstructed elasticity fields had mean relative errors of approximately 3%. When 6.25% of the data were removed, the error increased to approximately 7%, primarily within the missing region, where the network continued to predict plausible values. The method is also robust to noisy measurements. We later extended the approach to compressible materials and to forward, inverse, and mixed problems in elasticity. The method is the subject of a US patent application.

Papers: [PNAS 2021](https://doi.org/10.1073/pnas.2102721118), [Advanced Science 2023](https://doi.org/10.1002/advs.202300439), [US patent application 2024](https://patents.google.com/patent/US20240005151A1/en)

**How it works.** For a linear elastic body with displacement $\mathbf{u}$, the strain, stress, and equilibrium equations are

$$
\boldsymbol{\varepsilon} = \tfrac{1}{2}\big(\nabla \mathbf{u} + \nabla \mathbf{u}^{\mathsf{T}}\big),
\qquad
\boldsymbol{\sigma} = \mathbb{C} : \boldsymbol{\varepsilon},
\qquad
\nabla \cdot \boldsymbol{\sigma} = \mathbf{0}
$$

The forward problem uses the elasticity $\mathbb{C}$ and the boundary conditions to solve for $\mathbf{u}$. Elastography, by contrast, is an inverse characterization problem: the strain $\boldsymbol{\varepsilon}^{\text{obs}}$ is measured, while the elasticity is unknown. In ElastNet, a neural network $f_{\theta}$ maps the position $\mathbf{p}$ of each material point to its Young's modulus, $E = f_{\theta}(\mathbf{p})$. The predicted modulus and measured strain are used to calculate the stress, which in turn determines the unbalanced force $e_{ij}$ around each grid point $(i, j)$. This force would be zero if the system were in equilibrium. Training minimizes these residual forces together with a physical constraint:

$$
\begin{aligned}
\mathcal{L}(\theta) = {} & \underbrace{\frac{1}{m^{2}} \sum_{i,j} \frac{|e_{ij}|}{\hat{E}_{ij}}}_{\text{equilibrium residual}} \\
& + \underbrace{\mathcal{L}_{\text{constraint}}}_{\text{boundary force or mean modulus}}
\end{aligned}
$$

Here, the residual is evaluated on an $m \times m$ grid, and $\hat{E}_{ij}$ is the sum of the predicted moduli over the $3 \times 3$ block of points surrounding $(i, j)$. Dividing by this quantity places stiff and soft regions on a comparable footing, because the residual force scales with stiffness. The constraint term is essential: strains alone determine the modulus only up to a constant factor. Therefore, a known quantity, such as the total force applied at the boundary, is required to establish the scale. The original model (PNAS 2021) treats the body as an incompressible thin plate in plane stress.

## Inverse Design, from Atoms to Metamaterials

I develop methods for exploring design spaces that are too vast to enumerate, spanning scales from individual atoms to architected materials.

**Generative inverse design.** Generative inverse design networks combine a predictor, trained to estimate performance, with a designer that uses backpropagation through the predictor to improve the design itself. New designs are evaluated and added to the training data, an active-learning loop that makes the predictor most accurate where the best designs are. This approach is broadly applicable and does not depend on the physics of any particular problem.

Paper: [Advanced Science 2020](https://doi.org/10.1002/advs.201902607)

$$
\phi^{*} = \arg\min_{\phi} \sum_{i} \big\| f_{\phi}(x_{i}) - \mathcal{F}(x_{i}) \big\|^{2},
\qquad
x \;\leftarrow\; x + \eta \, \nabla_{x} f_{\phi^{*}}(x)
$$

The first expression trains the predictor $f_{\phi}$ using simulated data. The second represents the designer's update with step size $\eta$: backpropagation computes the gradient $\nabla_{x} f_{\phi}$ for all design variables simultaneously, at a computational cost comparable to that of a single prediction.

**Atom-by-atom design.** Nano-topology optimization (Nano-TO) searches for the distribution of atoms that gives a desired property, treating each atom as a design variable. In the initial study, optimization of nanoscale surface effects yielded lightweight nanostructures with bulk moduli exceeding the Hashin–Shtrikman upper bound predicted by continuum theory. Our recent work extends the method to design domains of more than 650,000 atoms and incorporates conditional diffusion models trained on optimized structures to generate diverse, high-performance candidates.

Papers: [Nature Communications 2020](https://doi.org/10.1038/s41467-020-17570-1), [Materials Horizons 2026](https://doi.org/10.1039/D6MH00986G)

$$
\max_{\boldsymbol{\rho}} \; k(\boldsymbol{\rho})
\quad \text{subject to} \quad \sum_{i} \rho_{i} = N,
\qquad
k = \frac{\partial^{2} U}{\partial \delta^{2}} \approx \frac{U(+\delta) - 2\,U(0) + U(-\delta)}{\delta^{2}}
$$

Here, $\rho_{i} \in \{0, 1\}$ indicates whether lattice site $i$ contains an atom, $N$ is the permitted number of atoms, $U$ is the total energy from an atomistic simulation, and $k$ is the stiffness under an applied deformation $\delta$. The diffusion model samples new structures, $\boldsymbol{\rho} \sim p_{\theta}(\boldsymbol{\rho} \mid c)$, for target values $c$ of stiffness and mass ratio.

**Metamaterials and metasurfaces.** In a recent preprint—a theoretical study that has not yet undergone peer review—I demonstrate that a hinged honeycomb constructed from a single solid can exhibit zero bulk modulus, so it changes size without changing shape, while retaining more than four-fifths of the shear modulus of its constituent material. I have also authored a *News & Views* commentary on how deep generative models can improve the stability of electromagnetic metasurface inverse design by learning intermediate physical states.

Papers: [arXiv 2026](https://arxiv.org/abs/2610.11280), [Nature Machine Intelligence 2026](https://doi.org/10.1038/s42256-025-01167-8)

$$
\kappa^{*} \to 0
\qquad \text{while} \qquad
\frac{\mu^{*}}{\mu} > 0.8528 > \frac{4}{5}
$$

In two dimensions, an isotropic material is characterized by a bulk modulus $\kappa$, a shear modulus $\mu$, and a Poisson's ratio $\nu = (\kappa - \mu)/(\kappa + \mu)$. A Poisson's ratio close to $-1$ indicates only that $\kappa$ is small relative to $\mu$; it does not imply that the material remains stiff in shear. The result above pertains to the effective moduli $\kappa^{*}$ and $\mu^{*}$ of a honeycomb constructed from an incompressible solid with shear modulus $\mu$.

## Data-Driven Composite Design

Through the arrangement of stiff and soft phases, natural materials such as nacre and bone achieve combinations of strength and toughness that neither constituent attains on its own. We trained machine learning models on simulation data to predict the strength and toughness of composite microstructures at a fraction of the computational cost of running the simulations. We then used these models to generate designs that outperformed those in the training set. We extended this approach to hierarchical designs, fabricated the predicted microstructures using additive manufacturing, and experimentally validated their performance. The resulting paper was selected as a Materials Horizons Outstanding Paper (2018). A subsequent study demonstrated that high-performing graphene nanocomposites can be generated using the same data-driven approach. Our Prospective (review) article on machine learning for composite materials received the MRS Communications Lecture Award.

Papers: [Extreme Mechanics Letters 2018](https://doi.org/10.1016/j.eml.2017.10.001), [Materials Horizons 2018](https://doi.org/10.1039/C8MH00653A), [Advanced Theory and Simulations 2019](https://doi.org/10.1002/adts.201900056), [MRS Communications 2019](https://doi.org/10.1557/mrc.2019.32)

$$
x \in \{0, 1\}^{n},
\qquad
\big(\text{strength},\ \text{toughness}\big) = \mathcal{F}(x) \;\approx\; f_{\phi}(x)
$$

A composite defined on a grid of $n$ cells, each of which is either stiff or soft, can be represented as a binary vector $x$. The simulation $\mathcal{F}$ is accurate but computationally slow; the trained model $f_{\phi}$ serves as a surrogate, enabling the evaluation of a substantially larger number of designs.

## Molecular Modeling of Bioinspired and Biological Materials

**Eumelanin and polydopamine.** Eumelanin, the most common form of melanin, is a ubiquitous biological pigment, and polydopamine is a mussel-inspired material used in multifunctional coatings. Both materials are disordered and insoluble, which has long obscured their molecular structures. My doctoral research combined molecular dynamics simulations and quantum chemical calculations to investigate these materials:

- Small building blocks self-assemble into stacked aggregates, accounting for the primary physical properties of eumelanin ([ACS Nano 2013](https://doi.org/10.1021/nn305305d)).
- Excitonic interactions among molecules arranged with both geometric order and disorder explain eumelanin's broadband optical absorption ([Nature Communications 2014](https://doi.org/10.1038/ncomms4859), featured by [MIT News](https://news.mit.edu/2014/why-eumelanin-such-good-absorber-light-0522)).
- Ab initio calculations have examined candidate molecular structures and their changes across oxidation states ([Chemical Science 2017](https://doi.org/10.1039/C6SC04692D), [PCCP 2018](https://doi.org/10.1039/C8CP05037F)).
- Simulations of covalent cross-linking, compared with thin-film nanoindentation, demonstrated how cross-linking can tune the structure and mechanical properties of polydopamine ([Soft Matter 2014](https://doi.org/10.1039/C3SM51810H)). An overview of the field also proposes a unified strategy for tailoring these materials ([Accounts of Chemical Research 2014](https://doi.org/10.1021/ar500273y)).

$$
m_{i}\, \ddot{\mathbf{r}}_{i} = -\nabla_{\mathbf{r}_{i}} U(\mathbf{r}_{1}, \dots, \mathbf{r}_{N}),
\qquad
H = \sum_{k} \epsilon_{k}\, |k\rangle\langle k| + \sum_{k \neq l} J_{kl}\, |k\rangle\langle l|
$$

Molecular dynamics (first equation) tracks each atom $i$, with mass $m_{i}$ and position $\mathbf{r}_{i}$, under a potential energy $U$, revealing how the molecules assemble. An exciton Hamiltonian (second equation) then describes the optical absorption of an aggregate, where $\epsilon_{k}$ denotes the excitation energy of molecule $k$, and $J_{kl}$ represents the coupling between molecules $k$ and $l$. Because these couplings depend on the molecular arrangement, a mixture of ordered and disordered structures distributes absorption across a broad range of energies.

**Bioinspired nanocomposites.** Nacre derives its toughness from a brick-and-mortar structure in which stiff platelets are bonded by a thin layer of soft organic material. Graphene oxide–polydopamine nanocomposites follow the same principle, and molecular dynamics simulations demonstrate how polydopamine and water content influence their mechanical properties ([Nano Futures 2017](https://doi.org/10.1088/2399-1984/aa6aed)).

**Collaborations with experimental groups.** I enjoy using simulation to explain experimental observations:

- Multiscale molecular dynamics simulations explained how ultrathin graphene functionalized with a thermoresponsive polymer folds itself into three-dimensional shapes when heated (Gracias group, Johns Hopkins; [Science Advances 2017](https://doi.org/10.1126/sciadv.1701084)).
- Density functional theory calculations explained the absorption spectra of the pigment in cephalopod chromatophores (Deravi group, Northeastern; [Nature Communications 2019](https://doi.org/10.1038/s41467-019-08891-x)).
- Coarse-grained models helped explain the mechanical properties of trained silk materials and hydrogel fibers (Ling group, ShanghaiTech; [Small 2021](https://doi.org/10.1002/smll.202102660), [Materials Horizons 2022](https://doi.org/10.1039/D2MH00296E)).
- Molecular simulations helped explain the mechanical flexibility of elastic and bendable organic crystals (Reddy group, IISER Kolkata; [PCCP 2014](https://doi.org/10.1039/C3CP55117B), [Chemistry of Materials 2019](https://doi.org/10.1021/acs.chemmater.8b04800)).

## Where It Started

My research began in structural engineering at National Taiwan University, where I investigated the vibrations of a symmetric two-member truss. Although the system is governed by a simple equation, it exhibits chaotic behavior when geometric nonlinearity is incorporated. I was fascinated by how a deterministic system can generate complexity from simplicity. This work, together with a study of the postbuckling behavior of steel frames, is why my research still reaches from the atomic scale up to engineering structures ([Engineering Structures 2011](https://doi.org/10.1016/j.engstruct.2011.02.005), [IES Journal Part A 2012](https://doi.org/10.1080/19373260.2012.663464)).

## Acknowledgments

I am grateful to my advisors and collaborators, and to the sponsors of this work, including a scholarship from the Government of Taiwan, CRP Henri Tudor (Luxembourg), the Office of Naval Research, the Air Force Office of Scientific Research (MURI), the National Science Foundation (XSEDE and ACCESS computing resources), and UC Berkeley.
