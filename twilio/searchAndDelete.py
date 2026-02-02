#Search sent SMS within last 10 days and delete them
from twilio.rest import Client
from datetime import datetime, timedelta
import os

# Your Twilio account SID and Auth Token from environment variables for security
account_sid = os.getenv('TWILIO_ACCOUNT_SID', 'ACXXXXXXXXXXXXXXXX')
auth_token = os.getenv('TWILIO_AUTH_TOKEN','your_auth_token')
client = Client(account_sid, auth_token)
# Define the time range for the last 10 days
end_date = datetime.now()
start_date = end_date - timedelta(days=180)
# Fetch messages sent in the last 10 days
messages = client.messages.list(date_sent_after=start_date, date_sent_before=end_date)
# Delete each message found
for message in messages:
    client.messages(message.sid).delete()
    print(f"Deleted message SID: {message.sid}")