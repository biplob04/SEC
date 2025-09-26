import os
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

def encrypt_data(key: bytes, plaintext: bytes, associated_data: bytes = None) -> bytes:
    """
    Encrypts the given plaintext using AES-GCM.

    :param key: The encryption key (must be 16, 24, or 32 bytes long).
    :param plaintext: The data to encrypt.
    :param associated_data: Optional associated data for additional authentication (its set to None by default).
    :return: The nonce concatenated with the ciphertext and tag.
    """
    aesgcm = AESGCM(key)
    nonce = os.urandom(12)  # AES-GCM standard nonce size is 12 bytes
    ciphertext = aesgcm.encrypt(nonce, plaintext, associated_data)
    return nonce + ciphertext  # Prepend nonce to ciphertext for later use in decryption

def decrypt_data(key: bytes, encrypted_data: bytes, associated_data: bytes = None) -> bytes:
    """
    Decrypts the given encrypted data using AES-GCM.

    :param key: The decryption key (must be 16, 24, or 32 bytes long).
    :param encrypted_data: The data to decrypt (nonce + ciphertext + tag).
    :param associated_data: Optional associated data for additional authentication.
    :return: The decrypted plaintext.
    """
    aesgcm = AESGCM(key)
    nonce = encrypted_data[:12]
    ciphertext = encrypted_data[12:]
    return aesgcm.decrypt(nonce, ciphertext, associated_data)
