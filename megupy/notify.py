import os
import smtplib
from html import escape
from pathlib import Path

from dotenv import load_dotenv, set_key
from email.message import EmailMessage

ENV_FILE = Path.home() / ".MeguPy" / ".env"
load_dotenv(dotenv_path=ENV_FILE)


def configure_email(email, password, receive_changes, recipient=None):
    ENV_FILE.parent.mkdir(parents=True, exist_ok=True)
    set_key(ENV_FILE, "SMTP_EMAIL", email)
    set_key(ENV_FILE, "SMTP_PASSWORD", password)
    set_key(ENV_FILE, "RECEIVE_CHANGE_EMAIL", str(receive_changes).lower())
    set_key(ENV_FILE, "NOTIFICATION_EMAIL", recipient or "")
    os.chmod(ENV_FILE, 0o600)


def load_email_config():
    load_dotenv(dotenv_path=ENV_FILE, override=True)


def send_email(to, about, message, html_message=None):
    load_email_config()
    smtp_email = os.getenv("SMTP_EMAIL")
    smtp_password = os.getenv("SMTP_PASSWORD")
    if smtp_email is None or smtp_password is None:
        raise ValueError("SMTP_EMAIL and SMTP_PASSWORD must be set")

    email = EmailMessage()

    email["From"] = smtp_email
    email["To"] = to
    email["Subject"] = about
    email.set_content(message)
    if html_message:
        email.add_alternative(html_message, subtype="html")

    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.starttls()
        smtp.login(smtp_email, smtp_password)
        smtp.send_message(email)

    return True


def send_test_email():
    load_email_config()
    smtp_email = os.getenv("SMTP_EMAIL")
    recipient = os.getenv("NOTIFICATION_EMAIL") or smtp_email
    if not recipient:
        raise ValueError("Set SMTP_EMAIL or NOTIFICATION_EMAIL before sending a test")

    preference = os.getenv("RECEIVE_CHANGE_EMAIL", "false").lower()
    preference_text = "enabled" if preference in {"true", "1", "yes", "on"} else "disabled"
    send_email(
        recipient,
        "MeguPy | SMTP setup test",
        "This is a test email from MeguPy.\n"
        f"Change notifications are {preference_text}.",
        """\
<html><body style="margin:0;padding:32px;background:#f2f4f7;font-family:Arial,sans-serif;color:#101828">
  <table role="presentation" style="max-width:560px;margin:auto;background:#fff;border:1px solid #eaecf0;border-radius:14px">
    <tr><td style="padding:28px">
      <div style="color:#175cd3;font-size:12px;letter-spacing:1.5px;text-transform:uppercase">MeguPy</div>
      <h1 style="font-size:22px;margin:12px 0">SMTP setup successful</h1>
      <p style="line-height:1.6;color:#475467">This test confirms MeguPy can send email using the configured SMTP account.</p>
      <p style="padding:12px 16px;background:#f2f4f7;border-radius:8px">Change notifications are <b>""" + preference_text + """</b>.</p>
    </td></tr>
  </table>
</body></html>""",
    )
    return recipient


