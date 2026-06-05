

def encode(s):
    """
    Encode a string using run-length encoding.
    
    Parameters:
    s (str): Input string to encode
    
    Returns:
    str: RLE encoded string
    """
    if not s:
        return ""
    
    encoded = ""
    count = 1
    
    for i in range(len(s)):
        if i + 1 < len(s) and s[i] == s[i + 1]:
            count += 1
        else:
            encoded += str(count) + s[i]
            count = 1
    
    return encoded

def decode(rle):
    """
    Decode an RLE encoded string back to original.
    
    Parameters:
    rle (str): RLE encoded string (e.g., "3A3B2C1D2A")
    
    Returns:
    str: Decoded original string
    """
    if not rle:
        return ""
    
    decoded = ""
    count_str = ""
    
    for char in rle:
        if char.isdigit():
            count_str += char
        else:
            if count_str:
                count = int(count_str)
                decoded += char * count
                count_str = ""
    
    return decoded

def main():
    print("Run-Length Encoding (RLE) Program")
    print("-" * 35)
    
    # Encoding part
    original = input("Enter a string to encode: ")
    encoded_string = encode(original)
    print(f"Encoded version: {encoded_string}")
    
    # Decoding part
    print("\n" + "-" * 35)
    rle_input = input("Enter an RLE string to decode: ")
    decoded_string = decode(rle_input)
    print(f"Decoded version: {decoded_string}")
    
    # Verification
    print("\n" + "-" * 35)
    print("Verification:")
    print(f"Original: {original}")
    print(f"After decode(encode(original)): {decode(encode(original))}")
    
    if decode(encode(original)) == original:
        print("✓ Verification passed! decode(encode(original)) equals original.")
    else:
        print("✗ Verification failed!")

if __name__ == "__main__":
    main()