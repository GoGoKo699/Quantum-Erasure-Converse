# Exact checks for loss layers

Run from the [repository root](../README.md) with Python 3.8 or newer. The program uses only the standard library and was tested with CPython 3.12.16.

```sh
python3 verification/run_all.py
```

The output should match [expected.txt](expected.txt) and end with `All exact checks passed.` A failed check raises an exception and exits with a nonzero status. On systems with `diff`, compare the transcript directly.

```sh
python3 verification/run_all.py | diff -u verification/expected.txt -
```

[The program](run_all.py) uses integers and rational numbers throughout. The displayed load bounds round strictly upward to the next millionth. The comparisons use the full fractions.

## Disjoint loss patterns

The first five lines give the total number of sites and the two loss counts in the order n, t, s. The program constructs the disjointness matrix by enumerating sets. It divides forward and reverse sums by their respective degrees. This difference matters on unequal layers, where the adjoint uses the uniform probability measure on each layer.

For the spectral test, let B denote the integer matrix obtained by applying the forward sum and then the reverse sum. The product z of the two degrees turns B/z into the normalized Gram operator. For each predicted nonconstant root x of B, the program applies the factor B − xI. The product of these factors must equal its value on constants times the projection onto constants. The test checks every column of this identity. Since B is symmetric, this excludes any extra eigenvalue on the centered subspace. A centered indicator of sets containing site 0 attains the largest predicted nonconstant value.

The same indicator gives a separate check of the slope in the [layer inequality](../science/layers.md). For n = 9, t = 4 and s = 2, a disjoint four-set contains site 0 with probability 4/7 when the two-set misses it, and zero otherwise. The overall mean is (4/7)(7/9) = 4/9. Swapping the two layers preserves the squared singular value 8/35 and changes the slope to 2/5. This indicator tests the disjointness argument alone.

## Grouping the binomial weights

For compression α = a/b, divide each unit into b equal pieces and assign groups of `a` consecutive pieces to each high-side row. Counting their destination columns checks the row sums, the column capacity and the support restriction. Each column load includes both the ratio of binomial masses and the slope for that particular pair of layers. The program also sums the two geometric error terms for qubits at an integer threshold, before binomial weighting.

| n | Integer threshold H | Width | Loss probability p | Compression α |
| --- | --- | --- | --- | --- |
| 80 | 20 | 12 | 1/4 | 2/3 |
| 10¹² | np − 10⁶ | 128 | 6/25 | 2/3 |
| 10¹² | np − 10⁶ | 128 | 2/5 | 5/6 |
| 10¹² | np − 10⁶ | 128 | 49/100 | 49/50 |

At n = 80 the program compares every local mass ratio with the full binomial distribution. The larger cases use adjacent ratios. Each peak load must fall below the midpoint λ between p/[(1 − p)α] and 1. The [threshold proof](../science/threshold.md) treats growing windows and the tails beyond them. These finite windows give no universal cutoff in n.

## A five-qubit Bell test

Encode three logical qubits by sending each basis state |abc⟩ to |aaabc⟩. Given the loss flags, the decoder keeps one survivor from each block and uses it to undo the copying operation on any other survivors. It outputs a fixed zero for an empty block. Lost carriers and unused outputs belong to the environment.

The program checks injectivity of this basis map on all 32 physical words for each loss pattern. It sums the matching Bell amplitudes within each environment branch before squaring. An independent prediction multiplies the block fidelities. An intact block contributes 1, a partially lost repetition block contributes 1/2 through dephasing, and a fully lost block contributes 1/4. At p = 1/4 the direct average over patterns and the binomial average over conditional means both give **30589/65536**.

The last check counts row sums of the nonnegative overlap matrix between two Bell contractions, scaled by the logical dimension 8. Reversing the pair checks the column sums. Both are bounded by the dimension of the common survivors, which also bounds the spectral norm of the scaled matrix. The 1,024 ordered pairs include intersecting losses. The general argument for arbitrary decoders belongs to the [layer proof](../science/layers.md).

## Tests near half survival

Run [the cube and stabilizer checks](window.py) with Python 3.10 or newer and the standard library.

```sh
python3 verification/window.py
```

The script enumerates all starting masks and walks of length up to five on seven bits. The intersection after reversing the bits depends on odd visit counts. In a second enumeration with two singletons and one pair, a single extra flip costs **5/3** on average. Charging 3/2 for the paired position would give a false bound. The first two tests use exact integer and rational comparisons.

The program then checks the action of both cube operators on all Walsh characters in dimensions 3, 4, 6 and 8. It distinguishes the constant mode from the bounded interval for other degrees. Finally it checks the entropy sign and intersection inequality on all pairs of masks of the four-carrier code. These finite examples accompany the [analytic comparison](../science/window.md) and [restricted converse](../science/restricted.md). The [separate interval certificate](https://github.com/GoGoKo699/Quantum-Erasure-Crossover/blob/main/verification/window.py) evaluates the resulting Gaussian upper bound.
