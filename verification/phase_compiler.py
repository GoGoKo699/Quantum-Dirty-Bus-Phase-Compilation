"""Compile a dyadic bilinear phase into four controlled Weyl sweeps."""

from __future__ import annotations

import argparse
import json
from collections.abc import Sequence
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Literal


@dataclass(frozen=True)
class SmithFactor:
    exponent: int
    left: tuple[int, ...]
    right: tuple[int, ...]


@dataclass(frozen=True)
class Pulse:
    block: int
    control: int
    kind: Literal["clock", "shift"]
    power: int


@dataclass(frozen=True)
class Sweep:
    side: Literal["x", "y"]
    pulses: tuple[Pulse, ...]


@dataclass(frozen=True)
class Compilation:
    precision: int
    num_left: int
    num_right: int
    factors: tuple[SmithFactor, ...]
    block_widths: tuple[int, ...]
    sweeps: tuple[Sweep, ...]

    @property
    def bus_qubits(self) -> int:
        return sum(self.block_widths)


def _normalize(matrix: Sequence[Sequence[int]], modulus: int) -> list[list[int]]:
    if not isinstance(matrix, Sequence) or isinstance(matrix, (str, bytes)):
        raise ValueError("matrix must be a sequence of rows")
    rows = []
    width = None
    for row in matrix:
        if not isinstance(row, Sequence) or isinstance(row, (str, bytes)):
            raise ValueError("every matrix row must be a sequence of integers")
        if width is None:
            width = len(row)
        if len(row) != width:
            raise ValueError("matrix rows must have the same length")
        if any(type(value) is not int for value in row):
            raise ValueError("matrix entries must be integers")
        rows.append([value % modulus for value in row])
    return rows


def _identity(size: int) -> list[list[int]]:
    return [[int(i == j) for j in range(size)] for i in range(size)]


def _smallest_pivot(
    work: list[list[int]], start: int, width: int
) -> tuple[int, int, int] | None:
    pivot = None
    for i in range(start, len(work)):
        for j in range(start, width):
            value = work[i][j]
            if value:
                divisor = value & -value
                if pivot is None or divisor < pivot[0]:
                    pivot = divisor, i, j
    return pivot


def _smith_factors(
    work: list[list[int]], precision: int, width: int
) -> tuple[SmithFactor, ...]:
    """Return the diagonal and its two coefficient maps, modulo 2**precision."""
    height = len(work)
    modulus = 1 << precision
    left = _identity(height)
    right = _identity(width)
    divisors = []
    # Maintain J = left @ work @ right. Each operation on work is absorbed
    # with its inverse into the adjacent coefficient map.
    for k in range(min(height, width)):
        pivot = _smallest_pivot(work, k, width)
        if pivot is None:
            break
        divisor, i, j = pivot
        work[k], work[i] = work[i], work[k]
        for row in left:
            row[k], row[i] = row[i], row[k]
        for row in work:
            row[k], row[j] = row[j], row[k]
        right[k], right[j] = right[j], right[k]

        unit = work[k][k] // divisor
        inverse = pow(unit, -1, modulus)
        work[k] = [(inverse * value) % modulus for value in work[k]]
        for row in left:
            row[k] = (row[k] * unit) % modulus

        for i in range(k + 1, height):
            multiple = work[i][k] // divisor
            work[i] = [(v - multiple * w) % modulus for v, w in zip(work[i], work[k])]
            for row in left:
                row[k] = (row[k] + multiple * row[i]) % modulus

        for j in range(k + 1, width):
            multiple = work[k][j] // divisor
            for row in work:
                row[j] = (row[j] - multiple * row[k]) % modulus
            right[k] = [(v + multiple * w) % modulus for v, w in zip(right[k], right[j])]
        divisors.append(divisor)

    factors = []
    for k, divisor in enumerate(divisors):
        order = modulus // divisor
        factors.append(
            SmithFactor(
                order.bit_length() - 1,
                tuple(row[k] % order for row in left),
                tuple(value % order for value in right[k]),
            )
        )
    return tuple(factors)


def _controlled_pulses(
    block: int,
    kind: Literal["clock", "shift"],
    coefficients: tuple[int, ...],
    multiplier: int,
    modulus: int,
) -> list[Pulse]:
    pulses = []
    for control, value in enumerate(coefficients):
        power = multiplier * value % modulus
        if power:
            pulses.append(Pulse(block, control, kind, power))
    return pulses


