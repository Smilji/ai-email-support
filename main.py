from gmail_auth import authenticate_gmail, get_latest_emails
from openai_utils import classify_and_reply
from googleapiclient.discovery import build
import pandas as pd

def main():
    # Authenticate Gmail
    creds = authenticate_gmail()
    service = build('gmail', 'v1', credentials=creds)

    # Fetch latest emails
    emails = get_latest_emails(service, max_results=5)  # Small batch for testing

    results = []
    for email in emails:
        print(f"Processing email: {email['subject'][:50]}...")
        ai_output = classify_and_reply(email['body'])

        results.append({
            'subject': email['subject'],
            'body': email['body'],
            'ai_output': ai_output
        })

    # Save results to CSV
    df = pd.DataFrame(results)
    df.to_csv('email_responses.csv', index=False, encoding='utf-8')
    print("✅ Results saved to email_responses.csv")

if __name__ == '__main__':
    main()