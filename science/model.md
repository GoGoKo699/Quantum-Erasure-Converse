[Science](README.md) · [Two-count bound](layers.md) · [Threshold proof](threshold.md)

# One code faces every erasure pattern

A sender wants to keep a large system entangled with an untouched reference. The receiver can design a different recovery for every set of surviving carriers. The question is how far this freedom can move the transition between reliable transmission and failure.

## Channel and error

Fix an integer $`d\ge 2`$. A single carrier either arrives intact or produces the orthogonal erasure symbol $`|e\rangle`$. On a density operator the channel acts as

```math
\mathcal E_p(\rho)=(1-p)\rho\oplus p|e\rangle\langle e|.
```

Use the tensor product of $`n`$ copies. The erasure probability $`p`$ lies strictly between zero and one half. The users have no feedback, extra channel or prior shared entanglement. They may agree on the code, use arbitrary finite local workspaces and process their systems collectively.

In **entanglement transmission**, prepare the unit vector

```math
|\phi_M\rangle=M^{-1/2}\sum_{a=1}^M |a\rangle_R|a\rangle_L .
```

A completely positive trace-preserving encoder maps $`L`$ to the carriers. This allows mixed encodings. The reference $`R`$ stays untouched. In the more permissive **entanglement generation** problem, the sender can prepare any state on $`R`$ and the carriers, with $`\dim R=M`$.

Let $`T`$ be the erased set. In that sector the surviving input is the partial trace over $`T`$. Its label identifies the surviving positions. Restrict any joint decoder to this embedded sector. Composition with the sector isometry gives a channel on the survivors. Conversely, these channels can be implemented by reading the orthogonal labels. There are no coherences between the sectors on the channel output.

The output register has dimension $`M`$. For the resulting state $`\rho_T`$ of reference and output, define

```math
\begin{aligned}
f_T&=\langle\phi_M|\rho_T|\phi_M\rangle,\\
F_t&=\binom nt^{-1}\sum_{|T|=t} f_T,\\
b_t&=\binom nt p^t(1-p)^{n-t},\\
F&=\sum_{t=0}^n b_t F_t .
\end{aligned}
```

Thus $`F`$ is the unconditional probability of passing the Bell test. The error is $`1-F`$, using **squared** fidelity with a pure target. Any random choice of an agreed code can be conditioned upon and then averaged. No failure is dropped.

## The coding theorem

Let $`M^\star_{\rm ET}`$ and $`M^\star_{\rm EG}`$ be the largest ranks with $`F\ge1-\varepsilon`$ for the two tasks. At fixed $`d`$, $`0\lt p\lt 1/2`$ and $`0\lt\varepsilon\lt1`$, both obey

```math
\begin{aligned}
\log_2 M^\star &= G_n+O_{d,p,\varepsilon}(1),\\
G_n&=n(1-2p)\log_2 d\\
&\quad+2\sqrt{np(1-p)}\,\Phi^{-1}(\varepsilon)\log_2 d .
\end{aligned}
```

Here $`\Phi`$ is the standard normal CDF. In qubit units the possible deviation from this expression is bounded independently of block length. For an error below one half the quantile is negative. The sign reflects the need to tolerate more than the mean number of erasures. Restricting the rank to powers of two preserves the formula by rounding down in the achievable construction.

## Why the cutoff has a factor of two

If two erased sets of size $`t`$ are disjoint, only $`n-2t`$ carriers are available to both potential receivers. Each wants to reconstruct the same quantum correlations. Recovery becomes constrained when the dimension of that common part falls below the logical rank. This suggests the real threshold

```math
h_M=\tfrac12(n-\log_d M).
```

A code need not have zero success beyond that threshold. The [two-count bound](layers.md) quantifies what the harder counts can gain in terms of failure on easier counts. The [weighted argument](threshold.md) proves the converse for generation. A known random transmission code supplies the lower bound for both tasks.

The same argument gives [stability](threshold.md#stability). For every sequence with $`\log_2 M=G_n+O(1)`$ and $`F\ge1-\varepsilon`$, the probability that the actual binary Bell outcome differs from the prediction “pass exactly when the number of erasures is at most $`h_M`$” is $`O(n^{-1/2})`$. This is an average over the erasures and the measurement.

[Next: compare two decoders on one encoded state](layers.md)
