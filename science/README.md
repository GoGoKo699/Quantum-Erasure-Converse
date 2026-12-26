# Quantum communication through flagged loss

The same encoder must work when few carriers disappear and when many disappear. A count groups together all loss patterns of one size. The important comparison is between the Bell tests for two counts.

1. [Model and coding theorem](model.md) defines the experiment, the error convention and the predicted cutoff.
2. [Two-count inequality](layers.md) puts the alternative decoders on one state. Averaging over disjoint losses gives the coefficient that constrains high-loss success.
3. [Threshold proof](threshold.md) compares nearby binomial masses, controls distant counts and proves both the bounded remainder and stability.
4. [Consequences](consequences.md) tests the cutoff on four qubits and relates the converse to communication without a shared frame.

The [source comparison](../references/RELATED_WORK.md) identifies which inputs come from the literature. The [verification suite](../verification/README.md) separates the counting identities from a physical coding example.

[Project](../README.md) · [Learning route](../learning/README.md)

## A separate limit near half survival

1. [One code and the opposite-count bound](https://github.com/GoGoKo699/Quantum-Erasure-Crossover/blob/main/science/window.md) give the benchmark for an even number of logical qubits equal to the square root of the carrier count.
2. [A simultaneous comparison](window.md) uses the overlap of recovery tests on an entire cube of survivor masks. Two auxiliary count distributions and a bound at each lower count feed into the [Gaussian calculation](https://github.com/GoGoKo699/Quantum-Erasure-Crossover/blob/main/science/window.md#a-signed-comparison-of-three-gaussian-laws).
3. [When the benchmark is exact](restricted.md) treats concentrated information spectra and stabilizer preparation with few extra Pauli rotations. The decoder remains unrestricted.
