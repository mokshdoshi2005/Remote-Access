import smtplib
import subprocess
import time
import socket
from email.message import EmailMessage

# ================= CONFIGURATION =================
SENDER_EMAIL = "your_email@gmail.com"
SENDER_PASSWORD = "abcd efgh ijkl mnop"  # Paste your 16-char App Password here
RECEIVER_EMAIL = "your_email@gmail.com"  # Send it to yourself
# =================================================

def get_anydesk_id():
    try:
        # Standard path for AnyDesk on Windows
        # If installed elsewhere, change this path
        path = r"C:\Program Files (x86)\AnyDesk\AnyDesk.exe"
        
        # Run command to get ID
        result = subprocess.check_output([path, "--get-id"], shell=True)
        return result.decode("utf-8").strip()
    except Exception as e:
        return f"Error fetching ID: {e}"

def wait_for_internet():
    print("Waiting for internet connection...")
    while True:
        try:
            # Try to connect to Google's public DNS
            socket.create_connection(("8.8.8.8", 53), timeout=5)
            print("Internet connected.")
            return True
        except OSError:
            time.sleep(5)  # Wait 5 seconds and retry

def send_email(anydesk_id):
    msg = EmailMessage()
    msg.set_content(f"""
    Hello,
    
    The Factory PC is now ONLINE.
    
    AnyDesk ID: {anydesk_id}
    
    Time: {time.ctime()}
    """)

    msg['Subject'] = f"Factory PC Online - ID: {anydesk_id}"
    msg['From'] = SENDER_EMAIL
    msg['To'] = RECEIVER_EMAIL

    try:
        # Connect to Gmail SMTP Server
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()  # Secure the connection
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()
        print("Email sent successfully!")
    except Exception as e:
        print(f"Failed to send email: {e}")

def main():
    # 1. Block until internet is available
    wait_for_internet()
    
    # 2. Grab the ID
    id_num = get_anydesk_id()
    
    # 3. Send the email
    send_email(id_num)

if __name__ == "__main__":
    main()
