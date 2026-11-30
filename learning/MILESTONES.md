# Project understanding map

The first **12 milestones** build the prerequisites from live registers and coherent controls through dyadic phase orders and the exact bus-return contract. The remaining **18 milestones** develop the compiler, explain the two converse arguments, then connect the width and pass results to error and verification. The [Watrous bridge](BRIDGE.md) gives the textbook foundations and a worked example.

## Phase I · Background and preliminaries

### M01 Live registers and basis labels

**Central question.** What systems and states are present before the first pass?

**Understanding target.** Identify the two live data registers, their bit-string basis labels, the borrowed bus, and the untouched reference.

**Dependencies and connection.** Opening milestone. Basis labels index a quantum register even when its input is in superposition.

**Read.** [Watrous §§2.1–2.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) · [Model](../science/model.md)

### M02 Tensor factors and joint states

**Central question.** How can a bus have an unknown state even if the complete system is pure?

**Understanding target.** Describe the tensor-factor structure and give an example where the bus alone has a mixed reduced state.

**Dependencies and connection.** M01. Joint states let the return contract include the bus's initial correlations.

**Read.** [Watrous §1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) · [Watrous §§2.1–2.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf)

### M03 Identity action on a borrowed bus

**Central question.** What does it mean to return the bus?

**Understanding target.** State the unitary and channel versions of the target, including identity action on an arbitrary reference.

**Dependencies and connection.** M01–M02. A joint channel contract tests correlations that a bus marginal cannot describe.

**Read.** [Watrous §§2.1–2.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) · [Bridge](BRIDGE.md)

### M04 Relative phase and global phase

**Central question.** When can a scalar be physically observed?

**Understanding target.** Distinguish one scalar multiplying the full unitary from different scalars on different data branches.

**Dependencies and connection.** M01–M03. Coherence lets the compiler imprint a branch phase on the data while returning each bus vector.

**Read.** [Watrous §§2.1–2.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) · [Bridge](BRIDGE.md)

### M05 A pass as coherent control

**Central question.** How does one side change the bus while keeping its basis labels fixed?

**Understanding target.** Write a pass as a sum of data-basis projectors tensored with bus unitaries and identify the spectator side.

**Dependencies and connection.** M01, M04. This direct-sum structure defines the architecture used by both lower bounds.

**Read.** [Model](../science/model.md) · [Bridge](BRIDGE.md)

### M06 The dyadic bilinear phase

**Central question.** How does the coupling matrix specify the data gate?

**Understanding target.** Calculate the relative phase on a chosen pair of binary labels using a matrix of residues modulo a power of two.

**Dependencies and connection.** M01, M04. The explicit matrix is input data for the classical compiler.

**Read.** [Model](../science/model.md)

### M07 Orders of phase factors

**Central question.** How many distinct powers can a dyadic phase generate?

**Understanding target.** Relate the order of a phase to how many powers of two divide its matrix coefficient and identify the trivial phase.

**Dependencies and connection.** M06. The order determines the modulus required for each independent factor.

**Read.** [Model](../science/model.md) · [Construction](../science/construction.md)

### M08 The shift and clock

**Central question.** What happens when a cyclic shift passes through a diagonal phase operation?

**Understanding target.** Apply shift and clock in both orders to a basis state and recover their scalar commutation rule.

**Dependencies and connection.** M01, M07. The phase arises from the order of two bus operations.

**Read.** [Bridge](BRIDGE.md) · [Construction](../science/construction.md)

### M09 A scalar commutator

**Central question.** How can a closed sequence leave a phase when each bus motion is undone?

**Understanding target.** Multiply the four operations in the correct order and explain why a scalar result returns every bus state.

**Dependencies and connection.** M03–M05, M08. The one-qubit example gives the mechanism used by every bus block.

**Read.** [Bridge](BRIDGE.md) · [Construction](../science/construction.md)

### M10 Independent factors over dyadic residues

**Central question.** What information about the phase matrix survives a change of generators?

**Understanding target.** Read a Smith diagonal as a list of invariant phase orders and interpret the transformed coordinates as linear forms on the original labels.

