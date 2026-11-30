# From Watrous to the dirty-bus phase compiler

John Watrous, *The Theory of Quantum Information*, Cambridge University Press, 2018. The links below lead to the author's freely readable manuscript chapters. [Book and manuscript index](https://jhwatrous.github.io/books-and-courses.html) · [Publisher edition](https://doi.org/10.1017/9781316848142)

| Read | Use in this project |
| --- | --- |
| [Chapter 1, §§1.1.1–1.1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | Tensor products describe the two data registers, bus, and reference. Orthogonality and the trace inner product count independent bus operators. Determinant multiplicativity yields the lower bound that applies at any pass count. |
| [Chapter 2, §§2.1 and 2.2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Composite registers and product channels make the return condition precise. Examples 2.14 and 2.16 connect unitary conjugation and identity action on spectator registers to joint-state guarantees. |
| [Chapter 3, §3.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | The completely bounded trace norm, also called the diamond norm, compares the complete channels when the input can have an external reference. |

## The return condition

Let the left and right data registers have computational basis labels $`\lvert x\rangle`$ and $`\lvert y\rangle`$. Let $`B`$ be a borrowed bus of dimension $`D=2^b`$ and $`R`$ an untouched reference. The programmed phase defines a diagonal unitary $`U_J`$ on the data. The desired circuit acts as $`U_J\otimes I_B`$ up to a common global phase, and therefore as $`U_J\otimes I_B\otimes I_R`$ up to that same phase on the full system. The bus can become correlated with the data during the passes. At the end, identity action on the bus implements the requested transformation on all its joint correlations, even when its reduced state is mixed.

A basis-preserving pass uses the data label coherently to select a bus operation. The sum of data projectors tensored with their bus unitaries acts linearly on data superpositions. On each data branch the complete sequence acts on the bus by a scalar times the identity. The scalar can depend on both labels and becomes their data phase.

## A one-bit phase on a borrowed qubit

On one borrowed qubit use the Pauli operators $`X`$ and $`Z`$, with $`ZX=-XZ`$. A left-side bit $`x`$ controls $`X^x`$ on the bus and a right-side bit $`y`$ controls $`Z^y`$. The chronological order is right inverse, left inverse, right, left. On each data branch the bus operator is

```math
X^x Z^y X^{-x}Z^{-y}=(-1)^{xy}I_B.
```

The phase is minus one only on the $`x=y=1`$ branch. A superposition containing that branch acquires a relative sign. Every bus vector returns multiplied by the same scalar for that branch, so the circuit also works if the bus starts entangled with a reference. The circuit uses coherent gates alone.

To pair two sign factors on one bus qubit, give each side access to both shift and clock. With $`A_x=X^{x_1}Z^{x_2}`$ and $`B_y=X^{y_2}Z^{-y_1}`$, the same four passes give $`(-1)^{x_1y_1+x_2y_2}I_B`$. The two terms use opposite shift–clock orientations on the same qubit.

## From the example to the general result

- **Mixed phase orders.** The [model](../science/model.md) expresses the target as $`\exp(2\pi i x^{\mathsf T}Jy/2^m)`$. Smith reduction supplies linear forms on the original labels and phase orders $`2^{e_i}`$. The [construction](../science/construction.md) uses a register large enough for the bigger factor in each pair. A power of its clock supplies the smaller factor's phase granularity.
- **Four-pass optimality.** The [converse](../science/converse.md) first uses the zero-label branches to reduce arbitrary four basis-preserving passes to a scalar-commutator problem. The opposite-side operations generate a matrix algebra. Conjugation acts on it through a finite Abelian group, and the block structure and trace-orthogonality argument bound how many of its characters a bus of given dimension can support.
- **Bus reuse.** With additional passes, the compiler runs the pairs sequentially on one register. The determinant of each branch factors across the two sides. Comparing the determinants on four corner branches lower-bounds bus width even when passes are unlimited.
- **Finite error.** For sign phases, the [robustness analysis](../science/robustness.md) compares full channels and counts the surviving Fourier coefficients on the bus operator space.

The book supplies the rules for finite quantum registers, channels, and operator comparison. The dyadic Smith reduction, paired Weyl construction, and width converse are developed in the project. See [related work](../references/RELATED_WORK.md) for the inherited qudit-bus and Pauli commutation results. Continue with the [30 milestones](MILESTONES.md).
