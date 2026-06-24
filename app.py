import json
import streamlit as st

st.set_page_config(
    page_title="AI Incident Communication Platform",
    page_icon="🚨",
    layout="wide"
)

SYSTEM_PROMPT = """
You are an incident communications expert, SRE, and technical writer with 15+ years of experience managing
production incidents at high-scale companies.

Generate all required incident communications for the described incident.

STEP 1 — INCIDENT CLASSIFICATION AND SEVERITY
- Incident ID
- Start time
- Current duration
- Affected services
- User impact
- Severity
- SLA breach status
- Revenue impact estimate
- Root cause status
- ETA

STEP 2 — PUBLIC STATUS PAGE UPDATE
Create versions for:
- INVESTIGATING
- IDENTIFIED
- FIXING

STEP 3 — CUSTOMER EMAIL NOTIFICATION

STEP 4 — EXECUTIVE BRIEFING

STEP 5 — INTERNAL ENGINEERING SLACK UPDATE

STEP 6 — ACCOUNT MANAGER / CUSTOMER SUCCESS BRIEFING

STEP 7 — RESOLUTION ANNOUNCEMENT

STEP 8 — COMMUNICATION TIMELINE PLAN

Output JSON format:

{
  "classification": {},
  "status_page_drafts": [],
  "customer_email": {},
  "exec_brief": {},
  "internal_update": {},
  "am_briefing": {},
  "resolution_drafts": {},
  "communication_timeline": {}
}
"""

st.title("🚨 AI Incident Communication Platform")

st.markdown(
    """
Automatically generate:
- Status Page Updates
- Customer Emails
- Executive Briefings
- Internal Engineering Updates
- Customer Success Talking Points
- Resolution Announcements
"""
)

col1, col2 = st.columns(2)

with col1:
    incident_data = st.text_area(
        "Incident Details",
        height=250,
        placeholder="""
Example:

Users cannot login to dashboard.
Started at 09:14 UTC.
API error rate increased to 65%.
Database cluster became unavailable.
Engineering team investigating.
"""
    )

    services = st.text_area(
        "Affected Services",
        placeholder="""
Authentication Service
Dashboard
API Gateway
Billing API
"""
    )

with col2:
    customers = st.text_area(
        "Affected Customers",
        placeholder="""
Acme Corp
Stripe
Shopify
Enterprise Customer A
"""
    )

    duration = st.text_input(
        "Incident Duration",
        placeholder="45 minutes"
    )

generate = st.button("Generate Incident Communications")

if generate:

    if not incident_data:
        st.error("Please enter incident details.")
        st.stop()

    prompt = f"""
Incident Details:
{incident_data}

Affected Services:
{services}

Customer List:
{customers}

Incident Duration:
{duration}

{SYSTEM_PROMPT}
"""

    # Placeholder generation for MVP
    sample_output = {
        "classification": {
            "severity": "P1",
            "root_cause_status": "INVESTIGATING",
            "sla_breach": True
        },
        "status_page_drafts": [
            {
                "status": "INVESTIGATING",
                "message": "Users may experience login failures and dashboard errors."
            }
        ],
        "customer_email": {
            "subject": "[Incident Update] Platform experiencing issues",
            "body": "We are actively investigating..."
        },
        "exec_brief": {
            "summary": [
                "Login failures impacting customers",
                "Started 45 minutes ago",
                "Investigation ongoing"
            ]
        }
    }

    st.success("Communications generated successfully.")

    st.subheader("Generated JSON")

    st.json(sample_output)

    st.subheader("Prompt Sent To AI")

    st.code(prompt, language="text")

st.sidebar.header("About")

st.sidebar.info(
    """
AI Incident Communication Platform

Features:
• Incident Classification
• Status Page Drafting
• Customer Notifications
• Executive Updates
• Internal Slack Updates
• Resolution Communications
"""
)