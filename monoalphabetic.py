def monoalphabetic_encrypt(text, key_map):
    encrypted_text = ""
    text = text.lower()
    for char in text:
        if 'a' <= char <= 'z':
            encrypted_text += key_map.get(char, char)
        else:
            encrypted_text += char
    return encrypted_text

def monoalphabetic_decrypt(encrypted_text, key_map):
    decrypted_text = ""
    reverse_key_map = {v: k for k, v in key_map.items()}
    for char in encrypted_text:
        if 'a' <= char <= 'z':
            decrypted_text += reverse_key_map.get(char, char)
        else:
            decrypted_text += char
    return decrypted_text

encryption_key = {
'a': 'x', 'b': 'n', 'c': 'c', 'd': 'p', 'e': 'y',
'f': 'v', 'g': 'z', 'h': 'q', 'i': 'j', 'k': 'm',
'l': 'o', 'm': 'l', 'n': 'u', 'o': 'h', 'p': 'g',
'q': 'w', 'r': 'f', 's': 'd', 't': 'r', 'u': 'i',
'v': 's', 'w': 'a', 'x': 'b', 'y': 'k', 'z': 't',
}

plain_text = "hello world"

encrypted_text = monoalphabetic_encrypt(plain_text, encryption_key)
print(f"평문: {plain_text}")
print(f"암호화된 텍스트: {encrypted_text}")

decrypted_text = monoalphabetic_decrypt(encrypted_text, encryption_key)
print(f"암호문: {encrypted_text}")
print(f"복호화된 텍스트: {decrypted_text}")