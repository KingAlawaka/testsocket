import json
from smartqc import Wallet

# wallet = Wallet("./smartqc_wallet.json")
# wallet.add_user("Roman Pospisil", "9eaf71c1c38790025d4d067c27ecc5c8d481a5ef3769fceb2dad6180b5202b3e", "GWAhjWPXBkG4oW7aFdkW9Rp5ZabDq6RwKGMZu2QGe5dj", "314159265")
# data = wallet.get_user_data("Roman Pospisil", "314159265")
# print("Loaded key:", data)

# ciphertext = "LkF1zE1CKcLEyyUu0amlWsrFbXZuKGoMGuImVttqMYns2s-VPm8BZC2ZT2TWdzboFPyVvb7aPOmW8hy8MglzzkOU9LoVLbQc4TqVWBfEYRVZ2CWggXQejyyqxiCAVRo9u9IIk5AB7tmrZt4ydY3MmZKIToaGUlmEjQd6nYI5hSj647348hOYX3JjPVHa5FO52ZM6SgEv8xF7BNyefxhhfpvRsgIcdqn1"
# plaintext = Wallet.decrypt_data(ciphertext, "314159265")
# print("decrypted:", plaintext)

# Wallet.generate_qr_code("Roman Pospisil", {"id": "9eaf71c1c38790025d4d067c27ecc5c8d481a5ef3769fceb2dad6180b5202b3e", "private_key": "GWAhjWPXBkG4oW7aFdkW9Rp5ZabDq6RwKGMZu2QGe5dj"}, "314159265", "test.png")
# print("QR code generated: test.png")

# plaintext = Wallet.decode_qr_code("test.png", "314159265")
# print("decrypted:", plaintext)