def _inverse(sweep: Sweep) -> Sweep:
    return Sweep(
        sweep.side,
        tuple(
            Pulse(pulse.block, pulse.control, pulse.kind, -pulse.power)
            for pulse in reversed(sweep.pulses)
        ),
    )


def _four_sweeps(
    pairs: tuple[tuple[SmithFactor, SmithFactor | None], ...],
    block_widths: tuple[int, ...],
) -> tuple[Sweep, ...]:
    left_pulses = []
    right_pulses = []
    for block, ((first, second), exponent) in enumerate(zip(pairs, block_widths)):
        modulus = 1 << exponent
        scale = 1 << (exponent - first.exponent)
        right_pulses.extend(_controlled_pulses(block, "clock", first.right, -scale, modulus))
        if second is not None:
            scale = 1 << (exponent - second.exponent)
            left_pulses.extend(_controlled_pulses(block, "clock", second.left, scale, modulus))
            right_pulses.extend(_controlled_pulses(block, "shift", second.right, 1, modulus))
        left_pulses.extend(_controlled_pulses(block, "shift", first.left, 1, modulus))

    left = Sweep("x", tuple(left_pulses))
    right = Sweep("y", tuple(right_pulses))
    return _inverse(right), _inverse(left), right, left


def compile_phase(
    matrix: Sequence[Sequence[int]], precision: int, *, reuse_bus: bool = False
) -> Compilation:
    """Compile exp(2πi x^T J y / 2**precision) with exact dyadic pulse powers."""
    if type(precision) is not int or precision < 1:
        raise ValueError("precision must be a positive integer")
    work = _normalize(matrix, 1 << precision)
    width = len(work[0]) if work else 0
    factors = _smith_factors(work, precision, width)
    pairs = tuple(
        (factors[i], factors[i + 1] if i + 1 < len(factors) else None)
        for i in range(0, len(factors), 2)
    )
    if reuse_bus and pairs:
        block_widths = (factors[0].exponent,)
        sweeps = tuple(sweep for pair in pairs for sweep in _four_sweeps((pair,), block_widths))
    else:
        block_widths = tuple(first.exponent for first, _ in pairs)
        sweeps = _four_sweeps(pairs, block_widths) if pairs else ()
    return Compilation(precision, len(work), width, factors, block_widths, sweeps)


def simulate_basis(
    plan: Compilation, x: Sequence[int], y: Sequence[int], bus: Sequence[int]
) -> tuple[tuple[int, ...], int]:
    """Return final bus positions and the phase numerator modulo 2**precision."""
    if len(x) != plan.num_left or len(y) != plan.num_right:
        raise ValueError("control bits must match the matrix dimensions")
    if any(bit not in (0, 1) for bit in (*x, *y)):
        raise ValueError("control values must be bits")
    block_moduli = tuple(1 << width for width in plan.block_widths)
    if len(bus) != len(block_moduli) or any(
        type(value) is not int or not 0 <= value < modulus
        for value, modulus in zip(bus, block_moduli)
    ):
        raise ValueError("bus positions must lie in their respective block ranges")
    positions = list(bus)
    phase = 0
    for sweep in plan.sweeps:
        controls = x if sweep.side == "x" else y
        for pulse in sweep.pulses:
            if not controls[pulse.control]:
                continue
            block = pulse.block
            if pulse.kind == "shift":
                positions[block] = (positions[block] + pulse.power) % block_moduli[block]
            else:
                scale = 1 << (plan.precision - plan.block_widths[block])
                phase += scale * pulse.power * positions[block]
    return tuple(positions), phase % (1 << plan.precision)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bits", type=int, required=True, help="phase modulus is 2**BITS")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--matrix", help="JSON array of matrix rows")
    source.add_argument("--matrix-file", type=Path, help="path to a JSON matrix")
    parser.add_argument(
        "--reuse-bus",
        action="store_true",
        help="reuse one largest-width bus block across successive four-sweep loops",
    )
    args = parser.parse_args()
    try:
        raw = args.matrix if args.matrix is not None else args.matrix_file.read_text(encoding="utf-8")
        plan = compile_phase(json.loads(raw), args.bits, reuse_bus=args.reuse_bus)
    except (OSError, ValueError) as error:
        parser.error(str(error))
    output = asdict(plan)
    output["bus_qubits"] = plan.bus_qubits
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
