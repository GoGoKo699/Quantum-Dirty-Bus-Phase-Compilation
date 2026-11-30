# Compile and verify a phase

Run from the repository root with Python 3.10 or newer. Both programs use only the standard library.

```sh
python3 verification/phase_compiler.py --bits 3 \
  --matrix '[[1,0,0],[0,1,0],[0,0,1]]'
python3 verification/phase_compiler.py --bits 3 --reuse-bus \
  --matrix '[[1,0,0],[0,1,0],[0,0,1]]'
python3 verification/verify.py
```

The first command gives a six-qubit bus in four sweeps. The second reuses a three-qubit bus through eight sweeps. Pass `--matrix-file PATH` to read a JSON matrix from a file. Matrix rows index the first register and columns index the second. Negative and large integer coefficients are reduced modulo `2**BITS`.

The output contains the Smith exponents and coefficient vectors, the width of each bus block, and the sweeps in execution order. A pulse is conditional on the indexed data qubit of that sweep's side. On a block of width `e`, a `shift` pulse adds its power to the block label modulo `2**e`. A `clock` pulse multiplies the branch by a phase with numerator equal to its power times the current block label and denominator `2**e`. Zero couplings compile to the empty circuit. These are logical controlled Weyl pulses. The [construction](../science/construction.md) gives their realization by elementary gates and counts the required rotations.

The verifier reconstructs the input matrix from the output factors, checks mixed-order examples with known invariants, and counts modular images independently on small random matrices. It then applies each emitted pulse to every computational-basis branch of the selected input and bus registers. The phase and the bus return are checked with integer modular arithmetic. Agreement on all basis states of each tested instance also checks the circuit on their superpositions and on states entangled with a reference. The [converse](../science/converse.md) establishes optimal width for all matrices in the model.
