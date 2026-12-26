[Science](README.md) · [Two-count inequality](layers.md) · [Restricted encoders](restricted.md)

# Comparing many survivor masks near balanced erasure

When two receivers have few carriers in common, their Bell success probabilities sum to at most slightly more than one. That scalar inequality permits a score of one half on **every** mask. Can one encoder realize such scores? A simultaneous comparison of the Bell tests rules this out.

## The scaling and the conclusion

Let $`k=2r`$, $`n=k^2`$ and $`M=2^k`$. Use one half of a normalized Bell state of rank $`M`$ as the input to a trace-preserving quantum encoder. The other half is the reference $`R`$. Each of the $`n`$ qubits survives independently with probability

```math
p=\frac12+\frac1{4k}.
```

Here $`p`$ denotes **survival**. The erasure probability in the [fixed-parameter model](model.md) is $`1-p`$. We index scores by the **surviving** set $`S`$. Only the decoder sees the flags. It returns an $`M`$-dimensional register by a channel on each branch. There is no feedback, prior shared entanglement, extra channel or postselection. All transmitted labels consume carriers.

Let $`f_S`$ be the Bell projection probability on this branch and $`F=\mathbb E f_S`$ its unconditional average. Write $`F_k^\star`$ for the supremum over codes, and $`\Phi`$ for the standard normal distribution function. We obtain

```math
\begin{aligned}
\Phi(-1/2)&\le\liminf_k F_k^\star,\\
\limsup_k F_k^\star&\lt 0.410914.
\end{aligned}
```

The lower endpoint is about 0.308538. Whether unrestricted encoders can improve it by a constant remains open. The [restricted converse](restricted.md) gives classes where the endpoint is sharp.

