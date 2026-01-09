import imaplib
import getpass
import email
from email.header import decode_header, make_header

def decode_subject(subject):
    if subject:
        return str(make_header(decode_header(subject)))
    return "(No Subject)"


imap_server = input("Enter IMAP server (e.g., imap.eduvos.com): ")
email_user = input("Enter your email address: ")
password = getpass.getpass("Enter your password: ")

try:
    mail = imaplib.IMAP4_SSL(imap_server)
    mail.login(email_user, password)


    mail.select("INBOX")


    status, message_numbers = mail.search(None, 'UNSEEN')

    if status != 'OK':
        print("No unread messages found.")
    else:
        unread_msg_nums = message_numbers[0].split()
        print(f"Unread emails count: {len(unread_msg_nums)}")

        for num in unread_msg_nums:

            status, data = mail.fetch(num, '(BODY.PEEK[HEADER])')
            if status != 'OK':
                print(f"Failed to fetch email {num.decode()}")
                continue

            raw_email = data[0][1]
            msg = email.message_from_bytes(raw_email)

            subject = decode_subject(msg.get('Subject'))

            print(f"Email ID {num.decode()} - Subject: {subject}")


            mail.store(num, '+FLAGS', '\\Seen')

    mail.logout()
    print("Logged out successfully.")

except Exception as e:
    print(f"An error occurred: {e}")
