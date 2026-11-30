"""Check the phase compiler with exact integer arithmetic."""

from itertools import product
from random import Random

from phase_compiler import compile_phase, simulate_basis


def _check(condition, *details):
    if not condition:
        raise AssertionError(details)


def _mix_diagonal(rng, height, width, precision, exponents):
    """Hide the known invariant factors by invertible row and column maps."""
    modulus = 1 << precision
    matrix = [[0 for _ in range(width)] for _ in range(height)]
    for i, exponent in enumerate(exponents):
        matrix[i][i] = 1 << (precision - exponent)

    def mix_rows(rows):
        for i, row in enumerate(rows):
            unit = 2 * rng.randrange(modulus // 2) + 1
            rows[i] = [(unit * value) % modulus for value in row]
        for _ in range(2 * len(rows)):
            if len(rows) < 2:
                break
            i, j = rng.sample(range(len(rows)), 2)
            if rng.randrange(2):
                rows[i], rows[j] = rows[j], rows[i]
            else:
                multiple = rng.randrange(modulus)
                rows[i] = [(a + multiple * b) % modulus for a, b in zip(rows[i], rows[j])]

    mix_rows(matrix)
    transposed = [list(column) for column in zip(*matrix)]
    mix_rows(transposed)
    return [list(row) for row in zip(*transposed)]


def _image_sizes(matrix, precision):
    """Count the images of 2**k J directly for small matrices."""
    width = len(matrix[0]) if matrix else 0
    modulus = 1 << precision
    for k in range(precision):
        reduced_modulus = modulus >> k
        images = set()
        for y in product(range(reduced_modulus), repeat=width):
            images.add(
                tuple(sum(value * bit for value, bit in zip(row, y)) % reduced_modulus for row in matrix)
            )
        yield len(images)


def _check_plan(matrix, precision, expected_exponents=None, count_image=False):
    plan = compile_phase(matrix, precision)
    serial = compile_phase(matrix, precision, reuse_bus=True)
    exponents = tuple(factor.exponent for factor in plan.factors)
    if expected_exponents is not None:
        _check(exponents == expected_exponents, "known invariants", matrix, exponents)
    _check(exponents == tuple(sorted(exponents, reverse=True)), "invariant order", exponents)
    _check(plan.bus_qubits == sum(exponents[::2]), "parallel width", exponents)
    _check(serial.bus_qubits == max(exponents, default=0), "serial width", exponents)
    _check(len(plan.sweeps) == (4 if exponents else 0), "parallel sweep count", exponents)
    _check(len(serial.sweeps) == 4 * ((len(exponents) + 1) // 2), "serial sweep count", exponents)

    modulus = 1 << precision
    for i, row in enumerate(matrix):
        for j, target in enumerate(row):
            reconstructed = sum(
                (factor.left[i] * factor.right[j]) << (precision - factor.exponent)
                for factor in plan.factors
            )
            _check((reconstructed - target) % modulus == 0, "Smith reconstruction", matrix, i, j)
    if count_image:
        for k, actual in enumerate(_image_sizes(matrix, precision)):
            predicted = 1 << sum(max(exponent - k, 0) for exponent in exponents)
            _check(actual == predicted, "image cardinality", matrix, k, actual, predicted)

    branches = 0
    for circuit in (plan, serial):
        bus_positions = tuple(range(1 << width) for width in circuit.block_widths)
        for x in product((0, 1), repeat=circuit.num_left):
            for y in product((0, 1), repeat=circuit.num_right):
                predicted = sum(
                    bit * sum(value * yj for value, yj in zip(row, y))
                    for bit, row in zip(x, matrix)
                ) % modulus
                for bus in product(*bus_positions):
                    actual = simulate_basis(circuit, x, y, bus)
                    _check(actual == (bus, predicted), "phase or return", matrix, x, y, bus, actual)
                    branches += 1
    return branches


def _check_bad_inputs():
    bad_inputs = (
        ([[1, 2], [3]], 3),
        ([[True]], 3),
        ([[1.5]], 3),
        ({"row": [1]}, 3),
        (["1"], 3),
        ([[1]], 0),
        ([[1]], True),
    )
    for matrix, precision in bad_inputs:
        try:
            compile_phase(matrix, precision)
        except ValueError:
            continue
        raise AssertionError(("invalid input accepted", matrix, precision))


def main():
    rng = Random(481)
    examples = [
        ([[1, 0, 0], [0, 1, 0], [0, 0, 1]], 3, (3, 3, 3)),
        ([[0, 0, 0], [0, 0, 0]], 3, ()),
        ([[16, -16, 0]], 4, ()),
        ([[], []], 3, ()),
        ([], 3, ()),
        ([[-4, 6, 3]], 4, (4,)),
    ]
    for height, width, precision, exponents in (
        (4, 3, 3, (3, 2, 1)),
        (3, 4, 4, (4, 2, 1)),
        (4, 4, 4, (4, 3, 2, 2)),
        (4, 4, 5, (5, 3, 2, 1)),
        (2, 4, 6, (5, 1)),
    ):
        examples.append((_mix_diagonal(rng, height, width, precision, exponents), precision, exponents))

    branches = sum(_check_plan(matrix, bits, exponents) for matrix, bits, exponents in examples)
    random_cases = 45
    for _ in range(random_cases):
        bits = rng.randrange(1, 4)
        height, width = rng.randrange(1, 4), rng.randrange(1, 4)
        modulus = 1 << bits
        matrix = [[rng.randrange(-modulus, modulus) for _ in range(width)] for _ in range(height)]
        branches += _check_plan(matrix, bits, count_image=True)
    _check_bad_inputs()
    print(f"Verified {len(examples) + random_cases} matrices and {branches:,} exact basis branches.")


if __name__ == "__main__":
    main()
