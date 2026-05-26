
import struct


# =========================================================
# Part 1: Convert Fractional Part to Binary
# =========================================================

def fractional_to_binary(fraction, bits=30):
    """
    Convert fractional part (0 < fraction < 1) into binary string.
    Example: 0.625 → "101"
    """

    # TODO 1:
    # Initialize an empty string to store binary digits.
    temp = ""
    # TODO 2:
    # Repeat up to 'bits' times:
    #   - Multiply fraction by 2
    #   - If result >= 1:
    #         append '1'
    #         subtract 1 from fraction
    #     else:
    #         append '0'
    #   - Stop early if fraction becomes 0
    for i in range(bits):
        fraction *= 2
        res = fraction
        if(res >= 1):
            temp = temp + '1'
            fraction = fraction - 1
        else:
            temp = temp + '0'
        if(fraction == 0):
            break
    return temp

# =========================================================
# Part 2: Manual IEEE Conversion
# =========================================================

def float_to_ieee754(value):
    """
    Return (sign_bit, exponent_bits, mantissa_bits)
    """

    # TODO 3:
    # Handle zero as a special case:
    # Return sign=0, exponent=00000000, mantissa=23 zeros
    if(value == 0):
        return ("0","00000000",23*"0")
    sign = "0"
    exponent = ""
    mantissa = ""
    # TODO 4:
    # Determine sign bit:
    # If value < 0 → sign = "1"
    # Else → sign = "0"
    # Work with absolute value afterward.
    if(value < 0):
        sign = "1"
        value = -value

    # TODO 5:
    # Separate integer part and fractional part.
    int_part = int(value)
    fraction = value - int_part
    
    # TODO 6:
    # Convert integer part to binary.
    # (You may use bin() here OR implement manually if required.)
    bin_int = bin(int_part)[2:]
    
    # TODO 7:
    # Convert fractional part to binary using fractional_to_binary().
    bin_fraction = fractional_to_binary(fraction,bits = 30)
    # TODO 8:
    # Normalize the binary number:
    #
    # Case A: integer part ≠ 0
    #   exponent = (length of integer binary - 1)
    #   mantissa = remaining bits after leading 1
    #
    # Case B: integer part == 0
    #   Find first '1' in fraction binary
    #   exponent = -(position + 1)
    #   mantissa = remaining bits after that first 1
    if(int_part !=0):
        exponent = len(bin_int)-1
        mantissa = bin_int[1:] + bin_fraction
    else:
        idx = bin_fraction.find('1')
        exponent = -(idx+1)
        mantissa = bin_fraction[idx+1:]
    # TODO 9:
    # Apply bias:
    # biased_exponent = exponent + 127
    biased_exponent = exponent + 127
    # TODO 10:
    # Convert biased exponent to 8-bit binary string.
    biased_exponent = format(biased_exponent,'08b')
    # TODO 11:
    # Trim or pad mantissa to exactly 23 bits.
    if(len(mantissa) > 23):
        mantissa = mantissa[0:23]
    elif(len(mantissa) < 23):
        mantissa = mantissa + '0'*(23-len(mantissa))
    return(sign,biased_exponent,mantissa)


# =========================================================
# Part 3: Reconstruct Float from IEEE Fields
# =========================================================

def ieee754_to_float(sign, exponent, mantissa_binary):
    """
    Reconstruct float using:
    (-1)^sign * (1.mantissa) * 2^(exponent - 127)
    """

    # TODO 12:
    # Convert exponent_binary from binary to integer.
    # Subtract bias (127).
    exponent = int(exponent,2)-127

    # TODO 13:
    # Compute mantissa value:
    # Start with 1 (implicit leading 1)
    # For each bit in mantissa:
    #   if bit is '1':
    #       add 2^-(position)
    mantissa = 1.0
    for i in range(len(mantissa_binary)):
        if mantissa_binary[i] == '1':
            mantissa += 2**(-(i+1))
    # TODO 14:
    # Compute final value:
    # value = mantissa × 2^(exponent)
    value = mantissa * 2**(exponent)
    # TODO 15:
    # Apply sign:
    # If sign == "1", make value negative.
    if sign == "1":
        value = -value
    return value

# =========================================================
# Part 4: Verification (Do NOT modify logic here)
# =========================================================

def actual_ieee_representation(value):
    packed = struct.pack('!f', value)
    bits = ''.join(f'{byte:08b}' for byte in packed)
    return bits[0], bits[1:9], bits[9:]


# =========================================================
# Demonstration Function
# =========================================================

def demonstrate(value):
    print("=" * 60)
    print(f"Input Value: {value}")
    print("=" * 60)

    sign, exponent, mantissa = float_to_ieee754(value)

    print("Manual IEEE-754 Breakdown:")
    print("Sign Bit       :", sign)
    print("Exponent Bits  :", exponent)
    print("Mantissa Bits  :", mantissa)

    reconstructed = ieee754_to_float(sign, exponent, mantissa)

    print("\nReconstructed Value (Manual):", reconstructed)
    print("Python Stored Value         :", float(value))

    actual_sign, actual_exp, actual_man = actual_ieee_representation(value)

    print("\nActual Stored IEEE (Python):")
    print("Sign Bit       :", actual_sign)
    print("Exponent Bits  :", actual_exp)
    print("Mantissa Bits  :", actual_man)

    print("=" * 60)


# =========================================================
# Test Cases
# =========================================================

if __name__ == "__main__":

    test_values = [
        5.75,
        0.5,
        0.1,
        -13.25,
        1.0 / 3.0
    ]

    for val in test_values:
        demonstrate(val)
