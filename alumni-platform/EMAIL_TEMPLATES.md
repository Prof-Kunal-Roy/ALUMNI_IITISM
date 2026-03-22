<!-- Email Templates for Alumni Mentoring Platform -->

<!-- 1. Welcome Email -->
<template name="welcome_email">
Subject: Welcome to IIT(ISM) Alumni Mentoring Platform!

Body:
Dear {first_name},

Welcome to the IIT(ISM) Dhanbad Alumni Mentoring Platform!

We're excited to have you join our community of mentors and mentees dedicated to professional growth and knowledge sharing.

Your Account Details:
- Email: {email}
- User Type: {user_type}
- Registration Date: {registration_date}

Next Steps:
1. Complete your profile to help mentors/mentees find you
2. Add your expertise and professional background
3. Upload a profile picture (optional but recommended)
4. Browse and connect with our alumni community

Get Started: {platform_url}

If you have any questions, feel free to reach out to us at support@alumni-platform.com

Best regards,
IIT(ISM) Alumni Mentoring Platform Team
</template>

<!-- 2. OTP Email -->
<template name="otp_email">
Subject: Your OTP for IIT(ISM) Alumni Platform

Body:
Dear User,

Your One-Time Password (OTP) for logging into the IIT(ISM) Alumni Mentoring Platform is:

{otp_code}

This OTP is valid for 10 minutes. Please do not share this code with anyone.

If you didn't request this OTP, you can safely ignore this email.

Platform URL: {platform_url}

Regards,
IIT(ISM) Alumni Mentoring Platform
</template>

<!-- 3. Mentorship Program Created -->
<template name="mentorship_created">
Subject: New Mentorship Program Started!

Body:
Dear {mentee_name},

Great news! Your mentorship program with {mentor_name} has been created successfully!

Program Details:
- Program Type: {program_type}
- Title: {program_title}
- Mentor: {mentor_name} ({mentor_company})
- Duration: {duration} months
- Planned Sessions: {sessions_count}
- Start Date: {start_date}

Next Steps:
1. Schedule your first session with {mentor_name}
2. Share your goals and expectations
3. Prepare your questions in advance

Schedule First Session: {program_url}

We're excited to see your professional growth through this mentorship!

Best regards,
IIT(ISM) Alumni Mentoring Platform Team
</template>

<!-- 4. Mentor Assigned -->
<template name="mentor_assigned">
Subject: You've Been Assigned a New Mentee!

Body:
Dear {mentor_name},

Congratulations! A new mentee has been assigned to your mentorship program.

Mentee Details:
- Name: {mentee_name}
- Department: {mentee_department}
- Batch: {mentee_batch}
- Background: {mentee_background}

Program Details:
- Program Type: {program_type}
- Expected Duration: {duration} months
- Scheduled Sessions: {sessions_count}

First Steps:
1. Review the mentee's profile
2. Schedule your first session
3. Establish goals and expectations
4. Build a positive mentoring relationship

View Program: {program_url}

Thank you for contributing to our alumni community!

Best regards,
IIT(ISM) Alumni Mentoring Platform Team
</template>

<!-- 5. Session Scheduled -->
<template name="session_scheduled">
Subject: Mentoring Session Scheduled - {session_date}

Body:
Dear {user_name},

Your mentoring session has been scheduled!

Session Details:
- Date & Time: {session_date} at {session_time} (IST)
- Duration: {duration} minutes
- Type: {meeting_type}
- Link: {meeting_link}
- Topic: {session_topic}

With: {other_participant_name}

Preparation Tips:
1. Test your video/audio if it's a video call
2. Prepare your questions in advance
3. Find a quiet, comfortable space
4. Join 5 minutes early

View Session: {session_url}

Looking forward to your session!

Best regards,
IIT(ISM) Alumni Mentoring Platform Team
</template>

<!-- 6. Session Reminder -->
<template name="session_reminder">
Subject: Reminder: Your Mentoring Session is Tomorrow!

Body:
Dear {user_name},

This is a friendly reminder that your mentoring session is scheduled for tomorrow!

Session Details:
- Date & Time: {session_date} at {session_time} (IST)
- Duration: {duration} minutes
- Type: {meeting_type}
- Link: {meeting_link}

With: {other_participant_name}

Don't forget to:
1. Mark it in your calendar
2. Test your connection
3. Prepare any materials
4. Be ready 5 minutes early

View Session: {session_url}

See you tomorrow!

Best regards,
IIT(ISM) Alumni Mentoring Platform Team
</template>

<!-- 7. Session Completed -->
<template name="session_completed">
Subject: Thank you for your mentoring session!

Body:
Dear {user_name},

Thank you for participating in today's mentoring session with {other_participant_name}!

Session Summary:
- Date: {session_date}
- Duration: {actual_duration} minutes
- Topic: {session_topic}
- Notes: {session_notes}

What's Next:
1. Schedule your next session
2. Share feedback about the session
3. Work on action items discussed
4. Review any resources shared

Schedule Next Session: {program_url}

We appreciate your commitment to professional development!

Best regards,
IIT(ISM) Alumni Mentoring Platform Team
</template>

<!-- 8. Program Review Request -->
<template name="review_request">
Subject: Share Your Mentoring Experience - We'd Love Your Feedback!

