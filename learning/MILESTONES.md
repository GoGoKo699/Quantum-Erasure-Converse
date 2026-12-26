# Thirty milestones in quantum erasure coding

[Learning guide](README.md) · [Worked examples and textbook bridge](BRIDGE.md) · [Theorem](../science/model.md)

The first **10 milestones** build the experiment and its statistical benchmark. The remaining **20** explain the main difficulty. A decoder can work on some patterns and fail on others, even at the same loss count. Bounding what it can gain across counts takes both an operator argument and a probability argument. Each entry names the ideas it builds on and points to the relevant calculation.

## Background and preliminaries

### M01 · What survives an erasure?

A carrier has d distinguishable basis states. With probability p it leaves an orthogonal flag in place of its quantum state. Start by distinguishing the position information available to the receiver from the quantum information lost to the environment.

[Erasure channel](../science/model.md) · [Watrous §2.1.3 on removing registers][reductions]

### M02 · Why keep half a pair?

Starting from M01, imagine sending half of a maximally entangled pair of dimension M. The untouched half R lets an observer test whether quantum correlations survived, even when the receiver can reproduce the right distribution of classical labels.

[Communication task](../science/model.md) · [Two carriers](BRIDGE.md#two-carriers-and-one-logical-qubit)

### M03 · Which probability measures success?

Use M02 to identify the projector onto the original pair. Its expectation is the square of Watrous's fidelity with this pure target. This fixes the meaning of the error tolerance ε before any averaging.

[Watrous §2.3.1][measurement] · [Proposition 3.13][fidelity] · [Score](../science/model.md)

### M04 · Which operations are available?

Combine M01 and M02. The encoder acts before the erasures, while the receiver can choose a decoding channel after seeing the flags. An isometry followed by discarding an auxiliary register represents even a noisy decoder. That representation will allow different decoders to be compared.

[Watrous Corollary 2.27][channel] · [Resources](../science/model.md)

### M05 · Can equal numbers of losses give different scores?

Apply M03 and M04 to the two-carrier example. Losing the idle qubit leaves the pair intact. Losing the data qubit leaves a Bell score of 1/4 after a fixed replacement. This distinction explains why the proof starts from individual patterns.

[Pattern scores](BRIDGE.md#two-carriers-and-one-logical-qubit) · [Five-qubit example](../verification/README.md#a-five-qubit-bell-test)

### M06 · Where does uniformity enter?

Given M01 and M05, condition on exactly t erasures. Independence with a common p makes the erased set uniform among t-subsets. Its average score Fₜ can therefore be weighted by the binomial mass bₜ even for an asymmetric code.

[Layer averages](../science/model.md) · [Worked average](BRIDGE.md#two-carriers-and-one-logical-qubit)

### M07 · What scale does the loss count fluctuate on?

From M06, the count has mean np and standard deviation √(np(1−p)). For fixed interior p, one count within a fixed number of standard deviations typically carries probability of order 1/√n. This is the precision needed to locate a quantile to within a bounded number of counts.

[Binomial estimates](../science/threshold.md)

### M08 · Why measure the message in base d?

Use M02 and M04 to read log base d of M as a number of logical carriers. Write this size as n−2h. Two disjoint losses of size h, when h is integral, leave n−2h carriers common to the two receivers. This dimension comparison suggests a threshold.

[Size parameter](../science/model.md) · [Common survivors](../science/layers.md)

### M09 · How can a code outperform a step at the threshold?

Combine M06 and M08. Set H = ⌊h⌋. Compared with a rule that always passes through H losses and always fails above H, a code gains weighted success X above H and loses weighted success Y at or below H. The difference X−Y determines its advantage.

[Benchmark and deficits](../science/threshold.md) · [Numerical example](BRIDGE.md#two-carriers-and-one-logical-qubit)

### M10 · What must a fixed-error theorem settle?

Bring together M03 and M07–M09. For fixed d, 0 < p < 1/2 and 0 < ε < 1, the threshold should lie near the 1−ε quantile. Simply leaving a growing number of central counts undecided can cost a growing number of logical carriers. The question is how tightly one can control the total gain.

[Theorem](../science/model.md) · [Earlier bounds](../references/RELATED_WORK.md)

## Narrative and innovation

### M11 · How can different decoders be tested on one state?

Use M03–M05. Purify the encoded state once and pull each Bell test back through its own decoder, acting as the identity on unused registers. The resulting effects P_T all act on the same state ψ. Their products can be studied without physically running both decoders.

[Decoder effects](../science/layers.md) · [Worked pullback](BRIDGE.md#putting-the-tests-on-one-state)

### M12 · Why do common survivors bound overlap?

Combine M08 and M11. Each common basis label contributes a contraction to the overlap calculation, with a factor 1/M from the two normalized Bell vectors. For disjoint losses of sizes t and s the bound falls geometrically once t+s exceeds 2h.

[Overlap calculation](../science/layers.md) · [Attribution](../references/RELATED_WORK.md)

### M13 · How are two different loss counts coupled?

Use M06 and M12. Choose an s-set S uniformly, then average over disjoint t-sets T. The resulting T is uniform on its layer. With uniform averages defining both inner products, reversing the sampling order gives the adjoint of the averaging operator D.

[Disjoint averaging](../science/layers.md)

### M14 · What information survives this averaging?

Build on M13. Separate the constant part from fluctuations. Indicators of containing a fixed set organize the fluctuations by degree. Counting and inclusion–exclusion show that degree one gives the largest nonconstant singular value for positive t,s below n/2. The same bound works coordinate by coordinate for vectors.

[Spectrum](../science/layers.md) · [Finite matrices](../verification/README.md)

### M15 · What controls the constant part?

Combine M11–M14 on a single layer. The vectors P_T ψ have mean squared length at most Fₜ because each effect satisfies P_T² ≤ P_T. Their small inner products on disjoint pairs, together with the fluctuation bound, limit the squared length of their mean. Keeping these two quantities distinct is essential.

[Same-size estimate](../science/layers.md)

### M16 · Why does the denominator become n−s?

Apply M14 and M15 to different sizes. The constant part persists, while the squared norm of the centered part contracts by at most ts/((n−t)(n−s)). Combining both terms gives the coefficient t/(n−s) on Fₜ, up to the overlap error.

[Two-size second moment](../science/layers.md)

### M17 · How does success face a deficit?

Use M12 and M16. Split ψ into P_S ψ and its complement. Overlap controls the first term. Cauchy–Schwarz brings in 1−Fₛ from the second. This turns an estimate on vectors into an upper bound on Fₜ in terms of failure at s.

[Two-size inequality](../science/layers.md)

### M18 · Could the coefficient be smaller?

Check M13 and M17 with the family of sets containing one fixed site. For n = 9, t = 4, s = 2, the identity 4/9 = (4/7)(1−2/9) is exact. The coefficient t/n would fail for this disjointness example. Realizability by a quantum code is a separate question.

[Fixed-site calculation](BRIDGE.md#why-the-fraction-is-four-sevenths) · [Checks](../verification/README.md)

### M19 · Why pair counts asymmetrically?

Combine M10, M12 and M17. Equal displacements around H keep the sum of the counts fixed, so the overlap estimate does not improve. The slope near the mean tends to p/(1−p), below one. This permits a smaller displacement on the low side.

[Choice of compression](../science/threshold.md)

### M20 · How can several high counts share one low count?

Use M19 to choose α strictly between that slope and one. Split an interval of length α across unit bins and normalize by α. Each high count receives total weight one, and each low count is used with total weight at most 1/α.

[Three rows by hand](BRIDGE.md#three-high-counts-and-two-low-counts) · [Pairing weights](../science/threshold.md)

### M21 · Why do the overlap errors stay bounded in sum?

Combine M12 and M20. At displacement j above H, the opposing displacement is less than αj. The sum of counts therefore exceeds 2h by at least (1−α)j−2, allowing for rounding. A geometric series controls the errors even as the number of pairs grows.

[Error summation](../science/threshold.md)

### M22 · Does the binomial weighting spoil the gain?

Use M07 and M19–M21. Neighboring probability ratios compound to 1+o(1) over the central window of order log² n. Multiplying the slope by the maximum column weight and these ratios still leaves a bound λ below one for large n.

[Weighted inequality](../science/threshold.md) · [Numerical checks](../verification/README.md)

### M23 · What happens beyond the paired counts?

Use M08 and M10 to translate the rank condition into a gap above the fixed-count threshold. Wilde's fixed-count estimate controls sufficiently distant counts up to a chosen fraction between p and 1/2. Beyond that fraction, the binomial probability itself is exponentially small.

[Tail argument](../science/threshold.md) · [External hypotheses](../references/RELATED_WORK.md)

### M24 · Can gains cancel losses?

Combine M09 and M21–M23. The result X ≤ λY + O(1/√n) leaves at least a fraction 1−λ of the deficit in the upper bound on the total score. This is stronger than controlling X−Y alone.

[Weighted comparison](../science/threshold.md)

### M25 · How does a probability estimate cap the size?

Use M07, M10 and M24. A sufficiently large constant shift of the trial threshold below the normal quantile beats both the comparison error and the normal approximation error. Every rank at least as large as the trial rank then fails the score requirement.

[Converse and quantile inversion](../science/threshold.md)

### M26 · Why is the bound attainable?

Combine M07–M10 with the Haar random code estimate. The low-side failure bound decays geometrically away from the threshold. After binomial averaging a constant shift in the opposite direction suffices, and an average over codes certifies the existence of a code.

[Achievability](../science/threshold.md) · [Source of the coding bound](../references/RELATED_WORK.md)

### M27 · What must nearly optimal codes do?

Combine M24–M26. At a feasible size within a bounded distance of the Gaussian expression, the step benchmark is already within O(1/√n) of the required score. Strict slack thus forces Y and then X to be O(1/√n) separately.

[Weighted stability](../science/threshold.md)

### M28 · How sharp is the interpretation?

Revisit M05, M18 and M27. Weighted stability permits exceptional patterns. The two-carrier code really does beat the exact step benchmark. A bounded remainder leaves open the exact optimum at a particular length and whether the correction converges.

[Finite excess](BRIDGE.md#two-carriers-and-one-logical-qubit) · [Interpretation](../science/consequences.md)

### M29 · What changes without a shared reference frame?

Use M04 and M25–M26. A guarantee for every collective rotation includes the identity, so the ordinary upper bound applies. Matching performance requires a separate invariant construction. Distinguish lengths admitting a singlet from lengths obtained by ignoring extra carriers, and a heralded success guarantee from a Bell score.

[Reference frames and resources](../science/consequences.md) · [Construction source](../references/RELATED_WORK.md)

### M30 · What fixes the final precision?

Synthesize M17, M19, M24–M29. Explain how the strict slope, compressed pairing and distant tail give one-count precision in probability, how matching codes give a bounded remainder in log dimension, and what the stronger stability statement adds. At p = 1/2 the slope reaches one. This argument then loses the room required for compression.

[Full statement](../science/model.md) · [Proof](../science/threshold.md) · [Scope and consequences](../science/consequences.md)

[reductions]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=75
[channel]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=97
[measurement]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=109
[fidelity]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=150
