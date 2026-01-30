import smtplib
from flask import Flask, request, redirect
from email.mime.text import MIMEText

app = Flask(__name__)
clicks = {}

# === Part 1: Send Simulated Phishing Email ===
def send_phishing_email(to_email, user_id):
    phishing_link = f"http://localhhost:5000/click/{user_id}"
    msg = MIMEText(f"Please review this document: {phishing_link}")
    msg["Subject"] = "Urgent: Document Review"
    msg["From"] = "it-security@yourcompany.com"
    msg["To"] = to_email

    # Send the email
    with smtplib.SMTP("localhost", 1025) as server:
        server.send_message(msg)

    print(f"Email sent to {to_email} with link {phishing_link}")

# === Part 2: Web Server to Track Clicks ===
@app.route("/click/<user_id>")
def track_click(user_id):
    clicks[user_id] = clicks.get(user_id, 0) + 1
    print(f"User {user_id} clicked the link!")
    return redirect("https://www.yourcompany.com/training/phishing-awareness")

@app.route("/results")
def show_results():
    return "<br>".join([f"{user}: {count} clicks" for user, count in clicks.items()])

# === Example Usage ===
if __name__ == "__main__":
    # Simulate sending emails
    send_phishing_email("employee1@example.com", "employee1")
    send_phishing_email("employee2@example.com", "employee2")

    # Run web server
    app.run(debug=True)



