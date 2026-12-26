# Learning the quantum erasure bound

A receiver knows which carriers went missing. Could unusually good recovery after many erasures make up for occasional failure after just a few? The key result limits that trade, which in turn fixes the largest log message dimension to within a bounded error.

Start with [two carriers and one logical qubit](BRIDGE.md). The example follows the data, the flags and a final Bell test. Then a nine-site counting example and a three-row calculation explain why the trade has a coefficient strictly below one.

The [30 milestones](MILESTONES.md) follow the argument from the experiment to the scope of the theorem. The [textbook bridge](BRIDGE.md#reading-watrous-in-this-example) points to four passages in John Watrous's *The Theory of Quantum Information* and translates the fidelity convention.

## Where to follow the mathematics

- [Model and theorem](../science/model.md) give the resources, score and fixed-error regime.
- [Loss layers](../science/layers.md) relate two decoders through their common survivors and the spectrum of disjoint averaging.
- [Threshold proof](../science/threshold.md) weights those comparisons, controls the tail and derives the size and stability bounds.
- [Consequences](../science/consequences.md) separate the ordinary coding result from its application without a shared frame.

See [research sources](../references/RELATED_WORK.md) for the origin of the proof ingredients and [verification](../verification/README.md) for reproducible finite examples.
