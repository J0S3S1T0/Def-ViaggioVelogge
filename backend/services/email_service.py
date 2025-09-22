# backend/services/email_service.py

import resend
import os
from dotenv import load_dotenv

load_dotenv()

resend.api_key = os.getenv("RESEND_API_KEY")
FROM_EMAIL = os.getenv("RESEND_FROM_EMAIL")

def send_reset_password_email(to_email: str, reset_link: str):
    """
    Envía un email con el enlace de recuperación de contraseña.
    """
    html_content = f"""
    <h2>¿Olvidaste tu contraseña?</h2>
    <p>Haz clic en el enlace para restablecer tu contraseña:</p>
    <a href="{reset_link}" style="display: inline-block; padding: 10px 20px; background-color: #007BFF; color: white; text-decoration: none; border-radius: 5px;">
        Restablecer Contraseña
    </a>
    <p>Si no solicitaste este cambio, ignora este email.</p>
    """

    try:
        resend.Emails.send({
            "from": FROM_EMAIL,
            "to": to_email,
            "subject": "Recuperación de contraseña - Tu App",
            "html": html_content
        })
        print(f"✅ Email enviado a {to_email}")
    except Exception as e:
        print(f"❌ Error al enviar email: {e}")