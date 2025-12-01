from twilio.rest import Client

# Twilio credentials (replace with your own)
account_sid = "YOUR_ACCOUNT_SID"
auth_token = "YOUR_AUTH_TOKEN"

client = Client(account_sid, auth_token)

# phone numbers
sender = "+9145552311313"   # your Twilio number
receiver = "+917986550355"  # number where you want to send SMS

# message content
msg = input("Enter the SMS you want to send: ")

# sending message
message = client.messages.create(
    body = msg,
    from_ = sender,
    to = receiver
)

print("SMS Sent Successfully!")
print("Message SID:", message.sid)
