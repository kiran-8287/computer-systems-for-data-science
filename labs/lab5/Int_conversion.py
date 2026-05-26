
# =========================================================
# Part 1: Binary → Decimal
# =========================================================

def binary_to_decimal(binary_str):
    """
    Convert a binary string to decimal manually.

    Example:
        "1011" -> 11
    """

    # TODO 1:
    # Validate input:
    # - Raise ValueError if string is empty
    # - Raise ValueError if any character is not '0' or '1'
    if(binary_str == ""):
        raise ValueError("String cant be empty")
    for c in binary_str:
        if c != '0' and c != '1':
            raise ValueError("String should only contain 0s and 1s")
    
    # TODO 2:
    # Initialize:
    # decimal = 0
    # power = 0
    decimal = 0
    power = 0

    # TODO 3:
    # Traverse from right to left
    # For each bit:
    #   - Convert char to integer
    #   - Multiply by (2 ** power)
    #   - Add to decimal
    #   - Increment power
    for c in binary_str[::-1]:
        t = int(c)
        t = t*2**power
        decimal += t
        power+=1
    
    # TODO 4:
    # Return the final decimal value
    return decimal



# =========================================================
# Part 2: Decimal (0–15) → Single Hex Digit
# =========================================================

def decimal_to_hex_digit(value):
    """
    Convert a number 0-15 into its hex character.
    Example:
        10 -> 'A'
        15 -> 'F'
    """

    # TODO 5:
    # Raise ValueError if value < 0 or value > 15
    if value < 0 or value > 15:
        raise ValueError("Value should be in the range of 0-15")

    # TODO 6:
    # If value < 10:
    #     return corresponding digit as string
    # Else:
    #     Convert 10–15 to 'A'–'F'
    #     Hint: ASCII math OR use string indexing "ABCDEF"

    if value < 10:
        return str(value)
    else:
        temp ="ABCDEF"
        return(temp[value-10])

# =========================================================
# Part 3: Binary → Hexadecimal
# =========================================================

def binary_to_hex(binary_str):
    """
    Convert a binary string to hexadecimal manually.
    Example:
        "10101111" -> "AF"
    """

    # TODO 7:
    # Validate binary input (reuse logic or re-check)
    if(binary_str == ""):
        raise ValueError("String cant be empty")
    for c in binary_str:
        if c != '0' and c != '1':
            raise ValueError("String should only contain 0s and 1s")
    # TODO 8:
    # Pad the string with leading zeros
    # so that length is multiple of 4
    pad = len(binary_str)%4
    if(pad != 0):
        binary_str = "0"*(4-pad) + binary_str    
        
    # TODO 9:
    # Split into 4-bit groups
    # For each group:
    #     - Convert group to decimal (call binary_to_decimal)
    #     - Convert decimal to hex digit (call decimal_to_hex_digit)
    #     - Append to result string
    l = []
    for i in range(0,len(binary_str),4):
        grp = binary_str[i:i+4]
        l.append(grp)
    result = ""
    for grp in l:
        grp = binary_to_decimal(grp)
        grp = decimal_to_hex_digit(grp)
        result = result+grp
    # TODO 10:
    # Remove leading zeros from result (but return "0" if empty)
    if(result == "" or result == "0"):
        return "0"
    return result.lstrip('0')


# =========================================================
# ===================== TEST SECTION ======================
# =========================================================

def run_tests():
    print("Running tests...")
    print("-" * 40)

    # ---------------------------
    # Binary → Decimal Tests
    # ---------------------------
    decimal_tests = [
        ("0", 0),
        ("1", 1),
        ("10", 2),
        ("1011", 11),
        ("11111111", 255),
        ("100000000", 256),
    ]

    for binary, expected in decimal_tests:
        result = binary_to_decimal(binary)
        assert result == expected, f"FAILED: {binary} -> {result}, expected {expected}"
        print(f"PASS: {binary} -> {result}")

    # ---------------------------
    # Decimal → Hex Digit Tests
    # ---------------------------
    hex_digit_tests = [
        (0, "0"),
        (9, "9"),
        (10, "A"),
        (15, "F"),
    ]

    for number, expected in hex_digit_tests:
        result = decimal_to_hex_digit(number)
        assert result == expected, f"FAILED: {number} -> {result}, expected {expected}"
        print(f"PASS: {number} -> {result}")

    # ---------------------------
    # Binary → Hex Tests
    # ---------------------------
    hex_tests = [
        ("0", "0"),
        ("1", "1"),
        ("1010", "A"),
        ("1111", "F"),
        ("10101111", "AF"),
        ("11111111", "FF"),
        ("100000000", "100"),
    ]

    for binary, expected in hex_tests:
        result = binary_to_hex(binary)
        assert result == expected, f"FAILED: {binary} -> {result}, expected {expected}"
        print(f"PASS: {binary} -> {result}")

    print("-" * 40)
    print("All tests passed successfully!")


# =========================================================
# Main Guard
# =========================================================

if __name__ == "__main__":
    run_tests()
