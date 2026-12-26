# From a Bell test to a bound on message size

[Learning guide](README.md) · [Milestone map](MILESTONES.md) · [Formal model and theorem](../science/model.md)

Suppose a receiver knows exactly which carriers vanished in transit. Can good recovery after many losses compensate for imperfect recovery after just a few? Start with a code small enough to see both the flags and the actual output.

## Two carriers and one logical qubit

Keep a reference qubit R and prepare R and a data qubit in the Bell state (|00⟩ + |11⟩)/√2. Send the data as carrier 1 and a spare qubit in state |0⟩ as carrier 2. Here n = 2, the local dimension d = 2 and the target dimension M = 2. Each carrier is erased independently with probability p = 1/4.

The receiver returns carrier 1 if it survived and prepares |0⟩ otherwise. An observer tests R and the returned qubit jointly by projecting onto the original Bell state. The receiver never gets R.

If carrier 1 survives, the test passes with certainty. If it vanishes, R is maximally mixed. With a fixed replacement, the pair is an equal mixture of |00⟩ and |10⟩. The first passes with probability 1/2 and the second with probability zero. The resulting score is 1/4, even though the entanglement is gone.

| Erased set T | Pattern probability | Bell pass probability |
| --- | ---: | ---: |
| Neither | 9/16 | 1 |
| Carrier 1 | 3/16 | 1/4 |
| Carrier 2 | 3/16 | 1 |
| Both | 1/16 | 1/4 |

Given one erasure, each position is equally likely. The conditional score is F₁ = (1/4 + 1)/2 = 5/8. Weighting the three counts gives

> (9/16) × 1 + (6/16) × (5/8) + (1/16) × (1/4) = 13/16.

The failure probability for this test is 3/16. The receiver knows when the data carrier is missing, but a Bell pass does not certify that the receiver knew how to recover the data exactly.

Write the message size in base d as n−2h. Here it is one qubit, so h = 1/2 and H = ⌊h⌋ = 0. A rule that passes only through H losses would score 9/16. Our code gains 4/16 above H and loses nothing below or at H. This is a finite illustration of the [comparison with a step](../science/threshold.md). The large-block theorem allows an error in that comparison.

## Reading Watrous in this example

The educational source is John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), 2018 pre-publication copy. The page numbers below are printed page numbers. These short passages supply the quantum operations used here.

- [§2.1.3, p. 67](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=75) describes reductions and purifications. Tracing out a lost carrier means calculating the state of the registers that remain. A purification keeps an extra register in the mathematical description while leaving it inaccessible to the receiver.
- [§2.2.2, Corollary 2.27(5), p. 89](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=97) gives the isometry in equation (2.130). For a fixed T, Watrous's input space is the survivors, the output space is the recovered M-dimensional register, and Z is discarded. His A becomes the decoder isometry for T. His star on A is the adjoint, written † here.
- [§2.3.1, Definition 2.34, p. 101](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=109) gives the probability rule (2.201). Take the two measurement operators to be the Bell projector B and I−B. For joint output state ρ, the probability of passing is Tr(Bρ).
- [§3.2.1, Proposition 3.13, p. 142](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=150) gives the pure-target formula (3.80). With v the normalized Bell vector and B = vv†, Watrous's F(ρ,B) equals √Tr(Bρ). In the lost-data branch his fidelity is 1/2. We average its **square**, 1/4, when computing the layer score.

## Putting the tests on one state

Think of asking, before loss, how likely the test would be to pass **if** a given set T were erased. A measurement effect P_T gives that probability by its expectation in the original state. Moving a test back through an isometry U replaces B by U†(B ⊗ I)U, with the identity covering discarded output. Identities also cover lost inputs. The reference passes through unchanged.

For loss of carrier 2 the effect is the Bell projector on R and carrier 1, tensored with the identity on carrier 2. For loss of carrier 1 the receiver always returns |0⟩. Inserting |0⟩ on the output side of the Bell projector leaves **half** the projector onto |0⟩ on R, with identities on both carriers. Its expectation is (1/2) × (1/2) = 1/4. This operator is an effect between zero and I, even though squaring it changes it.

This is the transition from textbook operations to the [overlap proof](../science/layers.md). For two disjoint loss sets of sizes t and s, the decoders have n−t−s common carriers. Expanding over their joint basis and using the two Bell normalizations bounds the product of the effects by the common dimension divided by M in operator norm. Only one pattern occurs in an actual run.

## Why the fraction is four sevenths

Consider nine sites and mark site 1. Average a function that equals one when a four-set T contains the mark and zero otherwise. Its mean is 4/9. Now first pick a two-set S and insist T avoid S.

- If S includes the mark, no allowed T contains it.
- Otherwise T takes four of the seven available sites, so its conditional chance of including the mark is 4/7.

Averaging over S gives (4/7) × (1−2/9) = 4/9. Replacing 4/7 by 4/9 would give only 28/81. This example isolates the cost of conditioning on disjointness. It is a calculation on sets, with no claim that a code realizes these indicators.

The [two-size proof](../science/layers.md) gets precisely the coefficient t/(n−s) for the deficit 1−Fₛ, plus overlap errors. It first controls the mean of the vectors P_T ψ on one layer, then the variation left after disjoint averaging. Near the typical count np, the coefficient approaches p/(1−p).

