import nfc
import threading

def on_connect(tag):
    print("Card detected with UID:", tag.identifier.hex())
    return False  # disconnect after read

def start_nfc():
    clf = nfc.ContactlessFrontend('usb')
    clf.connect(rdwr={'on-connect': on_connect})

if __name__ == "__main__":
    print("Waiting for NFC card...")
    start_nfc()
