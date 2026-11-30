# Circuit model

Let $`X`$ and $`Y`$ be registers of $`n_X`$ and $`n_Y`$ qubits. For a positive integer $`m`$, put $`q=2^m`$ and $`\omega=e^{2\pi i/q}`$. The input to the compiler is a classical coupling matrix $`J\in(\mathbb Z/q\mathbb Z)^{n_X\times n_Y}`$. The target acts on computational basis states by

```math
U_J|x\rangle|y\rangle=\omega^{x^{\mathsf T}Jy}|x\rangle|y\rangle,
\qquad
x\in\{0,1\}^{n_X},\quad y\in\{0,1\}^{n_Y}.
```

This gate is a layer of cross-register controlled phases. It is equivalent to a bipartite Ising layer up to single-qubit diagonal gates and a global phase. The convention above fixes all of those phases and assigns phase $`1`$ when either register is the all-zero string.

## Borrowed bus

The available workspace is a bus $`\mathcal B`$ of $`b`$ qubits, with dimension $`D=2^b`$. Its state is arbitrary and may be entangled with a reference or with the data. Exact implementation means that the circuit unitary equals $`U_J\otimes I_{\mathcal B}`$. It suffices to establish the correct phase on every computational basis branch of the data and the identity on the full bus in each branch.

A pass acts on one data register and the bus. It keeps the data basis string fixed and may perform an arbitrary unitary on the bus conditioned on that string. For example, an $`X`$ pass is

```math
\sum_x |x\rangle\langle x|_X\otimes I_Y\otimes A(x)_{\mathcal B}.
```

Individual controlled operations, bus gates, and diagonal gates on the active register can all be included in such a pass. The two sides may use different unitaries. There is no direct $`X`$–$`Y`$ operation. The model uses unitary gates and charges all workspace to the bus. There are no initialized workspace qubits, measurements, or resets.

Successive passes on the same register can be combined, so we count alternating passes. Bus-only gates can be absorbed into an adjacent pass. Each pass can contain multiple layers of one- and two-qubit gates. Operator products in the proofs act from right to left.

## Width parameters

Take a Smith normal form of $`J`$ over $`\mathbb Z/q\mathbb Z`$. Its nonzero diagonal entries can be chosen as $`2^{m-e_1},\ldots,2^{m-e_r}`$, where $`m\ge e_1\ge\cdots\ge e_r\ge1`$. Equivalently, the row image of $`J`$, viewed as an additive group, has cyclic factors of orders $`2^{e_1},\ldots,2^{e_r}`$. The row image uses modular linear combinations of the rows of $`J`$. The quantum circuit still takes Boolean data strings.

| Pass budget | Minimum borrowed qubits |
| --- | --- |
| Four passes | $`e_1+e_3+e_5+\cdots`$ |
| Any finite number of passes | $`e_1`$ |

For $`J\ne 0`$, at least four basis-preserving passes are required. The minimum-width construction with a flexible pass count uses at most $`4\lceil r/2\rceil`$ passes by reusing the bus. For the zero matrix, the identity circuit uses zero passes and zero borrowed qubits. The [converse](converse.md) proves both lower bounds.

For example, three invariant orders of $`8`$ require six borrowed qubits in four passes. An eight-pass circuit can reuse the same three borrowed qubits across two sequences. The counts apply to every matrix with those invariant orders, including dense matrices that have this Smith form.

## Basis-preserving assumption

Allowing data to move into the bus changes both endpoint bounds. Take one qubit in each data register and a single borrowed bus qubit. Swap $`X`$ into the bus, apply an arbitrary-angle controlled phase between $`Y`$ and the bus, and swap back. This three-pass circuit restores the bus exactly at every angle. The first and last passes exchange the data and bus states, so they fall outside the basis-preserving model.

The [inverse-paired model](inverse-paired.md) allows general local operations in each pass and requires the last two passes to invert the first two in commutator order. Its four-pass minimum agrees with the basis-preserving result.