**Dependencies and connection.** M06–M07. The compiler uses the whole order list when only four passes are allowed.

**Read.** [Construction](../science/construction.md)

### M11 Bus width and pass count

**Central question.** What work does each resource count express?

**Understanding target.** Separate borrowed qubits, side–bus passes, elementary gates, and classical preprocessing. Identify the condition that excludes data–bus swaps.

**Dependencies and connection.** M03, M05, M09. These resources define the comparison between hardware schedules.

**Read.** [Model](../science/model.md) · [Construction](../science/construction.md)

### M12 The complete compilation problem

**Central question.** Which constraints must an implementation satisfy simultaneously?

**Understanding target.** State the data transformation, reference-complete bus return, interaction rules, and two pass budgets in one specification.

**Dependencies and connection.** M01–M11. These are the common assumptions for comparing the circuit with its converses.

**Read.** [Model](../science/model.md)

## Phase II · Narrative and innovation

### M13 One paired Weyl register

**Central question.** How can one bus register supply two factors?

**Understanding target.** Choose the shift and clock exponents for one pair and recover both terms by multiplying the four bus operations.

**Dependencies and connection.** M08–M10, M12. The two opposite orientations share the same bus register.

**Read.** [Bridge](BRIDGE.md) · [Construction](../science/construction.md)

### M14 Pairing unequal phase orders

**Central question.** How does a large register realize the smaller phase order in a pair?

**Understanding target.** Insert the correct power of two into one Weyl exponent and check the resulting phase denominator.

**Dependencies and connection.** M07, M10, M13. A pair uses the width of its larger order.

**Read.** [Construction](../science/construction.md)

### M15 Sorting and assigning blocks

**Central question.** Why do adjacent decreasing orders give the claimed four-pass width?

**Understanding target.** Sort the phase orders, form adjacent pairs, and identify the charged first member of every pair, including a singleton.

**Dependencies and connection.** M10, M13–M14. This allocation gives the alternating sum the converse will recover independently.

**Read.** [Construction](../science/construction.md)

### M16 Running the four passes

**Central question.** How do independent bus blocks combine into a single four-pass schedule?

**Understanding target.** Group the same-side operations across blocks, record their chronological order, and verify the product of scalar phases.

**Dependencies and connection.** M09, M11, M15. The passes count visits to a side even when that side controls several bus blocks.

**Read.** [Construction](../science/construction.md)

### M17 Returning bus and reference correlations

**Central question.** Why does branch-by-branch return establish the full quantum guarantee?

**Understanding target.** Extend the scalar-on-every-vector calculation by linearity to an arbitrary joint data–bus–reference input.

**Dependencies and connection.** M02–M05, M09, M16. The resulting circuit returns unknown quantum workspace after each completed loop.

**Read.** [Bridge](BRIDGE.md) · [Construction](../science/construction.md)

### M18 Sequential reuse of the largest register

**Central question.** How can extra passes lower peak borrowed width?

**Understanding target.** Schedule pairs on the same register, show that each loop restores it before reuse, and compute width and passes for three order-eight factors.

**Dependencies and connection.** M11, M14–M17. This achieves the any-pass width endpoint.

**Read.** [Construction](../science/construction.md)

### M19 Cost of the gate-level circuit

**Central question.** How do shifts and clocks become elementary qubit gates?

**Understanding target.** Use a Fourier basis change to group shifts as clock rotations, decompose binary clock phases, and state which gate and routing assumptions apply.

**Dependencies and connection.** M08, M11, M13–M18. The construction uses the same borrowed bus without extra initialization.

**Read.** [Construction](../science/construction.md) · [Verification](../verification/README.md)

### M20 Removing the global phase

**Central question.** How can the converse start from four arbitrary basis-preserving passes?

**Understanding target.** Use the zero-label branches to absorb a common scalar and change variables to obtain the scalar-commutator form.

**Dependencies and connection.** M04–M06, M09, M12. This justifies applying the commutator argument to all circuits in the four-pass model.

**Read.** [Converse](../science/converse.md)

### M21 The phase group on the bus algebra

**Central question.** How do Boolean control labels produce a finite Abelian group of conjugations?

