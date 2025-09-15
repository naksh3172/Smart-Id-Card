from twilio.rest import Client

# Replace with your Twilio account SID and Auth token
account_sid = 'your_account_sid'
auth_token = 'your_auth_token'

client = Client(account_sid, auth_token)

def send_sms(to_number, message):
    message = client.messages.create(
        body=message,
        from_='+1234567890',  # Your Twilio number
        to=to_number
    )
    print(f"SMS sent to {to_number}: {message.sid}")
