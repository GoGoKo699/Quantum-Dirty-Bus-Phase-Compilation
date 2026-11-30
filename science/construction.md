# A paired Weyl compiler

The input is the explicit matrix $`J`$ over $`R=\mathbb{Z}/(2^m)`$. Let its nonzero Smith entries be $`2^{m-e_1},\ldots,2^{m-e_r}`$ in divisibility order, with $`e_1\ge\cdots\ge e_r\ge1`$. When $`J=0`$ the circuit is the identity and needs no bus.

## Classical preparation

Find invertible matrices $`L`$ and $`R_0`$ and the rectangular diagonal matrix $`S`$ with $`J=L S R_0`$. Over this ring, eliminate the remaining entry of least 2-adic valuation at each step. After swapping it to the diagonal and cancelling its odd part by a unit, every entry in the remaining block is divisible by that pivot. Row and column additions clear its column and row. Repeating this gives the diagonal entries in order with invertible transformations.

Write $`a(x)=L^{\mathsf T}x`$ and $`b(y)=R_0y`$ and reduce the relevant coordinates modulo the corresponding $`2^{e_i}`$. Then

```math
\frac{x^{\mathsf T}Jy}{2^m}
\equiv \sum_{i=1}^r \frac{a_i(x)b_i(y)}{2^{e_i}} \pmod{1}.
```

The classical elimination uses polynomial time in the bit length of the explicit matrix. The quantum circuit uses the coefficients of these linear forms to select controlled gate angles. It need not store the forms as extra quantum registers.

## Two factors in one register

For a pair with exponents $`e\ge f>0`$, borrow an $`e`$-qubit register of dimension $`q=2^e`$. Define its shift and clock by $`X|t\rangle=|t+1\bmod q\rangle`$, $`Z|t\rangle=\omega^t|t\rangle`$, and $`\omega=\exp(2\pi i/q)`$. The relation $`ZX=\omega XZ`$ gives

```math
[X^u Z^v,X^s Z^t]=\omega^{vs-ut}I,
\qquad [A,B]=ABA^\dagger B^\dagger.
```

Use $`A_x=X^{a_1(x)}Z^{2^{e-f}a_2(x)}`$ and $`B_y=X^{b_2(y)}Z^{-b_1(y)}`$, with $`1,2`$ indexing the two factors in this pair. The phase is $`\omega^{a_1b_1+2^{e-f}a_2b_2}`$. For an unpaired factor use $`A_x=X^{a_1(x)}`$ and $`B_y=Z^{-b_1(y)}`$. The circuit applies $`B_y^\dagger,A_x^\dagger,B_y,A_x`$ in chronological order.

For the four-pass construction, tile the disjoint bus registers with pairs $`(e_1,e_2),(e_3,e_4),\ldots`$. Each pass acts on all tiles from its designated side. Each tile contributes its scalar phase and acts as the identity on its input bus space. The resulting operator is the desired diagonal unitary tensored with the bus identity. This operator equality proves restoration even when the bus and the data are initially correlated or entangled with a reference.

With an unrestricted pass count, run the pair circuits in sequence and reuse the same $`e_1`$ borrowed qubits. Narrower pairs act on the required subset of qubits. This takes at most $`4\lceil r/2\rceil`$ passes and never requires initialization between pairs.

### Example

At modulus eight, $`J=I_3`$ gives two bus registers of three qubits. The first attaches $`X^{x_1}Z^{x_2}`$ to the left pass and $`X^{y_2}Z^{-y_1}`$ to the right. The second uses $`X^{x_3}`$ and $`Z^{-y_3}`$. Their phases multiply to $`\exp(2\pi i (x_1y_1+x_2y_2+x_3y_3)/8)`$. Sharing one three-qubit register across the two pair circuits doubles the passes and halves the required width.

## Native logical resources

Clock powers split into single-qubit phase rotations on the binary digits of the bus label. A coefficient controlled by one original data qubit uses at most $`e`$ controlled phase rotations on an $`e`$-qubit bus register. All shifts within a sweep are diagonal in one Fourier basis of that same register. Conjugate that group of shifts by a QFT and its inverse, and implement the diagonal gates as bit rotations. One QFT and its inverse take $`O(e^2)`$ one- and two-qubit gates. Inverting a sweep reverses the order and inverts each of its gates.

With all-to-all access within the active registers and known arbitrary-angle rotations, the four-pass circuit uses

```math
O\!\left((n_x+n_y)\sum_{i\ {\rm odd}}e_i+\sum_{i\ {\rm odd}}e_i^2\right)
```

elementary gates. There are no initialized qubits, measurements, resets, or classical feedforward. This counts gates separately from passes and bus width. A hardware connectivity constraint adds routing costs. A discrete gate library requires approximation of angles it cannot synthesize exactly. For sign phases, the paired circuit uses Clifford gates throughout.

The [executable compiler](../verification/README.md) emits exact controlled Weyl instructions with modular parameters. Its checker works in the computational basis with integer phase arithmetic. The Fourier decomposition above gives the elementary gate implementation.