[Quantum Erasure Crossover](https://github.com/GoGoKo699/Quantum-Erasure-Crossover/blob/main/science/window.md) derives the single-code lower bound, the opposite-quantile ceiling of $`1/2+o(1)`$ and the final Gaussian comparison. This page proves the stronger constraints needed for that comparison. Neither the fixed-loss expansion here nor a crossover theorem with fixed logical rank supplies a uniform estimate in this scaling.

## The vectors behind the scores

Purify the encoded state once to a unit vector $`\psi`$. Pull the Bell projector back through each decoder to get an effect $`P_S`$ on that same space, extended by the identity on erased carriers and the purification. Define $`v_S=P_S\psi`$. Since $`0\le P_S\le I`$,

```math
\langle\psi,v_S\rangle=f_S,\qquad
\|v_S\|^2\le f_S.
```

The [finite overlap argument](layers.md#two-recoveries-on-one-space) gives two useful inequalities. Put $`\delta=2^{|S\cap T|-k}`$. Then

```math
|\langle v_S,v_T\rangle|\le\delta,\qquad
f_S+f_T\le 1+\delta.
```

To see both at once, write the two survivor systems as $`AC`$ and $`BC`$, with $`C`$ their common part of dimension $`c_0=2^{|S\cap T|}`$. Contract each decoder isometry with the normalized Bell bra on its output and the reference. The resulting contractions $`V_S,V_T`$ satisfy $`P_S=V_S^\dagger V_S`$ and likewise for $`T`$. Fixing the input $`C`$ to basis vector $`j`$ gives decoder isometries $`U_j:A\to LA'`$ and $`W_j:B\to LB'`$, where $`L`$ is the decoded system and the primed registers are environments. Up to reordering factors, contraction of the reference gives

```math
V_S V_T^\dagger=\frac1M\sum_{j=1}^{c_0}
(I_{A'}\otimes W_j^\dagger)(U_j\otimes I_{B'}).
```

Each product has norm at most one. This bounds the cross block by $`c_0/M=\delta`$, and multiplying by the outer contractions bounds $`\|P_{S}P_{T}\|`$. For the second inequality stack $`V_S,V_T`$ vertically into $`V`$. The diagonal blocks of $`VV^\dagger`$ have norm at most one and the off-diagonal blocks have norm at most $`\delta`$. Thus $`\|V\psi\|^2\le 1+\delta`$. These are alternative decoders. The proof never operates both on the shared system.

The scalar sum bound will pair reflected counts. The inner-product bound constrains an entire collection of vectors whose components along $`\psi`$ are prescribed by their scores.

## A comparison on a binary cube

Choose a map from the uniform cube $`\{0,1\}^m`$ to survivor masks. For a cube point $`y`$ put $`v(y)=v_{S(y)}`$ and let $`q=\mathbb E_y f_{S(y)}`$. Inner products of functions use the uniform probability measure. Let $`J`$ flip every bit, and let $`A`$ average over flips of one uniformly chosen bit. In particular $`JA^j`$ compares an antipode after $`j`$ independent steps, with repeats allowed.

**Lemma.** Suppose $`m\ge2`$, $`b\gt0`$ and $`D\gt1`$ satisfy

```math
|\langle v,JA^j v\rangle|
\le 2^{-b}D^j\qquad(j=0,1,\ldots).
```

For any $`r_0\gt D`$ and $`0\lt\varepsilon\lt1`$ put

```math
\begin{aligned}
c&=4\ln(2)/\pi,\qquad a=1-2/m,\\
t&=c(1-\varepsilon)b,\\
K&=\cosh\left(t\arctan\left[\left(\frac{r_0(1-a)}{r_0^2-a}\right)^{1/2}\right]\right).
\end{aligned}
```

Then the finite comparison is

```math
(1+K)q^2-q\le\frac{2^{-\varepsilon b}}{1-D/r_0}.
```

**Proof.** A Walsh character indexed by a set of $`\ell`$ coordinates takes the sign of their parity. It is an eigenvector of $`J`$ and $`A`$ with eigenvalues $`(-1)^\ell`$ and $`1-2\ell/m`$. Only the constant mode has the second eigenvalue above $`a`$. We seek a function of $`A`$ that amplifies this mode while keeping the weighted sum of its absolute coefficients small.

Use the analytic function

```math
\begin{aligned}
w(z)&=\frac{r_0(a-z)}{r_0^2-az},\\
H(z)&=\cos\left(t\,\mathrm{artanh}\sqrt{w(z)}\right).
\end{aligned}
```

Indeed $`w`$ is the disk automorphism with parameter $`a/r_0`$ applied to $`z/r_0`$, so $`|w|\lt1`$ when $`|z|\lt r_0`$. The outer function of the square root is even and analytic on the unit disk. Its series contains only even powers, giving a single analytic function of $`w`$. For $`|\zeta|\lt1`$, the ratio $`(1+\zeta)/(1-\zeta)`$ lies in the right half-plane. Half its logarithm is $`\mathrm{artanh}\,\zeta`$ and has imaginary part of magnitude at most $`\pi/4`$. Thus $`|H(z)|\le e^{\pi t/4}`$.

Write $`H(z)=\sum_{j\ge0}h_jz^j`$. Cauchy's estimate on circles approaching radius $`r_0`$ gives $`|h_j|\le e^{\pi t/4}r_0^{-j}`$. The series at $`A`$ converges in norm. The hypothesis therefore yields

```math
\begin{aligned}
|\langle v,JH(A)v\rangle|
&\le 2^{-b}\sum_{j\ge0}|h_j|D^j\\
&\le \frac{2^{-\varepsilon b}}{1-D/r_0}.
\end{aligned}
```

On $`[-1,a]`$ the argument $`w`$ is real in $`[0,1)`$, so $`|H|\le1`$. At $`1`$ the argument is negative. The identity $`\mathrm{artanh}(ix)=i\arctan x`$ gives $`H(1)=K`$. Hence the constant eigenvalue of $`JH(A)`$ is $`K`$, and all other eigenvalues are at least $`-1`$. Expanding vector-valued functions in the orthonormal Walsh basis gives

```math
\begin{aligned}
\langle v,JH(A)v\rangle
&\ge (1+K)\|\mathbb E v\|^2-\mathbb E\|v\|^2\\
&\ge (1+K)q^2-q .
\end{aligned}
```

Here $`\langle\psi,\mathbb E v\rangle=q`$ and $`\mathbb E\|v\|^2\le q`$. This proves the lemma for arbitrary fractional scores.

**Limit.** Suppose $`m,b\to\infty`$ with $`b/\sqrt m\to\beta\gt0`$ and fixed $`D`$. At fixed $`r_0,\varepsilon`$ the right side tends to zero and the argument of $`\cosh`$ tends to

```math
c(1-\varepsilon)\beta\left(\frac{2r_0}{r_0^2-1}\right)^{1/2} .
```

Apply the quadratic bound, then send $`\varepsilon\downarrow0`$ and $`r_0\downarrow D`$. With $`G(y)=1/(1+\cosh y)`$ this gives

```math
\limsup q\le G\left(c\beta\left(\frac{2D}{D^2-1}\right)^{1/2}\right).
```

The order of limits keeps the geometric series convergent. The estimates are uniform in every cube map with the same parameters, so the positive root of the finite quadratic also bounds averages over such maps.

## Two auxiliary count distributions

Write $`x_s=(2s-n)/k`$ and let $`m_n(x_s)`$ be the mean of $`f_S`$ on the uniform layer $`|S|=s`$. Auxiliary distributions average **the same code** in different ways. They supply no routing labels and do not modify the physical mask law.

For a variance parameter $`v\in\{1,1/2\}`$, randomly permute all sites, then make $`vn`$ singletons and $`(1-v)n/2`$ pairs. These are integers because $`4`$ divides $`n`$. Each singleton bit selects survival or loss. Each pair bit chooses which of its two sites survives. There are $`m=(1+v)n/2`$ independent fair bits. The count has distribution

```math
s\ \sim\ (1-v)n/2+\mathrm{Bin}(vn,1/2).
```

Averaging the permutation makes the mask uniform given its count. The coordinate $`x_s`$ converges in law to a centered normal of variance $`v`$.

For each fixed permutation, antipodal masks are disjoint. Condition on the sequence of coordinates visited in the walk $`JA^j`$. A coordinate visited an even number of times contributes no intersection. At an odd-visited singleton the two survival bits agree, so the factor in $`2^{|S\cap T|}`$ is equally likely to be one or two, averaging $`3/2`$. An odd-visited pair always contributes two. The starting bits are independent given the walk, so these factors multiply in expectation.

Charging that factor at **every** visit can only increase the product. Each step chooses a coordinate independently, hence the expected cost is at most $`D^j`$ with

```math
D=\frac{(3/2)vn+2(1-v)n/2}{m}
=\frac{2+v}{1+v}.
```

The vector overlap bound now proves the hypothesis with $`b=k`$. Since $`k/\sqrt m=\sqrt{2/(1+v)}`$, the limiting upper bound on this auxiliary mean is

```math
U_v=G\left(c\left(\frac{4D}{(1+v)(D^2-1)}\right)^{1/2}\right).
```

The fair cube gives $`U_1\approx0.32366271`$. The mixed cube gives $`U_{1/2}\approx0.31824804`$. Neither number directly bounds the average at the physical survival probability.

## One count at a time

For a specified count $`s`$, freeze $`(2s-n)_+`$ survivors and $`(n-2s)_+`$ losses, where $`z_+=\max(z,0)`$. Pair the remaining sites and choose one survivor per pair as before. Random permutation makes the resulting mask uniform on this layer. The frozen survivors contribute the entire antipodal intersection. Each walk step costs at most two, so

```math
m=\min(s,n-s),\qquad
b=k-(2s-n)_+,\qquad D=2 .
```

Along any sequence $`x_s\to1-u`$ with fixed $`u\gt0`$, we have $`m/n\to1/2`$ and $`b/k\to\min(1,u)`$. The lemma applies eventually and gives

```math
\begin{aligned}
\limsup m_n(x_s)&\le C(u),\\
C(u)&=G\left(c\sqrt{8/3}\min(1,u)\right).
\end{aligned}
```

No claim at $`x_s=1`$ is needed. The sequential estimate is uniform on compact intervals of $`u\gt0`$ up to an error tending to zero, by compactness and continuity of $`C`$.

## Returning to the physical law

Take a subsequence realizing the upper limit of the physical scores. Extend the layer means to cells of width $`2/k`$ centered at $`x_s`$, zero outside the cells. A further subsequence converges weakly against all integrable test functions to some $`0\le m(x)\le1`$ by weak-star compactness and separability of $`L^1`$. The binomial local central limit theorem on compact intervals and tight tails turn the physical score into the integral of $`m`$ against the normal law of mean $`1/2`$ and variance one. The fair and mixed scores use the centered normals of variance $`v`$. Their integrals are at most $`U_v`$. The layer bound gives $`m(1-u)\le C(u)`$ almost everywhere for $`u\gt0`$.

Pair $`s`$ with $`n+k-g-s`$ for $`g=\lceil\sqrt{k}\rceil`$. Within any bounded central window these counts admit uniform masks with intersection $`k-g`$, using a prefix and suffix of a random ordering. The scalar sum bound gives at most $`1+2^{-g}`$. The small shift $`2g/k`$ disappears in the limit by continuity of translations of integrable test functions. Thus $`m(1-u)+m(1+u)\le1`$ almost everywhere. Taking $`g=0`$ would leave an error of one.

For clarity, let $`\varphi_v`$ denote the centered normal density of variance $`v`$ and $`\varphi=\varphi_1`$. Subtracting the two auxiliary scores with weights $`0.3,0.2`$ leaves a density

```math
w(x)=\varphi(x-1/2)-0.3\varphi(x)-0.2\varphi_{1/2}(x).
```

It is positive for $`x\ge1`$ since $`\varphi(x-1/2)\ge\varphi(x)`$ and $`\varphi_{1/2}(x)\le\sqrt2\,\varphi(x)`$. At the reflected pair $`1\pm u`$, replacing the upper score by one minus the lower score can only raise the weighted sum. Relative to passing exactly above one, the gain is at most $`C(u)[w(1-u)-w(1+u)]_+`$. Consequently

```math
\begin{aligned}
\limsup_k F_k^\star
&\le \Phi(-1/2)+0.3[U_1-\Phi(-1)]\\
&\quad+0.2[U_{1/2}-\Phi(-\sqrt2)]\\
&\quad+\int_0^\infty C(u)[w(1-u)-w(1+u)]_+\,du\\
&\lt 0.410914 .
\end{aligned}
```

The [reflected Gaussian comparison and numerical certificate](https://github.com/GoGoKo699/Quantum-Erasure-Crossover/blob/main/science/window.md) justify the final strict inequality. The weights are feasible choices. Optimizing this bound and deciding whether a single encoder can beat the lower endpoint are different questions.

[Next, when is the random-code threshold sharp?](restricted.md) · [Verification](../verification/README.md)
