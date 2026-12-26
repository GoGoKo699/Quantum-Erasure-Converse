# Thirty milestones in quantum erasure coding

[Learning guide](README.md) · [Worked examples and textbook bridge](BRIDGE.md) · [Theorem](../science/model.md)

The first **10 milestones** build the experiment and its statistical benchmark. The remaining **20** compare the same code across many loss patterns. At fixed loss, the comparison between two counts is strong enough to locate a quantile. As survival approaches one half, we need to compare an entire family of Bell tests and identify which encoders admit a sharper conclusion. Each entry names the ideas it builds on and points to the relevant calculation.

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

### M21 · Does the weighted sum retain a strict advantage?

Combine M07, M12 and M19–M20. The paired counts sum to at least 2h + (1−α)j − 2, so the overlap errors form a summable geometric tail. Over the central window of order log² n, the paired probability ratios approach one uniformly. Wilde’s estimate and a binomial tail bound control the remaining high counts. This leaves X ≤ λY + O(1/√n) for a fixed λ below one.

[Pair weights and distant counts](../science/threshold.md) · [External hypotheses](../references/RELATED_WORK.md)

### M22 · Why does one count set the precision?

Use M07–M10 and M21. A constant shift below the normal quantile absorbs the approximation error and excludes every rank above the trial size. In the other direction, the Haar coding bound has a geometric error below the cutoff. Averaging over masks before fixing the code gives a matching bounded remainder in log dimension.

[Quantile inversion](../science/threshold.md#quantile-inversion) · [Coding bound](../references/RELATED_WORK.md)

### M23 · Which guarantees follow from this precision?

Use M21–M22 to bound Y and then X separately for feasible codes within bounded distance of the Gaussian size. Individual patterns can still surprise us, as in M05. The identity rotation also gives the upper bound for codes required to work in every frame. Attainment uses a separate singlet construction, allowing unused carriers and counting rejections in the heralded version.

[Weighted stability](../science/threshold.md#stability) · [Finite examples and reference frames](../science/consequences.md)

### M24 · What changes near half survival?

Revisit M08 and M19 with k = 2r logical qubits, n = k² physical qubits and survival 1/2 + 1/(4k). The fixed-loss slope approaches one. Count survivors s instead of losses. The threshold s = (n+k)/2 is half a limiting standard deviation above the mean. Explain why one random Clifford code can be fixed after averaging and why pairing opposite quantiles alone allows every score to be one half.

[Change of variables](BRIDGE.md#when-the-number-of-logical-qubits-grows) · [Benchmark and pair bound][crossover]

### M25 · What does a whole cube of masks reveal?

Return to M11–M15. Assign each binary string a survivor mask and its vector Pψ. Compare the string with its complement after j random bit flips. The same vector participates in many comparisons. Explain why the squared norm of the mean vector bounds the square of the average score from above, even for fractional scores.

[Simultaneous comparison](../science/window.md) · [Two-bit example](BRIDGE.md#two-bits-and-four-masks)

### M26 · How can a signed sum distinguish the mean?

Use M14 and M25 to separate constant functions from products of bit signs. The complement changes the sign of odd degrees. The random flip has a different eigenvalue at each degree. The filter increases the constant mode while keeping all other modes bounded. Control the sum of absolute coefficients against the walk costs before using any cancellation.

[Filter and coefficient bound](../science/window.md)

### M27 · Why use several distributions of masks?

Use M06 and M25–M26 to compare a fair choice per site, a mixture of single sites and pairs, and a fixed count with frozen positions. A pair always contributes one survivor. Random permutation makes each conditional layer uniform. Explain why each resulting cap constrains the same scores even though the actual channel has a different count law.

[Auxiliary cubes](../science/window.md) · [Using the caps][crossover]

### M28 · Why is the benchmark sharp for stabilizer encoders?

Combine M08, M12 and M24. High coherent information forces masks to intersect, so a diameter bound limits how many can qualify. Flat spectra on both the joint and survivor supports turn a fractional Bell score into an information constraint. Track the cost of losing one stabilizer generator per extra Pauli rotation and explain why o(k) such rotations still give the same limiting optimum.

[Intersections and stabilizer spaces](../science/restricted.md)

### M29 · Can concentration replace flat spectra?

Use M03 and M28. In the spectral comparison, the conditional mean is coherent information. A tail bound controls the average score if the mean conditional variance is o(k²). Explain how a transmitted branch bit can leave fluctuations of order k in the information even for a known mask. Independent erasures alone do not supply the variance hypothesis.

[Testing inequality and examples](../science/restricted.md)

### M30 · What is known for an arbitrary encoder?

Synthesize M21–M29. At fixed loss the strict slope gives bounded uncertainty in log size and weighted stability. For the growing message near balanced loss, the simultaneous comparison and reflected weights put the unrestricted limiting upper envelope below 0.410914. The benchmark Φ(−1/2) is attainable and sharp under the restrictions above. Whether a general encoder can beat it by a constant remains open.

[Fixed-loss statement](../science/model.md) · [Universal estimates](../science/window.md) · [Restricted sharpness](../science/restricted.md) · [Weighted conclusion][crossover]

[crossover]: https://github.com/GoGoKo699/Quantum-Erasure-Crossover/blob/main/science/window.md
[reductions]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=75
[channel]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=97
[measurement]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=109
[fidelity]: https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=150
