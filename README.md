# How many qubits survive independent erasures?

A receiver learns which carriers were lost. The sender has already committed to one code. **Can a code win enough of the difficult loss patterns to carry a growing number of extra qubits beyond the normal approximation?**

No. For independent erasures at any fixed rate between zero and one half, the difference stays bounded in qubits. This holds at every fixed allowed entanglement infidelity strictly between zero and one.

## When erasures approach one half

The [joint result with Quantum Erasure Crossover](https://github.com/GoGoKo699/Quantum-Erasure-Crossover/blob/main/science/window.md) considers a different limit. Send $`k=\sqrt n`$ logical qubits with $`k`$ even and survival probability $`1/2+1/(4k)`$. One fixed stabilizer encoder per block length achieves limiting Bell success **0.308538** to six decimals. For arbitrary encoders the asymptotic upper bound is **strictly below 0.410914**.

Comparing two receivers at a time permits scores of one half on every mask. [Comparing many masks](science/window.md) on the same encoded state excludes that possibility. Crossover combines those constraints using the actual survivor probabilities. The [restricted converse](science/restricted.md) proves the benchmark optimal for stabilizer encoders, even with $`o(k)`$ additional Pauli rotations and arbitrary decoding. A constant gain for general encoders remains open.

## The coding limit

Send half of a maximally entangled state of rank $`M`$ through $`n`$ labelled carriers of dimension $`d`$. Each carrier is erased with probability $`p`$. Let $`M^\star`$ be the largest rank with average Bell-test success at least $`1-\varepsilon`$. No feedback, preshared entanglement or auxiliary channel is supplied.

```math
\begin{aligned}
\log_2 M^\star &= nQ+\sqrt{nV}\,\Phi^{-1}(\varepsilon)+O(1),\\
Q&=(1-2p)\log_2 d,\\
V&=4p(1-p)(\log_2 d)^2.
\end{aligned}
```

Here $`\Phi`$ is the standard normal distribution function. The bound allows arbitrary mixed encoders and joint decoders. The constant may depend on all three fixed parameters $`d,p,\varepsilon`$.

| What the result controls | Consequence |
|---|---|
| [Optimal message size](science/threshold.md) | The Gaussian expression has bounded error. There is no growing logarithmic correction. |
| [Performance of individual codes](science/threshold.md#stability) | Near the optimum, success above the loss cutoff and failure below or at it each have probability at most $`O(1/\sqrt n)`$. |
| [Communication without shared axes](science/consequences.md) | Known rotation-invariant codes come within a bounded number of qubits of the unrestricted optimum. |

## Why comparing loss counts helps

For a rank $`M`$, the natural cutoff is $`h=(n-\log_d M)/2`$ lost carriers. A code may still succeed above it. To see what that success costs, compare two potential receivers whose erased sets are disjoint. Each can use the carriers that survived both patterns. There are too few of these shared carriers to support two nearly perfect recoveries when the two loss counts add to substantially more than $`2h`$.

Averaging over **all disjoint pairs of two different sizes** makes this observation quantitative. Near the cutoff, each unit of failure on the easier side can pay for at most about $`p/(1-p)`$ units of success on a paired harder count, up to a decaying error. This ratio is strictly below one. It lets us compare many hard counts with fewer easy ones while keeping the total error small.

[Cheng](https://arxiv.org/abs/2610.40358) paired loss counts. [Wilde](https://arxiv.org/abs/2611.32395) bounded the distant counts and obtained a squared-logarithmic upper remainder. The [two-count inequality](science/layers.md) and [weighted comparison](science/threshold.md) close the remaining gap. The achievable side uses an existing random coding bound.

## Read and reproduce

- [Scientific account](science/README.md) gives the model, proofs, physical consequences and boundaries.
- [Learning guide](learning/README.md) connects the background to the argument through a [worked bridge](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md).
- [Related work](references/RELATED_WORK.md) explains the proof dependencies. [BibTeX](references/references.bib) and a [reading map](llms.txt) are also available.
- [Verification](verification/README.md) describes exact checks of the subset averages, the weights and a finite quantum code.

From the repository root, using Python 3.12 with its standard library, run

```sh
python3 verification/run_all.py
```

The result leaves the exact finite-length optimum and any limiting constant open. The fixed-rate proof loses its strict inequality as the erasure probability approaches one half.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
