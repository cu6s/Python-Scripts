import poplib
import getpass
from email import parser
from email.header import decode_header, make_header


pop3_server = input("Enter POP3 server (e.g., pop.eduvos.com): ")
email_account = input("Enter your email address: ")
password = getpass.getpass("Enter your password: ")

try:

    mail_server = poplib.POP3_SSL(pop3_server, 995)
    mail_server.user(email_account)
    mail_server.pass_(password)


    num_messages = len(mail_server.list()[1])
    print(f"Number of emails: {num_messages}")

    for i in range(1, num_messages + 1):

        response, lines, octets = mail_server.retr(i)
        msg_content = b"\r\n".join(lines).decode('utf-8', errors='ignore')

        msg = parser.Parser().parsestr(msg_content)


        subject = msg.get('Subject', '(No Subject)')
        decoded_subject = str(make_header(decode_header(subject)))

        print(f"Email #{i}: {decoded_subject}")


    delete_index = 1
    mail_server.dele(delete_index)
    print(f"Email #{delete_index} marked for deletion.")

    mail_server.quit()
    print("Disconnected from server.")

except Exception as e:
    print(f"Error: {e}")
