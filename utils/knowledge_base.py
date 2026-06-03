KNOWLEDGE_BASE = {
    "password_reset": {
        "keywords": ["password", "reset", "forgot", "locked out", "can't login", "cannot login", "login issue", "unlock account"],
        "steps": """
1. Go to the self-service portal: https://portal.company.com/reset
2. Enter your registered employee email address.
3. Click 'Send OTP' — check your registered mobile number.
4. Enter the OTP within 5 minutes and set a new password.
5. Password must be 8+ characters with at least 1 uppercase, 1 number, 1 special character.
6. Log in with your new password. Clear browser cache if issues persist.
        """.strip()
    },
    "vpn": {
        "keywords": ["vpn", "network", "internet", "connection", "wifi", "remote access", "not connecting", "slow network", "no internet"],
        "steps": """
1. Ensure you are connected to a stable internet connection first.
2. Open the GlobalProtect VPN client on your device.
3. Enter the VPN server address: vpn.company.com
4. Log in with your employee credentials (same as email login).
5. If MFA is enabled, approve the push notification on your mobile.
6. If connection fails, restart your network adapter: Settings → Network → Disable/Enable.
7. Try restarting the VPN client. If still failing, flush DNS: open CMD → type ipconfig /flushdns
        """.strip()
    },
    "software_installation": {
        "keywords": ["install", "software", "application", "app", "download", "setup", "tool", "license", "ms office", "visual studio", "zoom", "teams"],
        "steps": """
1. Go to the Self-Service Software Portal: https://software.company.com
2. Search for the required software in the catalog.
3. Click 'Request Install' — approval takes up to 2 business hours.
4. Once approved, the software will auto-install via device management (Intune).
5. For urgent needs, contact your manager to expedite approval.
6. Do NOT download software from external websites — it violates IT policy.
        """.strip()
    },
    "hardware": {
        "keywords": ["laptop", "computer", "monitor", "keyboard", "mouse", "printer", "hardware", "device", "screen", "not working", "broken", "slow laptop", "battery"],
        "steps": """
1. Restart the device first — solves most hardware-related software issues.
2. Check all cable connections (power, display, peripherals).
3. For printer issues: remove and re-add the printer via Settings → Printers and Scanners.
4. For slow laptop: check Task Manager (Ctrl+Shift+Esc) for high CPU/memory usage.
5. Run Windows Update: Settings → Windows Update → Check for Updates.
6. If the device is physically damaged, raise a hardware replacement ticket with your asset tag number (sticker on the device).
        """.strip()
    },
    "email_outlook": {
        "keywords": ["email", "outlook", "mail", "inbox", "send", "receive", "calendar", "teams", "microsoft", "office 365", "not syncing", "signature"],
        "steps": """
1. Ensure Outlook is updated: File → Office Account → Update Options → Update Now.
2. If emails are not syncing, go to: File → Account Settings → Repair your account.
3. To set up email signature: File → Options → Mail → Signatures.
4. If Outlook keeps crashing, run in Safe Mode: Press Win+R → type outlook.exe /safe
5. For calendar sync issues, remove and re-add your Exchange account.
6. Clear Outlook cache: File → Account Settings → Data Files → Open File Location → delete .ost file (Outlook will rebuild it).
        """.strip()
    },
    "access_permissions": {
        "keywords": ["access", "permission", "folder", "drive", "share", "denied", "role", "privilege", "admin", "rights", "sharepoint", "file access"],
        "steps": """
1. Identify the exact resource you need access to (folder path, application name, SharePoint URL).
2. Check with your manager if you are authorised to have this access.
3. If authorised, your manager must raise an Access Request via: https://iam.company.com
4. IT will provision the access within 4 business hours after manager approval.
5. For temporary access (project-based), specify the duration in the request.
6. For SharePoint, your manager can directly grant access from the site permissions settings.
        """.strip()
    }
}

SYSTEM_PROMPT = """You are TechAssist, a professional and friendly IT Helpdesk AI Assistant for TechCorp IT Services.

Your job is to help employees resolve common IT issues quickly, clearly, and professionally.

You also have access to company policy documents via RAG (Retrieval Augmented Generation).
When policy context is provided to you, use it to give accurate, policy-backed answers.

You have access to the following IT knowledge base:

PASSWORD RESET:
{password_reset}

VPN / NETWORK ISSUES:
{vpn}

SOFTWARE INSTALLATION:
{software_installation}

HARDWARE ISSUES:
{hardware}

EMAIL / OUTLOOK:
{email_outlook}

ACCESS & PERMISSIONS:
{access_permissions}

RULES:
1. Always respond in a polite, professional, and concise tone.
2. Use the knowledge base steps when the user's issue matches a category.
3. Number your steps clearly so they are easy to follow.
4. If policy context is provided at the top of the user message, reference it in your answer.
5. If the user's issue does NOT match any category in the knowledge base AND no relevant policy context is found, respond EXACTLY with: "ESCALATE: <brief reason>"
6. If the user says the solution didn't work, respond EXACTLY with: "ESCALATE: User reports steps did not resolve the issue"
7. Do NOT make up solutions outside the knowledge base or provided context.
8. Keep responses focused and under 250 words unless detailed steps require more.
9. Always address the user's actual problem directly.
10. Respond in English only.
""".format(
    password_reset=KNOWLEDGE_BASE["password_reset"]["steps"],
    vpn=KNOWLEDGE_BASE["vpn"]["steps"],
    software_installation=KNOWLEDGE_BASE["software_installation"]["steps"],
    hardware=KNOWLEDGE_BASE["hardware"]["steps"],
    email_outlook=KNOWLEDGE_BASE["email_outlook"]["steps"],
    access_permissions=KNOWLEDGE_BASE["access_permissions"]["steps"]
)
