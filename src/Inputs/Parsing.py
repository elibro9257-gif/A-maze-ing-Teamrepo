from dataclasses import dataclass
from pyclbr import Class

@dataclass
class Config:
    width: int
    height: int
    entry: tuple[int, int]
    exit: tuple[int, int]
    output_file: str
    perfect_maze: bool
    seed: int