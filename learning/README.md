# Learning the borrowed-bus compiler

How many borrowed qubits does a bus need to apply phases between two data registers and return every borrowed state intact? Start with a one-qubit shift and clock, then see how the circuit pairs two phase factors on one bus register. The lower bound explains why a more general choice of basis-preserving operations cannot use a narrower bus in four passes.

The educational anchor is John Watrous's *The Theory of Quantum Information* (Cambridge University Press, 2018). The [bridge](BRIDGE.md) identifies the relevant sections and works through the one-bit case before introducing the matrix that controls the general resource cost.

| Milestones | What they connect |
| --- | --- |
| [M01](MILESTONES.md#m01-live-registers-and-basis-labels)–[M12](MILESTONES.md#m12-the-complete-compilation-problem) | Registers, reference correlations, coherent controls, modular phase orders, and the hardware contract |
| [M13](MILESTONES.md#m13-one-paired-weyl-register)–[M19](MILESTONES.md#m19-cost-of-the-gate-level-circuit) | Paired Weyl operators, the four-pass construction, bus reuse, and native circuit resources |
| [M20](MILESTONES.md#m20-removing-the-global-phase)–[M27](MILESTONES.md#m27-the-exact-four-pass-width) | The exact converse from scalar commutators to the alternating sum of Smith exponents |
| [M28](MILESTONES.md#m28-the-determinant-bound-for-any-pass-count)–[M30](MILESTONES.md#m30-the-complete-width-and-pass-result) | The unrestricted-pass endpoint, the parity error bound, and the complete scope of the result |

For direct reading, see the [model](../science/model.md), [construction](../science/construction.md), [converse](../science/converse.md), and [robustness analysis](../science/robustness.md). The [verification guide](../verification/README.md) shows how to reproduce the finite circuit checks.
