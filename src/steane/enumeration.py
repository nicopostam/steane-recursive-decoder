"""Exhaustive logical outcomes for one Steane block."""

from itertools import product

from .decoder import logical_pauli

PAULIS = "IXYZ"


def enumerate_outcomes() -> dict[str, str]:
    """Map each seven-character physical Pauli string to its logical Pauli."""
    return string_maker(7)
    

def string_maker(length: int) -> dict[str, str]:
    if length == 1:
        return {"I": "NA", "X": "NA", "Z": "NA", "Y": "NA"}
    elif length == 7:
        prev_strings = string_maker(6)
        final_strings = {}
        for string in prev_strings:
            for gate in PAULIS:
                new_code = gate + string
                final_strings.update({new_code: logical_pauli(new_code)})

        return final_strings
    else:
        prev_strings = string_maker(length - 1)
        final_strings = {}
        for string in prev_strings:
            for gate in PAULIS:
                final_strings.update({gate + string: "NA"})

    return final_strings

    