Body:
Dear {user_name},

Your mentorship program with {other_participant_name} has been completed!

We'd love to hear about your experience. Your feedback helps us improve the platform and maintain the quality of our mentoring community.

Please take a moment to:
1. Rate your mentoring experience (1-5 stars)
2. Share what went well
3. Suggest areas for improvement
4. Recommend your mentor/mentee to others

Leave Review: {review_url}

Your feedback is valuable and greatly appreciated!

Best regards,
IIT(ISM) Alumni Mentoring Platform Team
</template>

<!-- 9. New Message Notification -->
<template name="message_notification">
Subject: New Message from {sender_name}

Body:
Dear {recipient_name},

You have a new message from {sender_name}:

"{message_preview}"

Read Full Message: {message_url}

Don't forget to reply and keep the conversation going!

Best regards,
IIT(ISM) Alumni Mentoring Platform Team
</template>

<!-- 10. Password Reset -->
<template name="password_reset">
Subject: Reset Your IIT(ISM) Alumni Platform Password

Body:
Dear {first_name},

We received a request to reset your password. Click the link below to create a new password:

Reset Password: {reset_link}

This link will expire in 24 hours.

If you didn't request this password reset, please ignore this email or contact support immediately.

Reset Password: {reset_link}

Best regards,
IIT(ISM) Alumni Mentoring Platform Team
</template>

<!-- 11. Program Completion -->
<template name="program_completed">
Subject: Congratulations! Your Mentorship Program is Complete!

Body:
Dear {user_name},

Congratulations on completing your mentorship program!

Program Summary:
- Mentor: {mentor_name}
- Mentee: {mentee_name}
- Duration: {program_duration} months
- Sessions Completed: {sessions_completed}
- Total Hours: {total_hours}

Impact:
- Goals Achieved: {goals_achieved}
- Skills Developed: {skills_list}
- Career Progress: {career_progress}

What's Next:
1. Leave a review and feedback
2. Stay connected with your mentor/mentee
3. Consider new mentorship opportunities
4. Share your success story

View Program Summary: {program_url}

Thank you for being part of our alumni community!

Best regards,
IIT(ISM) Alumni Mentoring Platform Team
</template>

<!-- 12. Weekly Newsletter -->
<template name="weekly_newsletter">
Subject: Weekly Update - IIT(ISM) Alumni Mentoring Platform

Body:
Dear {first_name},

Here's what's happening in your mentoring community this week:

Your Programs:
- Active Programs: {active_programs}
- Upcoming Sessions: {upcoming_sessions}
- New Connections: {new_connections}

Community Highlights:
- Top Mentors This Week: {top_mentors}
- Success Stories: {success_stories}
- Trending Topics: {trending_topics}

Recommended Actions:
- Schedule a session with {suggested_mentor}
- Check out {resource_title}
- Join {upcoming_event}

View Full Newsletter: {newsletter_url}

Upcoming Events:
- Alumni Networking: {event_date}
- Mentorship Workshop: {event_date}
- Career Fair: {event_date}

Best regards,
IIT(ISM) Alumni Mentoring Platform Team

Manage Email Preferences: {preferences_url}
</template>

---

## Email Configuration Guide

### Setup Email Service (Django)

Edit `config/settings.py`:

```python
# Email Configuration
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'  # or your email provider
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'app-specific-password'  # Use app password for Gmail
DEFAULT_FROM_EMAIL = 'noreply@alumni-platform.com'
```

### Alternative Email Providers

**SendGrid**:
```python
EMAIL_BACKEND = 'sendgrid_backend.SendgridBackend'
SENDGRID_API_KEY = 'your-sendgrid-api-key'
```

**AWS SES**:
```python
EMAIL_BACKEND = 'django_ses.SESBackend'
AWS_SES_REGION_NAME = 'us-east-1'
AWS_SES_REGION_ENDPOINT = 'email.us-east-1.amazonaws.com'
```

### Send Email in Views

```python
from django.core.mail import send_mail

send_mail(
    subject='Welcome to IIT(ISM) Alumni Platform!',
    message='Body text here',
    from_email='noreply@alumni-platform.com',
    recipient_list=['user@example.com'],
    html_message='<html>HTML body here</html>',
    fail_silently=False,
)
```

### Send HTML Emails

```python
from django.template.loader import render_to_string
from django.core.mail import EmailMultiAlternatives

html_content = render_to_string('welcome_email.html', {
    'first_name': 'John',
    'platform_url': 'https://alumni-platform.com'
})

msg = EmailMultiAlternatives(
    subject='Welcome!',
    body='Plain text fallback',
    from_email='noreply@alumni-platform.com',
    to=['user@example.com']
)

msg.attach_alternative(html_content, 'text/html')
msg.send()
```

### Email Best Practices

1. ✅ Use professional sender name
2. ✅ Always include unsubscribe link
3. ✅ Test emails in development first
4. ✅ Use templates for consistency
5. ✅ Monitor bounce rates
6. ✅ Keep emails concise
7. ✅ Include clear call-to-action
8. ✅ Make responsive for mobile

---

**Note**: These are HTML email template examples. Implement them in your Django templates directory and customize as needed.

---

**Last Updated**: March 22, 2024  
**Status**: Ready for Implementation
