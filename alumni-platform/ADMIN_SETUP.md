# 👨‍💼 Admin Setup Guide

## Create Admin Account

### Local Development
```bash
python manage.py createsuperuser
```

Follow prompts:
```
Username: admin
Email: admin@example.com
Password: (secure password)
```

Then login at: http://localhost:8000/admin

---

### Production (Render)

#### Option 1: Via Remote Shell

1. Go to Render dashboard
2. Click your backend service
3. Click "Shell" tab
4. Run command:
```bash
python manage.py createsuperuser
```

#### Option 2: Via Django Extensions

Install django-extensions:
```bash
pip install django-extensions
```

Then use:
```bash
python manage.py shell
```

Inside shell:
```python
from django.contrib.auth.models import User
User.objects.create_superuser('admin', 'admin@example.com', 'securepassword')
```

---

## Admin Panel Features

### Access Admin
- **Local**: http://localhost:8000/admin
- **Production**: https://alumni-platform-backend.onrender.com/admin

### Default Admin Features

#### Users Management
- ✅ Create/Edit/Delete users
- ✅ Manage user profiles
- ✅ Set user types (mentor, mentee)
- ✅ Manage OTPs
- ✅ View user activity

#### Mentorship Management
- ✅ Create programs
- ✅ Assign mentors and mentees
- ✅ Track sessions
- ✅ View reviews and ratings
- ✅ Monitor progress

#### Messages Management
- ✅ View all messages
- ✅ Delete inappropriate messages
- ✅ Monitor user conversations

---

## Initial Setup Checklist

After creating admin account:

- [ ] Create mentor account (for testing)
- [ ] Create mentee account (for testing)
- [ ] Test OTP login
- [ ] Create sample mentorship program
- [ ] Schedule test session
- [ ] Send test message
- [ ] Review admin panel functionality
- [ ] Configure email settings (optional)
- [ ] Set up backup system (optional)

---

## Useful Admin Commands

### Create Test Users
```bash
python manage.py shell
```

Inside shell:
```python
from django.contrib.auth.models import User
from apps.users.models import UserProfile

# Create mentor
mentor = User.objects.create_user('mentor1', 'mentor@example.com', 'password123')
profile = UserProfile.objects.get(user=mentor)
profile.user_type = 'mentor'
profile.company = 'Google'
profile.position = 'Senior Engineer'
profile.years_experience = 8
profile.save()

# Create mentee
mentee = User.objects.create_user('mentee1', 'mentee@example.com', 'password123')
profile = UserProfile.objects.get(user=mentee)
profile.user_type = 'mentee'
profile.batch_year = 2023
profile.save()

# Create mentor program
from apps.mentorship.models import MentorshipProgram

program = MentorshipProgram.objects.create(
    mentor=mentor,
    mentee=mentee,
    program_type='student_excellence',
    title='Career guidance for recent graduate',
    status='active'
)
print(f"Program created: {program}")
```

### View Database Statistics
```bash
python manage.py shell
```

Inside shell:
```python
from django.contrib.auth.models import User
from apps.users.models import UserProfile
from apps.mentorship.models import MentorshipProgram

print(f"Total users: {User.objects.count()}")
print(f"Mentors: {UserProfile.objects.filter(user_type='mentor').count()}")
print(f"Mentees: {UserProfile.objects.filter(user_type='mentee').count()}")
print(f"Programs: {MentorshipProgram.objects.count()}")
print(f"Active programs: {MentorshipProgram.objects.filter(status='active').count()}")
```

### Reset User Password
```bash
python manage.py changepassword username
```

---

## Security Best Practices

✅ **Strong Admin Password**
- Use 12+ characters
- Mix uppercase, lowercase, numbers, symbols
- Don't share with anyone

✅ **Limit Admin Access**
- Only give to trusted people
- Use strong authentication
- Monitor admin activity

✅ **Regular Backups**
- Export admin panel data regularly
- Keep secure copy
- Test restore process

