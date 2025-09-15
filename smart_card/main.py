from access_control import check_card
from send_sms import send_sms

def process_card(card_id):
    success, name, phone, timestamp = check_card(card_id)
    if success:
        print(f"Access granted for {name} at {timestamp}")
        msg = f"Hello {name}, entry recorded at {timestamp}."
        send_sms(phone, msg)
    else:
        print("Access denied: Card not registered.")

if __name__ == "__main__":
    # Simulated card read; replace with your NFC code integration
    test_card_id = '04A224B36C'  # Sample UID
    process_card(test_card_id)
