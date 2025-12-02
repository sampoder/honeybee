from dataclasses import dataclass

from lib import Function, Prop, Type
import random

@Type
@dataclass
class Number:
    """This class holds a number."""

    @dataclass
    class S:
        whole: bool
        "Whether or not this number is a whole number"

        positive: bool
        "Whether or not this number is positive"

        guaranteed_square: bool
        "Whether or not this number is a square (eg. 4 is while 3 is not)"

    @dataclass
    class D:
        value: float

    static: S
    dynamic: D

@Prop
@dataclass
class P_Number:
    "The type of number you would like to generate."
    whole: bool
    positive: bool


@Function(
    "P_Number { whole = ret.whole, positive = ret.positive }",
    "ret.guaranteed_square = false"
)
def F_Number(ret: Number.S) -> Number.D:
    """Generate your starting number!"""
    value = random.randint(1, 1_000_000)
    if ret.positive is False:
        value = value * -1
    if ret.whole is False:
        value = value + random.random()
    return Number.D(
        value
    )

@Function(
    "ret.guaranteed_square = true",
    "ret.positive = true",
    "ret.whole = true",
    "num.whole = true",
)
def square_a_number(num: Number, ret: Number.S) -> Number.D:
    """Square the number and set guaranteed_square to be true."""

    print(f"""
        Rscript deseq2.r \\
            yo \\
            y \\
            x {num.static.positive} \\
            d \\
            a \\
            b""")

    return Number.D(
        value = num.D.value ** 2,
    )

@Function(
    "ret.guaranteed_square = num.guaranteed_square",
    "ret.positive = num.positive",
    "ret.whole = true",
)
def round_a_number(num: Number, ret: Number.S) -> Number.D:
    """Turn any number into a whole number."""

    return Number.D(
        value = round(num.D.value),
    )

@Function(
    "ret.guaranteed_square = num.guaranteed_square",
    "ret.whole = num.whole",
    "ret.positive = true",
)
def abs_a_number(num: Number, ret: Number.S) -> Number.D:
    """Absolute value of number."""

    return Number.D(
        value = abs(num.D.value),
    )

@Function(
    "num.guaranteed_square = true",
    "ret.guaranteed_square = false",
    "ret.whole = true",
    "ret.positive = true",
)
def square_root_of_a_number(num: Number, ret: Number.S) -> Number.D:
    """Find the square root of a guaranteed_square."""

    return Number.D(
        value = num.D.value ** 0.5,
    )