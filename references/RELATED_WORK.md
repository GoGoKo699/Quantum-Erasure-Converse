[Project](../README.md) · [Proof route](../science/README.md) · [Bibliography](references.bib)

# What fixes the third-order term?

The capacity and Gaussian term are established results. The question here is whether the distance from the Gaussian prediction can grow with the block length. All comparisons below use unassisted quantum communication and the probability of passing a normalized Bell projection, except where a different experiment is specified.

## Coding bounds used in the proof

- **Hao-Chung Cheng**, [Quantum communication: a discrimination approach](https://arxiv.org/abs/2610.40358v2), Section 4. Equation (65) gives the random coding inequality used for the lower bound. Cheng writes the error as one minus the square of root fidelity. Equation (66) compares two loss counts by putting the erased sets at opposite ends of a random ordering. In our notation its disjoint case bounds high-count success by low-count failure with coefficient one, plus an overlap correction. Theorem 4.1 and Eq. (78) give the fixed-error expansion below half error with a remainder smaller than the square-root scale.
- **Matthew Can and Mark M. Wilde**, [One-shot entanglement generation and distillation via Petz recovery and binary hypothesis testing](https://arxiv.org/abs/2610.31501v1), Section 6.5, provide the earlier bounded-backoff achievability route. We use the finite inequality in Cheng and Wilde directly.
- **Mark M. Wilde**, [Second-order asymptotics for the quantum and private capacities of the erasure channel](https://arxiv.org/abs/2611.32395v1), Theorem 3.1, obtains the unassisted quantum expansion at all fixed errors with an upper remainder of order squared log block length. Lemmas 4.2–4.3 describe common-state tests and the dimension bound on their overlap. Theorem 5.2, Eq. (5.15), is used here for counts beyond the comparison window. Proposition C.1 and Corollary C.2 establish the achievable side. Appendix D.5 identifies the unresolved third-order term.

The [layer argument](../science/layers.md) combines a single-count bound on a vector mean with the singular value of averaging between different counts. This gives a strict coefficient t/(n−s). The [weighted argument](../science/threshold.md) can then fit more high counts into fewer low counts, making the overlap errors summable without using more than the available failure probability. It also bounds both kinds of disagreement with a threshold for a near-optimal code.

## Disjoint subsets and monogamy

[Rabsan Galib Ahmed and Graeme Smith](https://arxiv.org/abs/2607.08591), Proposition 9, and [Camilo Castro-Landolt, Rabsan Galib Ahmed and Graeme Smith](https://arxiv.org/abs/2611.30902), especially Eq. (7), connect recovery from subsets to the Kneser graph. These are important precedents for a **single** subset size. In the zero-capacity setting small sets of surviving carriers can themselves be disjoint. Here small sets of **erased** carriers are disjoint. The receivers generally overlap, the message rank grows exponentially, and the proof needs a comparison between different sizes. The inclusion-indicator calculation derives the required spectrum in the normalized probability spaces.

## Consequences and different regimes

[Reference-Free-Erasure-Coding](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/tree/8319f38cc0e6a18e9b390dd3fec11fff932e5013) supplies the [singlet achievability bound](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/blob/8319f38cc0e6a18e9b390dd3fec11fff932e5013/science/achievability.md) and [exact accepted-channel construction](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/blob/8319f38cc0e6a18e9b390dd3fec11fff932e5013/science/exact-heralded-erasure.md). Our [comparison](../science/consequences.md) uses those constructions unchanged. Setting the rotation to the identity transfers the new upper bound.

[Quantum-Erasure-Crossover](https://github.com/GoGoKo699/Quantum-Erasure-Crossover/blob/2c6e6c19f72173a89a70dd72072bbf06765293c0/science/crossover.md) compares complementary survivor counts at fixed logical dimension as the survival probability approaches one half. The fixed positive gap from one half in the present proof is essential.

[Grassl, Beth and Pellizzari](https://arxiv.org/abs/quant-ph/9610042) describe four-carrier erasure correction. The four-qubit stabilizer in the [finite example](../science/consequences.md) is a standard distance-two code. Its purpose here is to distinguish a finite Bell probability from a hard step.

[Watrous](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) supplies channel dilations, effects and fidelity conventions for the [worked bridge](../learning/BRIDGE.md). The new coding argument starts with the comparison of vector averages. The result is confined to the quantum tasks in the [model](../science/model.md).

## When the message grows near half survival

The [simultaneous comparison](../science/window.md) uses the finite Bell overlap above with a different choice of mask averages. It bounds the constant Walsh component of a family of test vectors. [Quantum Erasure Crossover](https://github.com/GoGoKo699/Quantum-Erasure-Crossover/blob/f5840157606d9182209288c808f989fbf5c64502/science/window.md) derives the benchmark and the reflected Gaussian comparison. Its [interval calculation](https://github.com/GoGoKo699/Quantum-Erasure-Crossover/blob/f5840157606d9182209288c808f989fbf5c64502/verification/window.py) certifies the strict numerical bound. The exact unrestricted optimum remains open.

The [restricted converse](../science/restricted.md) uses three established tools.

- [Huang, Klurman and Pohoata](https://arxiv.org/abs/1812.05989) give a proof of Kleitman's diameter theorem. We use its even-diameter cardinality bound, then rearrange individual mask masses under biased sampling.
- [Beverland, Campbell, Howard and Kliuchnikov](https://arxiv.org/abs/1904.01124) develop stabilizer nullity. Here the dimension of a stabilizer subspace controls a comparison state before any carrier is lost.
- [Nussbaum and Szkoła](https://arxiv.org/abs/quant-ph/0607216) associate classical spectral laws with two quantum states. Here the comparison operator is unnormalized. The Bell-test estimate follows directly by splitting the spectral sum and applying Cauchy–Schwarz.
