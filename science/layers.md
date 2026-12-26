[Science](README.md) · [Model](model.md) · [From counts to capacity](threshold.md)

# How two loss counts constrain each other

Write $`F_t`$ for the mean Bell probability of one fixed code when exactly $`t`$ of the $`n`$ carriers are erased. Let $`M`$ be its logical dimension. The argument applies to generation and transmission. It uses the same encoded state for every pattern.

**Two-count inequality.** Take any real $`h`$ satisfying $`M\ge d^{n-2h}`$. For integers $`1\le s,t\lt n/2`$,

```math
F_t\le \frac{t}{n-s}(1-F_s)
       +2d^{2h-t-s}+d^{h-t}.
```

The useful case has $`t\gt h`$ and $`s\lt h`$ with $`t+s`$ sufficiently above $`2h`$. The coefficient is strictly below one. Its distance from one gives room to combine many such inequalities.

## Two recoveries on one space

Purify the state on reference and carriers to a unit vector $`\psi`$. The purifying register is untouched. For each lost set $`T`$, pull the final Bell test back through the decoder. This defines a positive contraction $`P_T`$ on the common input space, acting as identity on the lost carriers and purification. In particular,

```math
f_T=\langle\psi,P_T\psi\rangle,\qquad
\|P_T\psi\|^2\le f_T .
```

Two different choices of erasures specify alternative experiments. We compare their effects on this space without trying to execute both decoders.

**Overlap.** Suppose the survivors for two patterns are $`AC`$ and $`BC`$, with $`C`$ their common subsystem of dimension $`c`$. Suppress systems lost in both cases. Then

```math
\|P_TP_S\|\le c/M .
```

This Bell-test bound is an ingredient of earlier converses. Here is a derivation for general channels. Use decoder isometries $`U:AC\to L A'`$ and $`W:BC\to L B'`$ with $`\dim L=M`$. Contract the output and reference against the normalized Bell bra to form

```math
V_T=(\langle\phi_M|_{RL}\otimes I_{A'})(I_R\otimes U).
```

Extend it by identity on $`B`$, and define $`V_S`$ analogously, with identity on $`A`$. These are contractions with $`P_T=V_T^\dagger V_T`$. Fix a basis of the common input. Write $`U_j a=U(a\otimes |j\rangle)`$ and define $`W_j`$ the same way. Contracting the two copies of the reference gives a single sum over the logical label. Expanding the common system in its basis now gives, up to permutations of factors,

```math
V_T V_S^\dagger
=\frac{1}{M}\sum_{j=1}^c
(I_{A'}\otimes W_j^\dagger)(U_j\otimes I_{B'}).
```

The product maps $`A\otimes B'`$ to $`A'\otimes B`$. The first isometry acts on $`A`$ and leaves the other decoder's output environment $`B'`$ unchanged. Each summand before the factor $`1/M`$ has norm at most one. Multiplication by the two outer contractions proves the bound. In particular, disjoint erased sets of sizes $`t,s`$ give $`c=d^{n-t-s}`$, hence overlap at most $`d^{2h-t-s}`$.

To check the normalization, let the output consist of two qubits. Each decoder returns a shared qubit and one private qubit. The common Bell projector has norm one. Contracting the private Bell bras gives a factor of one half times an identity between the two private spaces. The overlap is exactly $`2/4`$.

## Disjoint averaging

Give the family of all $`t`$-subsets the uniform probability measure. Let $`D_{s,t}u(S)`$ average $`u(T)`$ over all $`t`$-sets disjoint from $`S`$. A uniformly random ordered disjoint pair has uniform marginals. Thus the adjoint in these probability norms is $`D_{t,s}`$.

On functions of mean zero, the squared operator norm is

```math
r_{s,t}^2=\frac{st}{(n-s)(n-t)}.
```

To prove it, span the functions on each layer by inclusion indicators $`g_J(T)=\mathbf 1\{J\subseteq T\}`$. Define the degree-$`j`$ space as the span for $`|J|\le j`$, including constants. At degree $`t`$ this is the entire space on the $`t`$-layer. Write $`(a)_j`$ for a falling factorial. Given $`|J|=j`$, direct counting gives

```math
D_{s,t}g_J(S)=\frac{(t)_j}{(n-s)_j}
\sum_{I\subseteq J}(-1)^{|I|}g_I(S).
```

Only the term $`I=J`$ has degree $`j`$. Apply the adjoint. Modulo the previous degree, the product $`D_{t,s}D_{s,t}`$ acts as the scalar

```math
\frac{(t)_j(s)_j}{(n-s)_j(n-t)_j}.
```

For $`j\gt s`$ the image already lies in lower degrees. Self-adjointness makes the scalar action exact on each orthogonal difference of nested spaces. After the constant eigenvalue, the largest value is at degree one, since $`s+t\lt n`$. Centered single-site indicators attain it. Expanding in an orthonormal basis proves the same estimate for Hilbert-space-valued functions.

## Recovering the strict coefficient

Set $`u(T)=P_T\psi`$ and $`a=\|\mathbb E_T u(T)\|^2`$. Then $`\mathbb E_T\|u(T)\|^2\le F_t`$.

First compare two disjoint sets of the **same** size $`t`$. Their averaged inner product is at most $`\delta=d^{2h-2t}`$ by overlap. The averaging operator is self-adjoint and its norm on the centered part is at most $`t/(n-t)`$. Splitting off the mean therefore gives

```math
\begin{aligned}
a-\frac{t}{n-t}(F_t-a)&\le\delta,\\
a&\le\frac tn F_t+\left(1-\frac tn\right)\delta .
\end{aligned}
```

Next use the **two different sizes**. Writing $`D=D_{s,t}`$,

```math
\begin{aligned}
\mathbb E_S\|Du(S)\|^2
&\le a+r_{s,t}^2(F_t-a)\\
&\le c_{t,s} F_t+\delta,\\
c_{t,s}&=\frac tn+\left(1-\frac tn\right) r_{s,t}^2
=\frac{t}{n-s}.
\end{aligned}
```

Finally write $`F_t=\mathbb E_S\langle Du(S),\psi\rangle`$. Split the second vector into $`P_S\psi`$ and $`(I-P_S)\psi`$. The first contribution has absolute value at most $`e=d^{2h-t-s}`$. For the other, Cauchy–Schwarz and $`(I-P_S)^2\le I-P_S`$ give

```math
F_t\le e+\sqrt{(c_{t,s}F_t+\delta)(1-F_s)}.
```

Square the positive part of $`F_t-e`$ to obtain

```math
F_t^2\le [2e+c_{t,s}(1-F_s)]F_t+\delta .
```

For nonnegative $`x,A`$, the inequality $`x^2\le Ax+\delta`$ implies $`x\le A+\sqrt\delta`$. This yields the stated two-count inequality without dividing by a possibly zero fidelity.

## A counting check

Let an indicator be one exactly when the erased set contains site 1. Disjoint sets cannot both pass. For a fixed $`s`$-set missing site 1, the chance a uniformly disjoint $`t`$-set contains that site is $`t/(n-s)`$. At $`n=9,t=4,s=2`$ this gives $`(4/7)(7/9)=4/9`$. Replacing the coefficient by $`t/n`$ would give only $`28/81`$.

The example tests the disjoint-pair calculation. It makes no claim that these indicators are the Bell effects of an encoder for every pair of patterns. See the [exact checks](../verification/README.md) for a physical example.

[Next: combine the comparisons without counting a deficit twice](threshold.md)
