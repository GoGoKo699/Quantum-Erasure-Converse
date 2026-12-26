[Science](README.md) · [Many-mask comparison](window.md) · [Related work](../references/RELATED_WORK.md)

# When the random-code threshold is sharp

The unrestricted upper bound leaves room above $`\Phi(-1/2)`$. Two sufficient conditions close the gap. One limits how far the encoding lies from a state with flat marginal spectra. The other controls fluctuations of a conditional information variable. Both permit arbitrary decoders.

## Experiment and bounds

Send half of a normalized Bell state of rank $`M=2^k`$ with $`k=2r`$ logical qubits over $`n=k^2`$ carriers. Each survives independently with probability $`p=1/2+1/(4k)`$. As in the [many-mask comparison](window.md), $`p`$ denotes survival and $`S`$ denotes the surviving set. A fixed channel encodes before the flags are drawn. Only the trace-preserving decoder sees the flags. There is no shared entanglement, feedback, extra channel or postselection. Every transmitted label costs carriers.

Let $`R`$ be the reference and $`\rho`$ the joint state on $`R`$ and the carriers before loss. Write $`f_S`$ for the decoded Bell projection probability, $`F=\mathbb E_S f_S`$, $`B=|S|`$ and $`h=(n+k)/2`$. The [single-code construction](https://github.com/GoGoKo699/Quantum-Erasure-Crossover/blob/main/science/window.md) achieves $`F\ge\Pr(B\ge h)-O(1/k)`$ with one fixed Clifford encoder. Since $`(2B-n)/k`$ has mean $`1/2`$ and variance $`1-1/(4k^2)`$, the binomial normal approximation gives $`\Pr(B\ge h)=\Phi(-1/2)+O(1/k)`$, where $`\Phi`$ is the standard normal distribution function.

We prove the following upper bounds.

- If $`\rho\le2^a\Omega`$ for a state $`\Omega`$ whose $`RS`$ and $`S`$ reductions are flat on their supports for every $`S`$, then $`F\le\Pr(B\ge h)+O((a+1)/k)`$. This includes stabilizer encoders with at most $`a`$ additional Pauli rotations, allowing a separate comparison on each internal branch.
- If the information variable defined below has mean conditional variance $`o(k^2)`$, then $`F\le\Pr(B\ge h)+o(1)`$.

Clifford encodings with pure stabilizer ancillas satisfy both conditions with zero overhead or variance. Thus the optimal limiting score in either class, with $`a=o(k)`$ for the first, is $`\Phi(-1/2)`$.

## How many masks can have large coherent information?

For any state $`\omega`$ on the reference and the carriers define the coherent information in bits by

```math
I_\omega(S)=H_\omega(S)-H_\omega(RS),
```

where $`H`$ is von Neumann entropy with base-two logarithms. No reference marginal assumption is needed. For $`C=S\cap T`$, $`A=S\setminus C`$ and $`D=T\setminus C`$, weak monotonicity of entropy applied to $`RC,A,D`$ gives

```math
H(RAC)+H(RDC)\ge H(A)+H(D).
```

Subadditivity bounds $`H(AC)+H(DC)`$ by $`H(A)+H(D)+2H(C)`$. Therefore

```math
I_\omega(S)+I_\omega(T)\le 2|C|.
```

Consider the family where $`I_\omega(S)\ge t`$. For $`0\lt t\le k`$ any two members meet in at least $`t`$ places. Their Hamming distance is the size of the union minus the size of the intersection, at most $`n-t`$.

Round $`t`$ down to the even integer $`t'=2\lfloor t/2\rfloor`$. For $`t'\gt0`$, [Kleitman's diameter theorem](https://arxiv.org/abs/1812.05989) with even diameter $`n-t'`$ bounds the cardinality of this family by

```math
\sum_{j=0}^{(n-t')/2}\binom nj
=\sum_{s=(n+t')/2}^n\binom ns .
```

Each individual mask of size $`s`$ has probability $`p^s(1-p)^{n-s}`$, increasing in $`s`$. Moving the allowed number of masks to the largest sizes bounds the family probability by $`\Pr(B\ge(n+t')/2)`$. This step uses per-mask probabilities, even though the binomial probabilities of entire layers need not increase.

The largest atom of $`B`$ is $`O(1/k)`$ by Stirling's formula since $`p`$ stays bounded away from zero and one. The two cutoffs differ by at most $`(k-t+2)/2`$ layers. Using the trivial bound one for $`t\lt2`$, we obtain uniformly for all real $`t\le k`$

```math
\Pr(I_\omega(S)\ge t)
\le \Pr(B\ge h)+O\left(\frac{k-t+1}{k}\right).
```

## From flat spectra to fractional Bell scores

Let $`P`$ be the Bell test pulled back to $`RS`$ through the decoder on $`S`$. Thus $`0\le P\le I`$ and $`f_S=\mathrm{Tr}(\rho_{RS}P)`$. For every density operator $`\tau`$ on the survivors,

```math
\mathrm{Tr}[(I_R\otimes\tau)P]=1/M .
```

Indeed the decoder sends $`\tau`$ to a trace-one state, and its product with $`I_R`$ has Bell overlap $`1/M`$. The identity on the reference is unnormalized.

Assume $`\Omega_{RS}`$ and $`\Omega_S`$ are each proportional to a projector. The support of $`\Omega_{RS}`$ lies in that of $`I_R\otimes\Omega_S`$, since a null direction of the marginal has zero weight in the positive joint state. The ratio of the two nonzero eigenvalues is the survivor rank divided by the joint rank. Flatness identifies this ratio with $`2^{I_\Omega(S)}`$. Thus

```math
\Omega_{RS}\le 2^{I_\Omega(S)}(I_R\otimes\Omega_S).
```

If $`\rho\le2^a\Omega`$ with $`a\ge0`$, that order holds after tracing out any lost carriers. Applying the test yields

```math
f_S\le \min\{1,2^{a+I_\Omega(S)-k}\}.
```

For $`0\lt z\lt1`$, the event $`f_S\ge z`$ then requires $`I_\Omega(S)\ge k-a+\log_2 z`$. Integrate the family bound over $`z`$. Because $`\int_0^1(-\log_2 z)\,dz=1/\ln2`$, this gives

```math
\begin{aligned}
F&=\int_0^1\Pr(f_S\ge z)\,dz\\
&\le\Pr(B\ge h)+O\left(\frac{a+1}{k}\right).
\end{aligned}
```

Integrating all score levels avoids a loss from imposing a single pass cutoff.

**Why the joint spectrum matters.** Measure one input qubit in the computational basis, flip its classical value with probability $`1/4`$ and prepare the resulting bit. With this carrier available, its marginal is maximally mixed. The reference-output pair is classical and equal with probability $`3/4`$, so the Bell score is $`3/8`$. Yet $`2^{I_\rho(S)-1}=2^{-1-h_2(1/4)}\lt3/8`$, with $`h_2`$ the binary entropy. Flatness of the survivor state alone cannot justify the test bound.

## Counting rotations in a stabilizer preparation

A mixed stabilizer state here means the normalized projector onto a stabilizer subspace. Its reduction to any subsystem is again a normalized stabilizer projector. In the Pauli expansion, the partial trace removes every term acting nontrivially on a discarded qubit. The remaining subgroup defines the reduced projector. In particular all required joint and survivor spectra are flat.

Consider the Bell input and pure stabilizer ancillas. Allow Clifford gates, Pauli measurements with internal classical control, and at most $`a`$ extra Pauli rotations on each branch. A rotation has the form $`e^{-i\theta Q/2}`$ for a Hermitian Pauli $`Q`$. There are no free nonstabilizer ancillas. Discards can be deferred to the end, and mixed stabilizer ancillas can be purified by adjoining stabilizer systems.

Initially the joint state, including $`R`$, lies in a one-dimensional stabilizer space. Clifford gates conjugate that space to one of the same dimension. At a rotation, keep the subgroup commuting with $`Q`$. This subgroup has index at most two, since commutation gives one binary condition. Its common eigenspace contains the rotated state and has at most twice the previous dimension. This is the [stabilizer nullity argument](https://arxiv.org/abs/1904.01124).

For a nonzero Pauli measurement outcome, one can replace an anticommuting generator by the measured signed Pauli and keep the commuting subgroup. If all generators commute with the measurement, the new constraint is either redundant or reduces the dimension. Neither case increases the dimension. Thus on each branch the final state before discards is supported in a stabilizer space of dimension at most $`2^a`$.

A trace-one state on a subspace is bounded above by its projector. Divide the projector by its rank to get a stabilizer state, then trace out unused registers on both sides. This proves the required domination on that branch. The branch probabilities are fixed before the mask is drawn. The previous bound allows any reference marginal and applies with the actual decoder on each branch, so averaging preserves the estimate. No branch record is supplied for free.

Consequently a constant advantage over the benchmark in this circuit model requires $`\Omega(k)`$ Pauli rotations. This is a necessary resource bound. It gives no construction with such an advantage.

## An information variance criterion

For a fixed mask write $`\sigma=I_R\otimes\rho_S`$. Use orthonormal eigenbases $`|i\rangle`$ of $`\rho_{RS}`$ and $`|j\rangle`$ of $`\sigma`$, with eigenvalues $`\lambda_i`$ and $`\mu_j`$ respectively. Sample a pair and define its log likelihood by

```math
\begin{aligned}
\Pr(i,j\mid S)&=\lambda_i|\langle i|j\rangle|^2,\\
L&=\log_2(\lambda_i/\mu_j).
\end{aligned}
```

This is the Nussbaum–Szkoła spectral construction with an unnormalized comparison operator. The support inclusion above ensures positive denominators on positive probability pairs. Rotations within degenerate eigenspaces do not affect the law of $`L`$ since the combined weights are traces of products of spectral projections. Summing the two log terms gives

```math
\mathbb E[L\mid S]=H(S)-H(RS)=I_\rho(S).
```

For a slack $`d\gt0`$ put $`q_S=\Pr(L\ge k-d\mid S)`$. We show

```math
f_S\le\sqrt{q_S f_S}+2^{-d/2}.
```

Expand the test in the two eigenbases,

```math
f_S=\sum_{i,j}\lambda_i
\langle i|j\rangle\langle j|P|i\rangle .
```

Split the sum into the high event $`L\ge k-d`$ and its complement on positive weight. Terms of zero weight vanish. On the high event Cauchy–Schwarz gives the first factor $`\sqrt{q_S}`$. The other squared factor is bounded by $`\mathrm{Tr}(\rho_{RS}P^2)\le f_S`$. On the low event the first factor is at most one. In the other squared factor use $`\lambda_i\lt 2^{k-d}\mu_j`$ to obtain

```math
\begin{aligned}
\sum_{\mathrm{low}}\lambda_i|\langle j|P|i\rangle|^2
&\le 2^{k-d}\mathrm{Tr}(\sigma P^2)\\
&\le 2^{k-d}/M=2^{-d}.
\end{aligned}
```

This proves the test estimate without a commutativity assumption. The elementary inequality $`2\sqrt{q_S f_S}\le q_S+f_S`$ now gives $`f_S\le q_S+2\cdot2^{-d/2}`$.

If $`I_\rho(S)\le k-2d`$, Chebyshev's inequality bounds $`q_S`$ by $`\mathrm{Var}(L\mid S)/d^2`$. For the other masks use the family bound at $`t=k-2d`$. With $`V=\mathbb E_S\mathrm{Var}(L\mid S)`$,

```math
\begin{aligned}
F&\le\Pr(B\ge h)+O\left(\frac{d+1}{k}\right)\\
&\quad+V/d^2+2\cdot2^{-d/2}.
\end{aligned}
```

For $`V=o(k^2)`$ choose $`d=\sqrt{k}(1+V)^{1/4}`$. Then $`d\to\infty`$, $`d=o(k)`$ and $`V/d^2\to0`$. This proves the second bound. For flat joint and survivor spectra the variable is constant at each fixed mask, so $`V=0`$. The direct flat-spectrum argument above also gives the sharper finite remainder.

The same proof permits a mixture chosen before the flags, with $`V`$ averaged over the conditional states of the branches and their mask laws. Apply the bound at one common $`d`$ before averaging. Conditioning here is a proof device. The variance of the unconditioned mixed state can be larger.

## Independent erasures do not guarantee small variance

Charge one carrier for a fair classical branch label. On branch zero send the $`k`$ logical qubits directly. On branch one discard them and send $`k`$ maximally mixed qubits. Use identical padding on all other carriers. If the label and $`m`$ of the data carriers arrive, the receiver marginal on the data is identical on the two branches. For label zero the surviving $`m`$ Bell pairs are pure and the remaining reference qubits are maximally mixed. For label one the reference and all surviving data are independent maximally mixed systems.

The spectral variable therefore takes values $`2m-k`$ and $`-k`$ with equal probabilities, giving conditional variance $`m^2`$. The label survives independently with probability $`p`$ and $`m`$ is binomial with parameters $`k,p`$. Hence $`V\ge p\,\mathbb E m^2`$, of order $`k^2`$. The example rules out automatic concentration. It does not demonstrate a gain in Bell success.

[Return to the unrestricted upper bound](window.md) · [Verification](../verification/README.md)
