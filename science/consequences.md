[Science](README.md) · [Proof](threshold.md) · [Attribution](../references/RELATED_WORK.md)

# What does bounded error in the message size buy?

For a given block length and target error, deciding whether to send one additional logical qubit is a discrete choice. The [coding theorem](model.md) limits the uncertainty in the normal approximation to a bounded number of such choices as the block length grows. The proof does not compute the exact optimum at a particular length.

## Four carriers beat the bare cutoff

Take four qubits, $`M=4`$ and $`p=1/4`$. The threshold is one erasure. Encode into the common positive eigenspace of the commuting Pauli operators $`X^{\otimes4}`$ and $`Z^{\otimes4}`$. The two independent checks give a four-dimensional code.

Every nonidentity single-qubit Pauli anticommutes with at least one check, so its compression to the code vanishes. Consequently for the code isometry $`V`$ and any chosen site $`i`$,

```math
V^\dagger(|a\rangle\langle b|_i\otimes I)V
=\tfrac12\,\delta_{ab}I .
```

To see the recovery directly, let $`A_b=(\langle b|_i\otimes I)V`$. The two maps $`\sqrt2 A_b`$ are isometries with orthogonal ranges. The receiver can identify the range and invert the corresponding isometry, preserving the entire logical state. Tracing out the lost qubit gives an equal mixture of the two branches.

With no loss decode normally. With two or more losses return a fixed state. The reference then has marginal $`I/4`$, so the Bell test still passes with probability $`1/16`$ in those branches. Thus

```math
\begin{aligned}
\Pr(K\le1)&=189/256,\\
F&=189/256+(67/256)/16\\
 &=3091/4096 .
\end{aligned}
```

The finite success probability strictly exceeds the bare binomial prediction. This example rules out imposing a hard cutoff on actual codes. It does not determine the asymptotically smallest correction.

## A limit on compensation

Near the optimum, the two kinds of disagreement with the cutoff have small **total** probability. They cannot both be large and cancel in the mean. For example, a sequence cannot retain a fixed positive probability of success above the threshold by introducing a comparable probability of failures below it.

The result allows isolated bad counts even well inside the easy side. To see why, choose the constant backoff in the [achievability proof](threshold.md#quantile-inversion) large enough to leave an extra margin of at least $`\max_t b_t`$ in error. At one count, say $`H-\lfloor n^{1/4}\rfloor`$, replace the entire decoder by a fixed output. This costs at most that margin. The conditional success there is $`1/M^2`$ despite the growing distance from the cutoff. The rank remains within a constant number of qubits of optimal.

## Sending quantum information without shared axes

Suppose an unknown $`U\in SU(d)`$ acts identically on all carriers, independently of the losses. Require one code that works uniformly for every $`U`$. Taking the identity rotation gives the ordinary converse. A [singlet construction](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/blob/8319f38cc0e6a18e9b390dd3fec11fff932e5013/science/achievability.md) already attains $`G_n-O(1)`$ at fixed positive loss. Combining the bounds shows that dispensing with the frame costs only $`O(1)`$ qubits relative to the best aligned code.

The same conclusion applies if an accepted output must be **exact**, with rejection probability at most $`\varepsilon`$. The [heralded construction](https://github.com/GoGoKo699/Reference-Free-Erasure-Coding/blob/8319f38cc0e6a18e9b390dd3fec11fff932e5013/science/exact-heralded-erasure.md) gives the lower bound. If the accepted operation at a flag is $`a_T`$ times the logical identity channel, completing rejection by a fixed output gives Bell probability $`a_T+(1-a_T)/M^2`$. The ordinary converse therefore bounds the admissible heralded rank as well. The rejection probability counts every trial.

The singlet construction uses lengths divisible by $`d`$. For other budgets use $`m=d\lfloor n/d\rfloor`$ active carriers and discard the remaining carriers and their flags. Then $`G_n-G_m=O(1)`$. This extends the communication guarantee without requiring a singlet on all $`n`$ sites. The underlying encoders and filters are prior results. The new ingredient in this comparison is the upper bound on what an unrestricted aligned code can achieve.

## Boundaries

All limits hold at fixed local dimension, fixed positive erasure probability below one half and fixed error in the open unit interval. At one half, the coefficient needed to combine counts reaches one. As loss vanishes, the quoted bounds on singlet coding need separate analysis. Neither a convergent constant correction nor a resource-efficient encoder follows from the converse.

[Return to the main question](../README.md)
