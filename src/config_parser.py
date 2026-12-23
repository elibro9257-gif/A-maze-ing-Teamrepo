#!/usr/bin/env python3

from __future__ import annotations
from dataclasses import dataclass
from pathlib import Path

Coord = tuple[int, int]

REQUIRED_KEYS: set[str] = {
    "WIDTH",
    "HEIGHT",
    "ENTRY",
    "EXIT",
    "OUTPUT_FILE",
    "PERFECT",
}
OPTIONAL_KEYS: set[str] = {"SEED"}
VALID_KEYS: set[str] = REQUIRED_KEYS | OPTIONAL_KEYS


@dataclass(frozen=True)
class MazeConfig:
    """Immutable configuration object holding validated maze parameters."""

    width: int
    height: int
    entry: Coord
    exit_pos: Coord
    output_file: str
    perfect: bool
    seed: int | None = None


def _parse_int(value: str, key: str) -> int:
    """Parse a positive integer (> 0)."""
    try:
        num = int(value)
    except ValueError as err:
        raise ValueError(f"{key} must be an integer, got '{value}'") from err
    if num <= 0:
        raise ValueError(f"{key} must be > 0, got {num}")
    return num


def _parse_coord(value: str, key: str, width: int, height: int) -> Coord:
    """Parse 'x,y' coordinates and check bounds."""
    parts = value.split(",")
    if len(parts) != 2:
        raise ValueError(f"{key} must be in format 'x,y', got '{value}'")
    try:
        x = int(parts[0].strip())
        y = int(parts[1].strip())
    except ValueError as err:
        raise ValueError(f"{key} coordinates must be integers: '{value}'") from err

    if not (0 <= x < width and 0 <= y < height):
        raise ValueError(
            f"{key} ({x},{y}) is out of bounds for grid {width}x{height}"
        )
    return (x, y)


def _parse_bool(value: str, key: str) -> bool:
    """Parse strict 'True' or 'False' strings."""
    lower = value.lower()
    if lower == "true":
        return True
    if lower == "false":
        return False
    raise ValueError(f"{key} must be 'True' or 'False', got '{value}'")


def parse_config(filepath: str) -> MazeConfig:
    """Read, parse, and validate the A-Maze-ing configuration file."""
    path = Path(filepath)
    if not path.is_file():
        raise FileNotFoundError(f"Config file not found: '{filepath}'")

    raw_data: dict[str, str] = {}

    with path.open("r", encoding="utf-8") as file:
        for line_num, raw_line in enumerate(file, start=1):
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue

            if "=" not in line:
                raise ValueError(
                    f"Line {line_num}: expected 'KEY=VALUE', got '{line}'"
                )

            key, val = line.split("=", 1)
            key = key.strip()
            val = val.strip()

            if key not in VALID_KEYS:
                raise ValueError(f"Line {line_num}: unknown key '{key}'")
            if key in raw_data:
                raise ValueError(f"Line {line_num}: duplicate key '{key}'")
            if not val:
                raise ValueError(f"Line {line_num}: empty value for '{key}'")

            raw_data[key] = val

    missing = REQUIRED_KEYS - raw_data.keys()
    if missing:
        raise ValueError(
            f"Missing required config keys: {', '.join(sorted(missing))}"
        )

    width = _parse_int(raw_data["WIDTH"], "WIDTH")
    height = _parse_int(raw_data["HEIGHT"], "HEIGHT")
    entry = _parse_coord(raw_data["ENTRY"], "ENTRY", width, height)
    exit_pos = _parse_coord(raw_data["EXIT"], "EXIT", width, height)

    if entry == exit_pos:
        raise ValueError(f"ENTRY and EXIT cannot be the same coordinate: {entry}")

    perfect = _parse_bool(raw_data["PERFECT"], "PERFECT")

    seed: int | None = None
    if "SEED" in raw_data:
        try:
            seed = int(raw_data["SEED"])
        except ValueError as err:
            raise ValueError(
                f"SEED must be an integer, got '{raw_data['SEED']}'"
            ) from err

    return MazeConfig(
        width=width,
        height=height,
        entry=entry,
        exit_pos=exit_pos,
        output_file=raw_data["OUTPUT_FILE"],
        perfect=perfect,
        seed=seed,
    )
