# Related work

## Finite qudit buses

Timothy J. Proctor, Shane Dooley, and Viv Kendon, “Quantum computation mediated by ancillary qudits and spin coherent states,” *Physical Review A* **91**, 012308 (2015). Section III A, Eq. (21), gives the finite Weyl loop and its bus-independent phase. Section III B, Eq. (28), applies such loops to many controls for a separable array of couplings. The present construction uses the same clock and shift relation. The width theorem treats an arbitrary dyadic coupling matrix and gives a matching converse over general conditional bus unitaries in the four-pass architecture. [Paper](https://doi.org/10.1103/PhysRevA.91.012308) · [Preprint](https://arxiv.org/abs/1402.6674)

## Pauli commutation relations

Rahul Sarkar and Theodore J. Yoder, “The qudit Pauli group: non-commuting pairs, non-commuting sets, and structure theorems,” *Quantum* **8**, 1307 (2024). Theorem 5.4 finds the minimum number of equal-dimensional qudits whose Pauli operators realize a specified alternating matrix of commutation relations. Here the phase matrix prescribes only the cross-register scalar commutators. The converse permits arbitrary conditional sweeps and counts total borrowed qubits across registers of potentially different widths. [Paper](https://doi.org/10.22331/q-2024-04-09-1307) · [Preprint](https://arxiv.org/abs/2302.07966)

The lower bound uses a finite abelian action on a matrix algebra and projective representations of its block stabilizers. The algebraic background includes Yuri Bahturin, Sudarshan Sehgal, and Mikhail Zaicev, “Finite dimensional graded simple algebras,” which develops the graded-algebra structure more generally. [Preprint](https://arxiv.org/abs/math/0512202)

## Distributed and oscillator architectures

[Quantum Tree Phase Compilation](https://github.com/GoGoKo699/Quantum-Tree-Phase-Compilation) compiles a collective Ising phase across a modular tree with initialized workspace. The resource there is the number of link gates per edge. [Quantum Bus Parallelism](https://github.com/GoGoKo699/Quantum-Bus-Parallelism) studies a harmonic-mode bus with continuous conditional forces and derives duration and action costs. The finite-dimensional resource here is the number of borrowed qubits at a specified pass budget.

## Educational source

John Watrous, *The Theory of Quantum Information*, Cambridge University Press (2018). The [learning bridge](../learning/BRIDGE.md) maps its linear algebra, composite-register channels, and channel norms to this project. [Book and chapter PDFs](https://cs.uwaterloo.ca/~watrous/TQI/) · [Publisher](https://doi.org/10.1017/9781316848142)
