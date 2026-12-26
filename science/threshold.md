[Science](README.md) · [Two-count inequality](layers.md) · [Consequences](consequences.md)

# From recovery probabilities to the coding limit

The binomial law gives a central loss count probability of order $`n^{-1/2}`$. To locate the optimum to within a bounded number of qubits, the entire error of a threshold approximation must fit on this scale. Ignoring even a logarithmically growing window of counts is too expensive.

## A weighted comparison

Use the [model](model.md) with fixed $`0\lt p\lt1/2`$ and fixed $`d\ge2`$. Fix a finite $`C_0\gt0`$ and choose a real trial threshold satisfying

```math
|h-np|\le C_0\sqrt n,\qquad M\ge d^{n-2h}.
```

Put $`H=\lfloor h\rfloor`$. Define the probability of a pass on the high-loss side and that of a failure on the low-loss side by

```math
X=\sum_{t\gt H} b_t F_t,\qquad
Y=\sum_{s\le H} b_s(1-F_s).
```

**Bound.** For every fixed $`\lambda`$ strictly between $`p/(1-p)`$ and one, there is a constant $`C`$ depending only on $`d,p,C_0,\lambda`$ such that for all sufficiently large $`n`$, uniformly in the trial threshold and code,

```math
X\le\lambda Y+C/\sqrt n .
```

### Distant loss counts