**Understanding target.** Read the singleton branch equations as scalar cross-commutation and identify the row-character image on the opposite-side bus algebra.

**Dependencies and connection.** M06–M07, M10, M20. The induced actions commute on the algebra even when their implementing matrices do not.

**Read.** [Converse](../science/converse.md)

### M22 Character witnesses

**Central question.** Why does every character occur on a bus operator?

**Understanding target.** Use the column characters to generate the dual group and form a word in the bus generators with the desired eigencharacter.

**Dependencies and connection.** M08, M21. The unitarity of those words will control the available dimensions inside a block.

**Read.** [Converse](../science/converse.md)

### M23 Matrix blocks and stabilizers

**Central question.** Why can the width bound start with a single orbit of simple blocks?

**Understanding target.** Describe the permutation of blocks, the stabilizer of one block, and the dimension contributed by the orbit.

**Dependencies and connection.** M02, M21–M22. This handles a reducible action on the bus.

**Read.** [Converse](../science/converse.md)

### M24 Projective unitaries and the radical

**Central question.** What does conjugation within a fixed block preserve?

**Understanding target.** Extract the scalar commutation pairing of the block implementers and separate its commuting radical from its nondegenerate quotient.

**Dependencies and connection.** M08, M22–M23. These two parts impose separate dimension costs.

**Read.** [Converse](../science/converse.md)

### M25 Counting dimensions in one orbit

**Central question.** Where do the factors in the dimension bound come from?

**Understanding target.** Explain how character words move among radical eigenspaces and trace orthogonality counts the implementers inside each eigenspace.

**Dependencies and connection.** M02, M22–M24. Combining these requirements with the orbit size gives a bound on total bus dimension.

**Read.** [Watrous §1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) · [Converse](../science/converse.md)

### M26 Paired orders in the quotient

**Central question.** Why do the even-indexed exponents bound the quotient size?

**Understanding target.** Relate a nondegenerate alternating pairing to paired invariant orders and use each power-of-two layer to compare those orders with the original group's orders.

**Dependencies and connection.** M07, M10, M21, M24–M25. The layer comparison retains information beyond the size of the group.

**Read.** [Converse](../science/converse.md)

### M27 The exact four-pass width

**Central question.** Why does the arbitrary-operation lower bound match the compiler?

**Understanding target.** Combine the orbit dimension and paired orders, take the base-two logarithm, and recover the odd-indexed sum used by the circuit.

**Dependencies and connection.** M15–M17, M20–M26. This closes the exact four-pass case.

**Read.** [Converse](../science/converse.md) · [Construction](../science/construction.md)

### M28 The determinant bound for any pass count

**Central question.** What invariant remains when the bus may make many trips?

**Understanding target.** Factor the determinant by side, compare four zero/singleton corner branches, and explain why the largest phase order is unavoidable.

**Dependencies and connection.** M06–M07, M11, M18, M20. This lower bound matches sequential bus reuse.

**Read.** [Watrous §1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) · [Converse](../science/converse.md)

### M29 Finite-error width for sign phases

**Central question.** Why does the width survive a fixed small full-channel error for parity phases?

**Understanding target.** Use the reference-assisted error metric, extract approximate character coefficients, and identify the bus operator-space dimension that enters Parseval's inequality.

**Dependencies and connection.** M03–M04, M20–M22, M27. The Fourier argument gives a robustness guarantee for sign phases.

**Read.** [Watrous §3.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) · [Robustness](../science/robustness.md)

### M30 The complete width and pass result

**Central question.** When does the borrowing theorem answer a compilation question?

**Understanding target.** Connect the pass model, exact schedules, both converses, and finite checks. Describe how permitting data–bus swaps or changing the accuracy model affects which theorem applies.

**Dependencies and connection.** M12, M17–M19, M27–M29. Combine the circuit evidence, optimality arguments, and architectural scope.

**Read.** [Model](../science/model.md) · [Construction](../science/construction.md) · [Converse](../science/converse.md) · [Robustness](../science/robustness.md) · [Verification](../verification/README.md) · [Related work](../references/RELATED_WORK.md)
