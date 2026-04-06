import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from config import Config

def send_email(to: str, subject: str, body: str, html_body: str = None):
    """Send email via Gmail SMTP."""
    try:
        msg = MIMEMultipart("alternative")
        msg["From"] = Config.EMAIL_USER
        msg["To"] = to
        msg["Subject"] = subject

        msg.attach(MIMEText(body, "plain"))
        if html_body:
            msg.attach(MIMEText(html_body, "html"))

        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.ehlo()
            server.starttls()
            server.login(Config.EMAIL_USER, Config.EMAIL_PASS)
            server.sendmail(Config.EMAIL_USER, to, msg.as_string())

        print(f"✅ Email sent to {to}")
        return True
    except Exception as e:
        print(f"❌ Email failed: {e}")
        return False


def send_otp_email(to: str, otp: str, name: str):
    plain = f"""Hello {name},

Your RAKSHAK OTP verification code is: {otp}

This OTP is valid for 10 minutes. Do not share it with anyone.

Thank you,
RAKSHAK Team 🩸"""

    html = f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <style>
    body {{ margin:0; padding:0; background:#f4f4f4; font-family:'Segoe UI',sans-serif; }}
    .container {{ max-width:520px; margin:40px auto; background:#ffffff; border-radius:16px; overflow:hidden; box-shadow:0 8px 30px rgba(0,0,0,0.1); }}
    .header {{ background:linear-gradient(135deg,#8B0000,#c0392b); padding:36px 32px; text-align:center; }}
    .header h1 {{ color:#fff; margin:0; font-size:32px; font-weight:900; letter-spacing:3px; }}
    .header p {{ color:rgba(255,255,255,0.85); margin:6px 0 0; font-size:14px; }}
    .body {{ padding:36px 32px; }}
    .body h2 {{ color:#1a1a1a; font-size:20px; margin:0 0 8px; }}
    .body p {{ color:#555; font-size:15px; line-height:1.6; }}
    .otp-box {{ background:linear-gradient(135deg,#8B0000,#c0392b); border-radius:12px; padding:20px; text-align:center; margin:24px 0; }}
    .otp-box span {{ color:#fff; font-size:42px; font-weight:900; letter-spacing:10px; font-family:monospace; }}
    .note {{ background:#fff5f5; border-left:4px solid #c0392b; padding:12px 16px; border-radius:6px; color:#888; font-size:13px; margin-top:16px; }}
    .footer {{ background:#f8f8f8; padding:20px 32px; text-align:center; color:#aaa; font-size:12px; border-top:1px solid #eee; }}
  </style>
</head>
<body>
  <div class="container">
    <div class="header">
      <h1>🩸 RAKSHAK</h1>
      <p>Blood Donor Registry — Email Verification</p>
    </div>
    <div class="body">
      <h2>Hello, {name}!</h2>
      <p>Thank you for registering. Use the OTP below to verify your email address:</p>
      <div class="otp-box">
        <span>{otp}</span>
      </div>
      <div class="note">⏱ This OTP expires in <strong>10 minutes</strong>. Never share it with anyone.</div>
      <p style="margin-top:20px;">Once verified, you'll be part of our life-saving donor network.</p>
    </div>
    <div class="footer">© 2025 RAKSHAK · Blood Donor Registry · Give Blood. Save Lives.</div>
  </div>
</body>
</html>"""

    return send_email(to, "🩸 RAKSHAK — Verify Your Email (OTP)", plain, html)


def send_emergency_email(to: str, donor_name: str, blood_group: str, city: str, hospital: str, contact: str):
    plain = f"""Dear {donor_name},

🚨 URGENT BLOOD REQUEST — RAKSHAK

Blood Group Needed: {blood_group}
City: {city}
Hospital: {hospital}
Contact: {contact}

A life is at stake. Please login to RAKSHAK and respond if you're available.

Thank you for being a hero. 🩸
RAKSHAK Team"""

    html = f"""
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <style>
    body {{ margin:0; padding:0; background:#f4f4f4; font-family:'Segoe UI',sans-serif; }}
    .container {{ max-width:520px; margin:40px auto; background:#ffffff; border-radius:16px; overflow:hidden; box-shadow:0 8px 30px rgba(0,0,0,0.1); }}
    .header {{ background:linear-gradient(135deg,#8B0000,#c0392b); padding:36px 32px; text-align:center; }}
    .header h1 {{ color:#fff; margin:0; font-size:28px; font-weight:900; letter-spacing:2px; }}
    .header p {{ color:rgba(255,255,255,0.85); margin:6px 0 0; }}
    .body {{ padding:36px 32px; }}
    .urgent {{ background:#fff5f5; border:2px solid #c0392b; border-radius:12px; padding:20px; margin:20px 0; }}
    .urgent h3 {{ color:#8B0000; margin:0 0 12px; font-size:18px; }}
    .info-row {{ display:flex; justify-content:space-between; padding:8px 0; border-bottom:1px solid #f0e0e0; }}
    .info-row:last-child {{ border-bottom:none; }}
    .info-label {{ color:#888; font-size:13px; }}
    .info-value {{ color:#1a1a1a; font-weight:600; font-size:14px; }}
    .blood-badge {{ display:inline-block; background:linear-gradient(135deg,#8B0000,#c0392b); color:#fff; padding:6px 16px; border-radius:99px; font-weight:900; font-size:20px; letter-spacing:2px; }}
    .footer {{ background:#f8f8f8; padding:20px 32px; text-align:center; color:#aaa; font-size:12px; border-top:1px solid #eee; }}
  </style>
</head>
<body>
  <div class="container">
    <div class="header">
      <h1>🚨 URGENT BLOOD REQUEST</h1>
      <p>RAKSHAK — Blood Donor Registry</p>
    </div>
    <div class="body">
      <p>Dear <strong>{donor_name}</strong>,</p>
      <p>A patient urgently needs blood. You are a match. Please respond if you are available.</p>
      <div class="urgent">
        <h3>Request Details</h3>
        <div class="info-row"><span class="info-label">Blood Group</span><span class="blood-badge">{blood_group}</span></div>
        <div class="info-row"><span class="info-label">City</span><span class="info-value">{city}</span></div>
        <div class="info-row"><span class="info-label">Hospital</span><span class="info-value">{hospital}</span></div>
        <div class="info-row"><span class="info-label">Contact</span><span class="info-value">{contact}</span></div>
      </div>
      <p>Login to RAKSHAK to confirm your availability. Every second counts.</p>
      <p><strong>Thank you for being a hero. 🩸</strong></p>
    </div>
    <div class="footer">© 2025 RAKSHAK · Blood Donor Registry · Give Blood. Save Lives.</div>
  </div>
</body>
</html>"""

    return send_email(to, f"🚨 RAKSHAK — Urgent Blood Request ({blood_group} needed in {city})", plain, html)