✅ **Monitor Activity**
- Check admin logs regularly
- Review user reports
- Monitor for suspicious activity

---

## Customizing Admin Panel

### Add Custom Admin Action
Edit `apps/users/admin.py`:

```python
@admin.action(description="Mark users as verified")
def make_verified(modeladmin, request, queryset):
    queryset.update(verified=True)

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'user_type', 'company', 'verified')
    actions = [make_verified]
```

### Add Custom Filters
Edit `apps/users/admin.py`:

```python
@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_filter = ('user_type', 'verified', 'batch_year', 'company')
    search_fields = ('user__email', 'company', 'position')
    fieldsets = (
        ('User Info', {'fields': ('user', 'user_type')}),
        ('Profile', {'fields': ('bio', 'headline', 'company', 'position')}),
        ('Academic', {'fields': ('batch_year', 'department')}),
        ('Verification', {'fields': ('verified', 'created_at', 'updated_at')}),
    )
```

---

## Common Admin Tasks

### Task 1: Approve New Mentor
1. Go to Admin → Users → User Profiles
2. Click on mentor profile
3. Check `Verified` checkbox
4. Click Save

### Task 2: Remove Inactive User
1. Go to Admin → Users → Users
2. Find user
3. Click delete
4. Confirm deletion

### Task 3: View Mentorship Progress
1. Go to Admin → Mentorship → Mentorship Programs
2. Click on program
3. View sessions and reviews
4. Check completion status

### Task 4: Monitor Messages
1. Go to Admin → Messages → Messages
2. View sender, recipient, content
3. Delete inappropriate messages if needed
4. Monitor conversation patterns

---

## Troubleshooting Admin Issues

### "Admin panel is blank"
1. Run migrations: `python manage.py migrate`
2. Check apps are registered in settings
3. Restart server

### "Can't login to admin"
1. Check credentials
2. Ensure account is superuser
3. Reset password: `python manage.py changepassword`

### "Missing admin models"
1. Ensure models have `@admin.register()` decorator
2. Check imports in `admin.py`
3. Ensure app is in `INSTALLED_APPS`

---

## Admin Panel API Integration

### Backup Data
```bash
# Export all data
python manage.py dumpdata > backup.json

# Export specific model
python manage.py dumpdata apps.users > users_backup.json
```

### Restore Data
```bash
python manage.py loaddata backup.json
```

### Create Database Dump
```bash
pg_dump database_url > backup.sql
```

---

## Performance Optimization

### Add Indexes to Admin
```python
class Meta:
    indexes = [
        models.Index(fields=['user_type']),
        models.Index(fields=['verified']),
        models.Index(fields=['created_at']),
    ]
```

### Enable Admin Pagination
```python
list_per_page = 50
```

### Optimize Admin Queries
```python
list_select_related = ('user',)
list_prefetch_related = ('sessions',)
```

---

## Admin Notifications

### Setup Email Notifications (Optional)
Edit `config/settings.py`:

```python
ADMINS = [('Your Name', 'your-email@example.com')]

# Email configuration
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'app-password'
```

---

## Regular Maintenance

### Weekly Tasks
- [ ] Review admin logs
- [ ] Check for inactive users
- [ ] Monitor mentorship progress
- [ ] Respond to support requests

### Monthly Tasks
- [ ] Backup database
- [ ] Review statistics
- [ ] Analyze user engagement
- [ ] Plan feature improvements

### Quarterly Tasks
- [ ] Full security audit
- [ ] Performance optimization
- [ ] User satisfaction survey
- [ ] Strategic planning

---

## Admin Support

**For admin-related issues:**
1. Check this guide first
2. Review Django admin documentation
3. Check logs for error messages
4. Contact development team

---

**Remember**: With great admin power comes great responsibility! 🦸

Keep your admin account secure and use it wisely!

---

**Last Updated**: March 22, 2024  
**Status**: Ready for Production
