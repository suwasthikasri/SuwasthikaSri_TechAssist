import random
import string
from datetime import datetime


def generate_ticket_id() -> str:
    """Generate a unique ticket ID: TKT-YYYYMMDD-XXXX"""
    date_str = datetime.now().strftime("%Y%m%d")
    suffix = "".join(random.choices(string.digits, k=4))
    return f"TKT-{date_str}-{suffix}"


def get_ticket_message(ticket_id: str, reason: str) -> str:
    return (
        f"I'm sorry I couldn't resolve this directly. Your issue has been escalated "
        f"to our technical support team.\n\n"
        f"**Your Ticket ID: `{ticket_id}`**\n\n"
        f"Please save this ID for reference. Our team will reach out within **2 business hours**.\n\n"
        f"**Issue Summary:** {reason}\n"
        f"**Follow-up:** itsupport@techcorp.com"
    )
