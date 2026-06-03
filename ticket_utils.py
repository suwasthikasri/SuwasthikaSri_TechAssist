import random
import string
from datetime import datetime


def generate_ticket_id() -> str:
    """Generate a unique ticket ID in format TKT-YYYYMMDD-XXXX"""
    date_str = datetime.now().strftime("%Y%m%d")
    suffix = ''.join(random.choices(string.digits, k=4))
    return f"TKT-{date_str}-{suffix}"


def get_ticket_message(ticket_id: str, reason: str) -> str:
    """Return a formatted escalation message with ticket ID"""
    return f"""I'm sorry I couldn't resolve this for you directly. I've escalated your issue to our technical support team.

**Your Ticket ID: `{ticket_id}`**

Please save this ticket ID for reference. Our technical team will reach out to you within **2 business hours**.

📋 **Issue Summary:** {reason}
📧 You can also follow up at: **itsupport@hexaware.com**"""
