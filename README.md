# Quantum Dirty Bus Phase Compilation

**How many borrowed qubits does a four-pass bus need to apply a layer of Ising phases?** The answer depends on the orders of the phase matrix's Smith invariants. A circuit that pairs the invariant factors attains the lower bound and returns every bus qubit, including its correlations with an external reference.

The input is a known matrix $`J`$ modulo $`2^m`$ and two live quantum registers with computational labels $`x`$ and $`y`$. The target multiplies each component by $`\exp(2\pi i x^{\mathsf T}Jy/2^m)`$. Each pass uses one data register as a computational-basis control on the shared bus. There are no direct gates between the data registers.

| Available passes | Minimum borrowed qubits for nonzero $`J`$ |
| --- | --- |
| Four alternating passes | $`e_1+e_3+e_5+\cdots`$ |
| Unrestricted pass count | $`e_1`$ |

Here $`2^{e_1}\ge 2^{e_2}\ge\cdots`$ are the nonzero Smith invariant orders. For example, three independent order-eight phases have $`(e_1,e_2,e_3)=(3,3,3)`$. They need six borrowed qubits in four passes. Eight passes suffice with three. When the target is a layer of signs with binary matrix rank $`r`$, the four-pass minimum is $`\lceil r/2\rceil`$. Saving even one qubit then forces half-diamond error above $`1/8`$.

## Run the circuit

1. Reduce the explicit coupling matrix to Smith form over $`\mathbb Z/(2^m)`$. Store the resulting linear coefficients as classical gate parameters.
2. Pair the nonzero factors in descending order. Allocate one borrowed register per pair with width equal to the larger exponent. Use its clock and shift operations to carry both factors.
3. Execute the four alternating passes and return the bus. Compile shifts using the Fourier basis and clocks using controlled bit rotations. The circuit uses no initialized ancillas, measurements, or resets.

See the [circuit and gate count](science/construction.md), or run the [compiler and exact checker](verification/README.md).

## Read the science

| Question | Source |
| --- | --- |
| Which operations and resources define the architecture? | [Model and results](science/model.md) |
| How do the two ends of the width–pass tradeoff follow? | [Exact lower bounds](science/converse.md) |
| What if inverse-paired passes can change the data basis? | [Inverse-paired model](science/inverse-paired.md) |
| How much width can approximation save for sign phases? | [Finite-error lower bound](science/robustness.md) |
| Which parts follow from existing bus and Pauli constructions? | [Related work](references/RELATED_WORK.md) |

Start with the [scientific overview](science/README.md). The [learning route](learning/README.md) connects the mathematics to Watrous's *The Theory of Quantum Information* through [30 milestones](learning/MILESTONES.md). The [reading guide](llms.txt) provides direct routes to the important definitions and results.

## Purpose and contact

This repository records the research and supports the author's self-directed learning. For discussion or potential collaboration, contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
