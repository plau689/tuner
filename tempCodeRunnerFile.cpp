ciphertext = "' 3r&+r'?77!:r$r1;1>+"
key = ord('?')  # ASCII-код символа '?'
decrypted_message = ''.join(chr(ord(char) ^ key) for char in ciphertext)

print(f'Key: ? -> Decrypted: {decrypted_message}')
