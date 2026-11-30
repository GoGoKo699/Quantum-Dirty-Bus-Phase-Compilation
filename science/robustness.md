# Constant-error width for parity phases

Consider a binary matrix $`J`$ of rank $`r`$. The target acts on two data registers by the phase $`s(x,y)=(-1)^{x^TJy}`$ and acts as the identity on the entire borrowed bus of dimension $`D`$. Write the implemented bus block at input $`(x,y)`$, with products applied right to left, as

```math
F_{xy}=A_2(x)B_2(y)A_1(x)B_1(y).
```

The four sweeps preserve their respective data bases, and their bus matrices are arbitrary unitaries. The implemented channel and target channel act on both data registers and the bus. Let $`\epsilon`$ be half their diamond-norm distance, so the error measure includes possible entanglement with an external reference. If $`\epsilon\le 1/8`$ and $`D=2^b`$, then $`b\ge\lceil r/2\rceil`$. The exact compiler attains this width.

## Choose a phase representative

Let $`T`$ be the target unitary's adjoint times the implemented unitary. For every unit vector $`\psi`$, the trace distance between the two pure outputs is $`\sqrt{1-|\langle\psi,T\psi\rangle|^2}\le\epsilon`$. Since $`T`$ is normal, its numerical range is the convex hull of its eigenvalues. Each point in that hull therefore has modulus at least $`\sqrt{1-\epsilon^2}`$.

For $`\epsilon<1`$, let $`z`$ be the point in the hull nearest to zero and set $`\lambda=z/|z|`$. The projection inequality gives $`\mathrm{Re}(\overline\lambda z')\ge |z|`$ for each point $`z'`$ in the hull, in particular for each eigenvalue. Thus $`\|T-\lambda I\|_{\mathrm{op}}\le \delta`$, with

```math
\delta^2=2\bigl(1-\sqrt{1-\epsilon^2}\bigr)\le 2\epsilon^2.
```

Multiplying all $`A_2(x)`$ by $`\overline\lambda`$ gives the same implemented channel. The resulting blocks satisfy $`\|F_{xy}-s(x,y)I\|_{\mathrm{op}}\le\delta`$ uniformly.

## Reduce four independent sweeps to a commutator

Write $`G_x=F_{x0}`$, $`H_y=F_{0y}`$, $`a=A_1(0)`$, $`b_0=B_1(0)`$, and $`d=B_2(0)`$. The two corner equations give

```math
\begin{aligned}
A_2(x)&=G_x b_0^\dagger A_1(x)^\dagger d^\dagger,\\
B_1(y)&=a^\dagger B_2(y)^\dagger d a b_0 G_0^\dagger H_y.
\end{aligned}
```

Substitute these formulas, and use $`A_x=A_1(x)a^\dagger`$ and $`B_y=d^\dagger B_2(y)`$. Then

```math
C_{xy}=A_x^\dagger B_y A_x B_y^\dagger
=a b_0 G_x^\dagger F_{xy}H_y^\dagger G_0 b_0^\dagger a^\dagger.
```

The corner target phases are all one. Each of the factors $`G_x^\dagger,F_{xy},H_y^\dagger,G_0`$ is within $`\delta`$ of its target factor. Telescoping with unitary factors gives $`\|C_{xy}-s(x,y)I\|_{\mathrm{op}}\le4\delta`$.

## Apply Parseval on the operator space

An invertible change of binary coordinates on each data register puts the pairing into rank normal form. Restrict to the first $`r`$ coordinates in those variables, so the labels now range over $`\mathbb F_2^r`$ on each side and $`s(x,y)=(-1)^{x\cdot y}`$. This restriction is a selection of original labels for the proof.

Equip the bus matrix space with the normalized Hilbert–Schmidt inner product $`\langle M,N\rangle=D^{-1}\mathrm{tr}(M^\dagger N)`$ and its vector norm $`\|\cdot\|_2`$. Define the linear operators

```math
L_x(M)=A_x^\dagger M A_x,
\qquad
\widehat L_y=2^{-r}\sum_x (-1)^{x\cdot y} L_x.
```

Every $`L_x`$ is unitary on the $`D^2`$-dimensional matrix space. For any $`x,y`$, the unit vectors $`B_y`$ and $`(-1)^{x\cdot y}L_x(B_y)`$ differ by at most $`4\delta`$ in $`\|\cdot\|_2`$, since the normalized matrix norm is bounded by the operator norm. For two unit vectors $`u,v`$, $`\mathrm{Re}\langle u,v\rangle=1-\|u-v\|_2^2/2`$. Hence

```math
\mathrm{Re}\langle B_y,\widehat L_y(B_y)\rangle
\ge 1-8\delta^2\ge 1-16\epsilon^2.
```

Write $`\|\cdot\|_F`$ for the Frobenius norm on linear operators on the matrix space, evaluated in an orthonormal basis for that space. When the preceding bound is nonnegative, it is a lower bound for $`\|\widehat L_y\|_F`$ as well. Fourier Parseval and unitarity give

```math
D^2=2^{-r}\sum_x\|L_x\|_F^2
=\sum_y\|\widehat L_y\|_F^2
\ge 2^r(1-16\epsilon^2)^2.
```

For $`\epsilon\le1/8`$, the factor on the right is at least $`9/16>1/2`$. If $`b<\lceil r/2\rceil`$, then $`D^2=2^{2b}\le 2^{r-1}`$, a contradiction.

## An inverse-paired controlled circuit

If the sweep product is already of the form $`A_x^\dagger B_y A_x B_y^\dagger`$, the corner reduction is unnecessary. The phase-representative bound gives $`\|A_x^\dagger B_y A_x B_y^\dagger-\lambda s(x,y)I\|_{\mathrm{op}}\le\delta`$. In the same Parseval proof, test the Fourier component against $`\lambda B_y`$. The lower bound on its real overlap is $`1-\delta^2/2=\sqrt{1-\epsilon^2}`$. Thus for this circuit class

```math
D^2\ge 2^r(1-\epsilon^2).
```

The exact qubit width follows for $`\epsilon<1/\sqrt 2`$ at odd rank and for $`\epsilon<\sqrt 3/2`$ at positive even rank. The rank-zero bound is trivial. These are sufficient error ranges for the exact width. The formula does not determine the minimum error of an undersized circuit.

The derivation uses computational-basis-preserving sweeps and binary phases. The [inverse-paired exact theorem](inverse-paired.md) allows each of the two sweeps to mix its data basis and treats arbitrary dyadic phases. It also gives a swap example that shows why the restrictions on the four-sweep circuit matter.
