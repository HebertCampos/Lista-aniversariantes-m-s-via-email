import smtplib
from email.message import EmailMessage
from pathlib import Path


class EmailModel:
    def __init__(self, smtp_server, smtp_port, username, password):
        self.smtp_server = smtp_server
        self.smtp_port = smtp_port
        self.username = username
        self.password = password

    def send_email(self, subject, body, to_email, attachment_path=None):
        msg = EmailMessage()
        msg.set_content(body)
        msg['Subject'] = subject
        msg['From'] = self.username
        msg['To'] = to_email

        if attachment_path:
            path = Path(attachment_path)
            if path.exists():
                with path.open('rb') as file:
                    msg.add_attachment(
                        file.read(),
                        maintype='application',
                        subtype='octet-stream',
                        filename=path.name,
                    )

        try:
            with smtplib.SMTP_SSL(self.smtp_server, self.smtp_port, timeout=20) as server:
                server.login(self.username, self.password)
                server.send_message(msg)
        except Exception as exc:
            print(f"Erro ao enviar e-mail: {exc}")
            raise