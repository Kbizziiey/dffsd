# number_representations.py

def to_roman_numeral(number: int) -> str:
    """
    Convert an integer to a Roman numeral.

    Args:
        number (int): The integer to convert. Must be between 1 and 3999 inclusive.

    Returns:
        str: The Roman numeral representation.

    Raises:
        ValueError: If number is outside the valid range.
    """
    if not (1 <= number <= 3999):
        raise ValueError("Number must be between 1 and 3999.")

    val = [
        1000, 900, 500, 400,
        100, 90, 50, 40,
        10, 9, 5, 4,
        1
    ]
    syms = [
        "M", "CM", "D", "CD",
        "C", "XC", "L", "XL",
        "X", "IX", "V", "IV",
        "I"
    ]

    roman = []
    for i, v in enumerate(val):
        while number >= v:
            number -= v
            roman.append(syms[i])
    return "".join(roman)