Choose $`p\lt p_0\lt1/2`$. We use [Wilde, Theorem 5.2, Eq. (5.15)](https://arxiv.org/abs/2611.32395v1) for the **same** generation code, at each fixed count. In the notation here, there is an auxiliary lower cutoff of order $`O(\log n)`$ and a slack $`L_n=O_{p_0,d}((\log n)^2)`$. Above the auxiliary cutoff and through $`p_0 n`$, the theorem gives

```math
\log_d M\ge n-2t+L_n
\quad\Longrightarrow\quad F_t\le 3n^{-2}.
```

This estimate allows arbitrary prepared states and conditional decoders and is uniform in $`M`$. It is the only distant-count coding estimate used here.

Take $`J=\lceil C_1(\log n)^2\rceil`$ large enough that $`2J\ge L_n`$ eventually. If $`t\gt H+J`$, then $`2(t-h)\gt 2J`$. Such counts exceed the auxiliary cutoff for large $`n`$, since $`H/n\to p\gt0`$. Thus through $`p_0 n`$ their combined success probability is at most $`3n^{-2}`$. Beyond that, the binomial upper tail is exponentially small by Chernoff's inequality.

### How to pair nearby counts

Set $`r=p/(1-p)`$. Choose $`r/\lambda\lt\alpha\lt1`$. For each row $`1\le j\le J`$, set $`t=H+j`$ and pair it with columns $`s=H-\ell`$, where $`\ell`$ is a nonnegative integer. The weights are normalized interval lengths,

```math
w_{j\ell}
=\frac{|[\alpha(j-1),\alpha j)\cap[\ell,\ell+1)|}{\alpha}.
```

Each row sums to one. A column receives at most $`1/\alpha`$ because the row intervals are disjoint. A positive weight requires $`\ell\lt\alpha j`$. For example, at $`\alpha=2/3`$ the first three rows assign weights $`(1,0)`$, $`(1/2,1/2)`$ and $`(0,1)`$ to columns zero and one. Both columns carry mass $`3/2`$. The strict coefficient from the two-count bound permits this reuse.

All used counts are eventually between one and half the block length. For every positive weight, writing $`h-H\in[0,1)`$ gives

```math
\begin{aligned}
t+s-2h&\gt(1-\alpha)j-2,\\
t-h&\gt j-1 .
\end{aligned}
```

Apply the [two-count inequality](layers.md) for every used pair and average over each row. Its two additive errors are bounded together by

```math
E_j=2d^2 d^{-(1-\alpha)j}+d^{1-j}.
```

These form a summable sequence independent of $`n`$. Since $`\max_t b_t=O_p(n^{-1/2})`$ by Stirling's formula, the total weighted error is $`O(n^{-1/2})`$. Here and below the subscript on big O denotes dependence on the fixed probability.

### The coefficient after summing

For counts from $`H-J`$ through $`H+J`$, the adjacent probability ratios obey

```math
\frac{b_{i+1}}{b_i}
=\frac{(n-i)p}{(i+1)(1-p)}
=1+O_{p,C_0}(n^{-1/2}).
```

There are only $`O((\log n)^2)`$ steps. Taking logarithms and summing gives $`b_t/b_s=1+o(1)`$ uniformly over the pairs, whether the threshold is above or below the mode. Also $`t/(n-s)=r+o(1)`$ uniformly. The coefficient on each $`b_s(1-F_s)`$ is therefore at most

```math
\sum_{j=1}^J w_{j\ell}\,
\frac{b_{H+j}}{b_{H-\ell}}\,
\frac{H+j}{n-H+\ell}
\le \frac{r+o(1)}{\alpha}\le\lambda .
```

Adding the errors and the distant-count estimate proves the bound. A coefficient one in the starting comparison would leave no choice of $`\alpha\lt1`$ in this argument. Pairing equidistant counts would also leave $`t+s`$ constant, losing geometric summability.

## Quantile inversion

Let $`K`$ count erasures, $`\sigma=\sqrt{np(1-p)}`$, $`z=\Phi^{-1}(1-\varepsilon)`$ and $`u=np+\sigma z`$. The [Gaussian expression](model.md#the-coding-theorem) is $`G_n=(n-2u)\log_2 d`$. Exactly,

```math
F=\Pr(K\le H)-Y+X .
```

For the converse fix $`C_0\gt\sqrt{p(1-p)}\,|z|+1`$ **before** choosing any constant shift. Take $`h=u-A`$ for a fixed $`A\gt0`$. Eventually this trial threshold lies in the band. For every rank with $`\log_d M\ge n-2h`$, the weighted comparison and the binomial Berry–Esseen inequality give

```math
F\le\Phi(z-A/\sigma)+(C+B_p)/\sqrt n .
```

Here $`B_p`$ is independent of the evaluation point. The normal density $`\phi`$ is positive at the fixed $`z`$. For large $`n`$, the drop from $`\Phi(z)`$ is at least $`A\phi(z)/(2\sigma)`$. Choose $`A`$ large enough to dominate the error term. This excludes **every** rank at or above the trial size, even if its own natural threshold lies outside the band.

For achievability use [Cheng, Eq. (65)](https://arxiv.org/abs/2610.40358v2), equivalently [Wilde, Proposition C.1](https://arxiv.org/abs/2611.32395v1). A single isometric transmission encoder with flag-dependent recovery attains

```math
1-F\le \mathbb E\min\{1,Md^{2K-n}\}.
```

This is an ensemble existence result for one code averaged over the flags. Choose $`a=\lceil u+A'\rceil`$ for a positive constant $`A'`$ and $`M=d^{n-2a}`$, eventually an integer since $`p\lt1/2`$. Summing a geometric series below the cutoff gives

```math
1-F\le \Pr(K\gt a)+\frac{\max_t b_t}{1-d^{-2}} .
```

The same normal estimate with the opposite shift puts this below $`\varepsilon`$ for $`A'`$ large enough. Taking the largest power of two no larger than this rank in the same coding bound costs less than one additional qubit. Together the bounds prove the formula for transmission and generation.

## Stability

Consider *any* feasible code sequence of log rank $`G_n+O(1)`$. Use its natural $`h=h_M`$ so $`H=u+O(1)`$. Berry–Esseen gives $`\Pr(K\le H)=1-\varepsilon+O(n^{-1/2})`$. Since $`F\ge1-\varepsilon`$,

```math
(1-\lambda)Y
\le \Pr(K\le H)-F+C/\sqrt n
=O(n^{-1/2}).
```

Consequently $`X+Y=O(n^{-1/2})`$. This controls individual near-optimal codes, including decoders that deliberately sacrifice some counts. In any fixed band $`|t-np|\le D\sqrt n`$, Stirling's formula bounds each mass below by a positive constant times $`1/\sqrt n`$. Hence the sum of absolute conditional deviations from the threshold step **over that band** is bounded. For any fixed positive tolerance only a bounded number of counts in the band can exceed it.

[What this says about real codes and reference frames](consequences.md)