## Three high counts and two low counts

Take p = 1/4 again, now in a large block. The limiting coefficient is 1/3. Choose α = 2/3, between 1/3 and one. Match high count H+j to low count H−ℓ by placing successive intervals of length 2/3 into unit bins numbered ℓ = 0, 1, … . Each row records what fraction of its interval lies in each bin.

| High count | Interval | Weight at H | Weight at H−1 |
| --- | --- | ---: | ---: |
| H+1 | [0, 2/3) | 1 | 0 |
| H+2 | [2/3, 4/3) | 1/2 | 1/2 |
| H+3 | [4/3, 2) | 0 | 1 |

Each row sums to one. Each column sums to 3/2. After multiplying by the limiting coefficient 1/3, each deficit is used with coefficient only 1/2. The low counts stay closer to H than the high counts do, so the sum of paired counts grows above 2h and the overlap errors decay.

The [threshold proof](../science/threshold.md) shows why this survives actual binomial weights throughout a growing central window. It uses a separate fixed-count result of Wilde farther out. Together these bounds show that above-threshold gains X can cover at most a fixed fraction of below-threshold deficits Y, up to an error of order 1/√n.

## From one count to the theorem

A count near a fixed interior quantile has probability of order 1/√n. A bounded change in the threshold can therefore compensate for an error of that order. Increasing h by one lowers the size by two logical carriers, or twice the base-two logarithm of d in qubits. This gives the upper bound at bounded precision. A separate random coding bound supplies the matching lower bound. For a feasible code that close to optimal, the strict bound on the coefficient of Y forces both Y and X to be small separately.

The [research sources](../references/RELATED_WORK.md) identify the imported estimates. The [consequences](../science/consequences.md) explain how the upper bound applies when a common rotation is unknown and which construction is needed to attain it. The [finite checks](../verification/README.md) test the disjointness and weighting calculations and work through a five-qubit code.

## When the number of logical qubits grows

The fixed-loss calculation needs room between the slope p/(1−p) and one. Now set k = 2r, n = k² and take **survival** 1/2 + 1/(4k). The erasure probability used in the slope above is now 1/2 − 1/(4k). The [growing-message proof](../science/window.md) uses p for survival. The slope tends to one. There is no fixed choice of α that still works for all large k.

Send k logical qubits through the n qubit carriers. Their Bell target has dimension M = 2ᵏ. Write S for the surviving positions, the complement of the earlier erased set T. The threshold of (n−k)/2 losses becomes (n+k)/2 survivors. The [one-code argument in Quantum-Erasure-Crossover](https://github.com/GoGoKo699/Quantum-Erasure-Crossover/blob/main/science/window.md) reaches limiting success at least Φ(−1/2), about 0.308538, where Φ is the standard normal distribution function. Opposite-quantile survivor counts give an upper limit of one half. A better bound comes from keeping the vectors behind the individual probabilities.

## Two bits and four masks

For n = 4 and k = 2, group the qubits into pairs (1, 2) and (3, 4). Let one bit choose a survivor in each pair. The four equally likely masks in this example are an auxiliary distribution. The actual channel can also deliver both members of a pair or neither.

| Bits | Survivors | Common survivors with 00 | Bound on the absolute inner product with the vector for 00 |
| --- | --- | ---: | ---: |
| 00 | 1, 3 | 2 | 1 |
| 01 | 1, 4 | 1 | 1/2 |
| 10 | 2, 3 | 1 | 1/2 |
| 11 | 2, 4 | 0 | 1/4 |

Each entry in the last column divides the dimension of the shared qubits by the target dimension four. Start at 00 and complement both bits. Flipping one random bit after that moves from 11 to 01 or 10. The inner product bound doubles. If a bit is flipped twice the two flips cancel, so charging a factor of two for every visit is safe.

The [cube proof](../science/window.md) repeats this comparison from **every** starting string. Watrous’s isometry and measurement rules give a whole family of vectors Pψ, one for each decoder and all with the same ψ. The component of their average along ψ equals the mean Bell score. A weighted sum of the comparisons singles out that average. Some weights are negative, so the proof also bounds the sum of their absolute contributions. This is where the full family gives more information than the separate inequalities on pairs of scores.

The paired example keeps the survivor count fixed. Allowing some bits to switch one site on or off instead gives distributions with different count fluctuations. Permuting the sites makes masks uniform within each count. The [weighted comparison](https://github.com/GoGoKo699/Quantum-Erasure-Crossover/blob/main/science/window.md) uses all these constraints to put the upper limit for the actual channel below **0.410914**.

## Which codes meet the benchmark?

For stabilizer encoders the reduced states on the survivors and on the reference with the survivors have equal nonzero eigenvalues **within each state**. This controls how high the Bell score can be in terms of coherent information, the entropy of the survivors minus their joint entropy with the reference. High values force the corresponding masks to have many common positions. Counting those masks gives a matching upper bound of Φ(−1/2) in the limit, even with o(k) additional Pauli rotations in the stated preparation model.

The [restricted converse](../science/restricted.md) also works when the information fluctuations at a given mask have variance o(k²) on average. The flag record alone gives no such guarantee. A bit sent alongside the data can distinguish a branch carrying the input from one carrying only noise. Even at a fixed mask where the bit arrives, the branches can have very different information. This explains why the unrestricted question remains open.
