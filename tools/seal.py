"""Verschlüsselt eine JSON-Datei für den Sheet-Tab „Sync“ der System-App.
Aufruf: python3 seal.py <public_key_base64> <payload.json>
Ausgabe: eine Zeile mit 4 Zellen (v1, Schlüssel, IV, Daten) als JSON-Liste, bereit für Sync!A1:D1 oder A2:D2.
"""
import base64, gzip, json, os, sys
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

pub = serialization.load_der_public_key(base64.b64decode(sys.argv[1]))
payload = open(sys.argv[2], "rb").read()
json.loads(payload)  # prüft, dass es gültiges JSON ist
payload = gzip.compress(payload)
key, iv = os.urandom(32), os.urandom(12)
ct = AESGCM(key).encrypt(iv, payload, None)
ek = pub.encrypt(key, padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None))
b = lambda x: base64.b64encode(x).decode()
print(json.dumps(["v2", b(ek), b(iv), b(ct)]))
