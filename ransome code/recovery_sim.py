import os
import base64
import time
import datetime
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
import hashlib

RANSOM_KEY = hashlib.sha256(b"SIMULATED_RANSOM_KEY_2025").digest()
IV = b"1234567890123456"
LOG_FILE = "logs/incident_log.txt"

def log_event(event):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {event}"
    print(log_entry)
    with open(LOG_FILE, 'a') as f:
        f.write(log_entry + "\n")

def decrypt_file(filepath):
    with open(filepath, 'rb') as f:
        encrypted = base64.b64decode(f.read())
    
    cipher = Cipher(
        algorithms.AES(RANSOM_KEY),
        modes.CBC(IV),
        backend=default_backend()
    )
    dec = cipher.decryptor()
    padded = dec.update(encrypted) + dec.finalize()
    
    unpadder = padding.PKCS7(128).unpadder()
    data = unpadder.update(padded) + unpadder.finalize()
    
    original_path = filepath.replace('.locked', '')
    with open(original_path, 'wb') as f:
        f.write(data)
    
    os.remove(filepath)
    return original_path

print("=" * 55)
print("  INCIDENT RESPONSE - RECOVERY PHASE")
print("  Internee.pk Security Team")
print("=" * 55)

log_event("=== RECOVERY PHASE STARTED ===")
log_event("IR STEP 1: Incident detected and contained")
log_event("IR STEP 2: Affected systems isolated from network")
log_event("IR STEP 3: Forensic evidence collection started")

print("\n[IR-1] CONTAINMENT - Isolating affected systems...")
time.sleep(1)
log_event("CONTAINMENT: System network access revoked")

print("[IR-2] ERADICATION - Removing malicious artifacts...")
time.sleep(1)
log_event("ERADICATION: Malicious processes terminated")

print("[IR-3] RECOVERY - Restoring encrypted files...")
log_event("RECOVERY: File decryption started from backup key")

victim_dir = "simulation/victim_files"
locked_files = [f for f in os.listdir(victim_dir) 
                if f.endswith('.locked')]

print(f"[+] Found {len(locked_files)} encrypted files")

for filename in locked_files:
    filepath = os.path.join(victim_dir, filename)
    recovered = decrypt_file(filepath)
    print(f"  [RECOVERED] {filename} → {filename.replace('.locked', '')}")
    log_event(f"RECOVERED: {filename}")
    time.sleep(0.3)

ransom_note = os.path.join(victim_dir, "README_DECRYPT.txt")
if os.path.exists(ransom_note):
    os.remove(ransom_note)
    log_event("CLEANUP: Ransom note removed")

print("\n[IR-4] POST-INCIDENT REVIEW")
log_event("POST-INCIDENT: Systems verified clean")
log_event("POST-INCIDENT: Security patches applied")
log_event("POST-INCIDENT: Staff notified of incident")
log_event("=== RECOVERY COMPLETE ===")

print("\n" + "=" * 55)
print("  RECOVERY COMPLETE")
print(f"  Files Restored: {len(locked_files)}")
print("  Status: ALL SYSTEMS OPERATIONAL")
print("=" * 55)

print("\n[+] Full incident log: logs/incident_log.txt")
