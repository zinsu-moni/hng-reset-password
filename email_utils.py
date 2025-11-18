from typing import Optional
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail
from config import settings


def send_reset_email(to_email: str, reset_link: str, subject: Optional[str] = None) -> None:
    """Send a password reset email using SendGrid synchronously.

    This function is kept synchronous because SendGrid client is blocking; for high throughput
    consider running in a threadpool or using an async SendGrid wrapper.
    """
    subject = subject or "Your password reset request"
    message = Mail(
        from_email=settings.sendgrid_from_email,
        to_emails=to_email,
        subject=subject,
        html_content=f"<p>To reset your password click the link below (valid for {settings.token_expiry_minutes} minutes):</p>"
                     f"<p><a href=\"{reset_link}\">Reset password</a></p>",
    )

    client = SendGridAPIClient(settings.sendgrid_api_key)
    client.send(message)