def send_change_notification(job_name, url, excluded, added, modified):
    load_email_config()
    if os.getenv("RECEIVE_CHANGE_EMAIL", "false").lower() not in {"true", "1", "yes", "on"}:
        return False

    smtp_email = os.getenv("SMTP_EMAIL")
    recipient = os.getenv("NOTIFICATION_EMAIL") or smtp_email
    if not recipient:
        raise ValueError("SMTP_EMAIL must be set to send change notifications")

    changes = []
    if excluded:
        changes.append(("Removed", excluded, "#b42318", "#fef3f2"))
    if added:
        changes.append(("Added", added, "#067647", "#ecfdf3"))
    if modified:
        changes.append(("Modified", modified, "#b54708", "#fffaeb"))

    text_lines = [
        f"API structure changes detected for job '{job_name}'",
        f"URL: {url}",
        f"Summary: {len(excluded)} removed, {len(added)} added, {len(modified)} modified",
        "",
    ]
    html_sections = []

    for title, items, color, background in changes:
        text_lines.append(f"{title}:")
        if title == "Modified":
            text_lines.extend(
                f"~ {path}: {before} -> {after}" for path, before, after in items
            )
            rows = "".join(
                "<tr>"
                f'<td style="padding:10px 12px;border-bottom:1px solid #eaecf0;font-family:monospace">{escape(str(path))}</td>'
                f'<td style="padding:10px 12px;border-bottom:1px solid #eaecf0;color:#667085">{escape(str(before))}</td>'
                f'<td style="padding:10px 12px;border-bottom:1px solid #eaecf0;color:{color};font-weight:600">{escape(str(after))}</td>'
                "</tr>"
                for path, before, after in items
            )
            headers = (
                '<th style="padding:10px 12px;color:#475467;font-weight:600">Field</th>'
                '<th style="padding:10px 12px;color:#475467;font-weight:600">Before</th>'
                '<th style="padding:10px 12px;color:#475467;font-weight:600">After</th>'
            )
        else:
            text_lines.extend(
                f"{'-' if title == 'Removed' else '+'} {path} ({field_type})"
                for path, field_type in items
            )
            rows = "".join(
                "<tr>"
                f'<td style="padding:10px 12px;border-bottom:1px solid #eaecf0;font-family:monospace">{escape(str(path))}</td>'
                f'<td style="padding:10px 12px;border-bottom:1px solid #eaecf0;color:#667085">{escape(str(field_type))}</td>'
                "</tr>"
                for path, field_type in items
            )
            headers = (
                '<th style="padding:10px 12px;color:#475467;font-weight:600">Field</th>'
                '<th style="padding:10px 12px;color:#475467;font-weight:600">Type</th>'
            )

        html_sections.append(
            f'<h2 style="margin:24px 0 8px;color:{color};font-size:15px">{title}</h2>'
            '<table role="presentation" style="width:100%;border-collapse:collapse;background:#fff;border:1px solid #eaecf0;font-size:13px">'
            f'<thead style="background:{background};text-align:left"><tr>{headers}</tr></thead>'
            f"<tbody>{rows}</tbody></table>"
        )

    escaped_url = escape(str(url), quote=True)
    html_message = f"""\
<!doctype html>
<html lang="pt-BR">
<body style="margin:0;padding:32px 16px;background:#f4f1f8;font-family:Arial,Helvetica,sans-serif;color:#211a2c">
  <table role="presentation" style="width:100%;max-width:660px;margin:0 auto;background:#fff;border-radius:16px;overflow:hidden;border:1px solid #e8e1ef">
    <tr><td style="height:5px;padding:0;background:#8b5cf6"></td></tr>
    <tr><td style="padding:26px 30px;background:#241b2f;color:#fff">
      <div style="font-size:11px;letter-spacing:2px;text-transform:uppercase;color:#c4b5fd">MeguPy &nbsp;·&nbsp; API monitor</div>
      <h1 style="margin:12px 0 0;font-size:25px;line-height:1.25">API changes detected</h1>
      <p style="margin:8px 0 0;color:#d6d0dc;font-size:14px">A monitored response has a different structure.</p>
    </td></tr>
    <tr><td style="padding:26px 30px">
      <p style="margin:0 0 6px;color:#7b7285;font-size:12px;text-transform:uppercase;letter-spacing:.7px">Monitored job</p>
      <p style="margin:0 0 20px;font-size:17px;font-weight:700">{escape(str(job_name))}</p>
      <p style="margin:0 0 6px;color:#7b7285;font-size:12px;text-transform:uppercase;letter-spacing:.7px">Endpoint</p>
      <p style="margin:0 0 22px;padding:12px 14px;background:#f8f6fa;border:1px solid #eee8f3;border-radius:8px;word-break:break-all;font-size:13px"><a href="{escaped_url}" style="color:#6d28d9;text-decoration:none">{escape(str(url))}</a></p>
      <table role="presentation" style="width:100%;border-spacing:6px 0;margin:0 -6px 14px;text-align:center">
        <tr>
          <td style="padding:14px 8px;background:#fff1f0;border-radius:9px;color:#b42318"><b style="font-size:21px">{len(excluded)}</b><br><small style="font-size:11px">Removed</small></td>
          <td style="padding:14px 8px;background:#ecfdf3;border-radius:9px;color:#067647"><b style="font-size:21px">{len(added)}</b><br><small style="font-size:11px">Added</small></td>
          <td style="padding:14px 8px;background:#fff7e6;border-radius:9px;color:#b54708"><b style="font-size:21px">{len(modified)}</b><br><small style="font-size:11px">Modified</small></td>
        </tr>
      </table>
      {''.join(html_sections)}
    </td></tr>
    <tr><td style="padding:16px 30px;border-top:1px solid #eee8f3;background:#fcfbfd;color:#8b8294;font-size:11px">Automated report from MeguPy</td></tr>
  </table>
</body>
</html>"""

    return send_email(
        recipient,
        f"MeguPy | API changes detected: {job_name}",
        "\n".join(text_lines),
        html_message,
    )

