from crpytology import rse_keygen, rse_enc, rse_dec

p = 529940513
q = 981009509

e, d, n = rse_keygen(p, q)
print(f"Public key: (e={e}, n={n})")

message = 119922200
hidden_message = rse_enc(message, e, n)
print(f"Encrypted message: {hidden_message}")

decrypted_message = rse_dec(hidden_message, d, n)
print(f"Decrypted message: {decrypted_message}")

if message == decrypted_message:
    print("Decryption successful!")