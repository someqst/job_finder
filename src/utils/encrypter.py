import base64
import json
import os

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from core.config import Settings


class Encrypter:
    def __init__(self, settings: Settings):
        self.key = settings.ENCRYPTION_KEY.get_secret_value()

    def encrypt_token(self, token: str) -> str:
        aes = AESGCM(self.key)

        nonce = os.urandom(12)

        ciphertext = aes.encrypt(
            nonce,
            token.encode("utf-8"),
            None,
        )

        encrypted = nonce + ciphertext

        return base64.b64encode(encrypted).decode("ascii")

    def decrypt_token(self, encrypted_token: str) -> str:
        aes = AESGCM(self.key)

        encrypted = base64.b64decode(encrypted_token)

        nonce = encrypted[:12]
        ciphertext = encrypted[12:]

        plaintext = aes.decrypt(
            nonce,
            ciphertext,
            None,
        )

        return plaintext.decode("utf-8")

    def decrypt_cookies(self, encrypted_cookies: str):
        string_cookies = self.decrypt_token(encrypted_cookies)

        return json.loads(string_cookies)
