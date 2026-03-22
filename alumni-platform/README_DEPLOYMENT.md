# 🎓 IIT(ISM) Dhanbad Alumni Mentoring Platform

## ✨ Complete Full-Stack Application

Production-ready Django REST API + React Frontend for mentoring platform.

---

## 📋 Quick Links

- **Frontend**: https://alumni-platform-frontend.onrender.com (Deploy yourself)
- **Backend API**: https://alumni-platform-backend.onrender.com/api (Deploy yourself)
- **Admin Panel**: https://alumni-platform-backend.onrender.com/admin
- **GitHub**: Push this code to your repository

---

## 🚀 QUICK START - Deploy in 15 Minutes

### Prerequisites
- ✅ GitHub account (free)
- ✅ Render account (free, sign up with GitHub)
- ✅ This code repository

### Step-by-Step Deployment

#### **Step 1: Push Code to GitHub (5 minutes)**

```bash
# Initialize git
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit: Alumni mentoring platform"

# Rename branch to main
git branch -M main

# Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/alumni-platform.git

# Push to GitHub
git push -u origin main
```

#### **Step 2: Deploy Backend to Render (5 minutes)**

1. Go to https://render.com
2. Click **"New +"** → **"Web Service"**
3. Connect your GitHub account
4. Select **"alumni-platform"** repository
5. Fill in the form:
   ```
   Name: alumni-platform-backend
   Environment: Python
   Build Command: pip install -r requirements.txt && python manage.py migrate
   Start Command: gunicorn config.wsgi:application --bind 0.0.0.0:$PORT
   ```
6. Add Environment Variables:
   ```
   SECRET_KEY: [Auto-generate - just leave blank, Render will generate]
   DEBUG: False
   ALLOWED_HOSTS: alumni-platform-backend.onrender.com
   ```
7. Click **"Create Web Service"**
8. Wait 3-5 minutes for deployment

**Your Backend URL**: `https://alumni-platform-backend.onrender.com`

#### **Step 3: Deploy Frontend to Render (5 minutes)**

1. Go to https://render.com
2. Click **"New +"** → **"Web Service"**
3. Select **"alumni-platform"** repository again
4. Fill in the form:
   ```
   Name: alumni-platform-frontend
   Environment: Node
   Build Command: cd frontend && npm install && npm run build
   Start Command: npx serve -s frontend/build -l 3000
   ```
5. Add Environment Variables:
   ```
   NODE_VERSION: 18
   REACT_APP_API_URL: https://alumni-platform-backend.onrender.com/api
   ```
6. Click **"Create Web Service"**
7. Wait 3-5 minutes for deployment

**Your Frontend URL**: `https://alumni-platform-frontend.onrender.com`

---

## ✅ Verify Deployment

### Test Backend
```bash
# Health check
curl https://alumni-platform-backend.onrender.com/api/health/

# Response: {"status":"ok"}
```

### Test Frontend
Open in browser: `https://alumni-platform-frontend.onrender.com`

You should see the landing page with:
- Navigation bar
- Hero section
- Features
- Login button

---

## 📱 Use the Application

### Login with OTP
1. Click "Login" button
2. Enter your email
3. Click "Send OTP"
4. You'll see test OTP in response (for demo)
5. Enter OTP to login
6. View dashboard

### Features Available
- ✅ User authentication (OTP-based)
- ✅ Profile management
- ✅ Find mentors
- ✅ Create mentorship programs
- ✅ Schedule sessions
- ✅ Send messages
- ✅ View progress

---

## 🔧 Local Development Setup

If you want to run locally:

### Backend Setup
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser

# Run server
python manage.py runserver
```

Backend runs at: `http://localhost:8000`

### Frontend Setup
```bash
cd frontend
npm install
npm start
```

Frontend runs at: `http://localhost:3000`

---

## 📊 API Endpoints

### Authentication
```
POST /api/token/ - Get JWT token
POST /api/token/refresh/ - Refresh token
POST /api/users/send_otp/ - Send OTP to email
POST /api/users/verify_otp/ - Verify OTP and login
```

### Users
```
GET /api/users/me/ - Get current user profile
PUT /api/users/me/profile/ - Update profile
GET /api/users/profiles/ - List all user profiles
POST /api/users/register/ - Register new user
```

### Mentorship
```
GET /api/mentorship/programs/ - List user's programs
POST /api/mentorship/programs/ - Create new program
GET /api/mentorship/sessions/ - List sessions
POST /api/mentorship/sessions/ - Create session
GET /api/mentorship/reviews/ - List reviews
POST /api/mentorship/reviews/ - Create review
```

### Messages
```
GET /api/messages/ - List all messages
POST /api/messages/ - Send message
GET /api/messages/conversations/ - Get conversations
```

---

## 🗄️ Database

Render provides free PostgreSQL database with:
- 1 GB storage
- 10 connections
- Automatic backups
- HTTPS connection

To add database to your deployment:
1. In Render dashboard, click **"New +"** → **"PostgreSQL"**
2. Name: `alumni-platform-db`
3. Accept defaults
4. Copy `DATABASE_URL`
5. Add to backend environment variables

---

## 🔐 Security Checklist

- ✅ Change `SECRET_KEY` (Render auto-generates)
- ✅ Set `DEBUG = False` (production)
- ✅ Set `ALLOWED_HOSTS` correctly
- ✅ Use HTTPS everywhere (Render provides free SSL)
- ✅ Set up email verification (SendGrid or similar)
- ✅ Regular security updates
- ✅ Monitor logs for errors
- ✅ Use environment variables for secrets

---

## 🚨 Troubleshooting

### Backend won't start
```
Check logs in Render dashboard:
1. Go to service
2. Click "Logs" tab
3. Look for error messages
4. Common issues:
   - Missing environment variables
   - Database connection error
   - Migration failure
```

### Frontend shows blank page
```
1. Check browser console (F12)
2. Ensure API_URL is correct
3. Check CORS settings in backend
4. Verify backend is running
```

### Can't login
```
1. Check if backend is running
2. Verify API endpoint in browser console
3. Check email format
4. Wait for OTP to be sent (2-3 seconds)
```

### Database issues
```
1. Ensure DATABASE_URL is set
2. Check database is running
3. Run migrations: python manage.py migrate
4. Check database credentials
```

---

## 📈 Scaling Tips (After Free Tier)

Once you exceed free tier:

### Upgrade Options
- **Render Starter Plan**: $7/month (recommended)
- **AWS EC2**: t3.micro free tier or t3.small paid
- **DigitalOcean**: $5/month basic droplet
- **Heroku**: $7/month basic dyno

### Database Options
- **Render PostgreSQL**: $15/month (recommended)
- **AWS RDS**: $12+/month
- **DigitalOcean Managed DB**: $15/month

### Performance Optimization
1. Add caching (Redis)
2. Use CDN for static files (CloudFlare)
3. Optimize database queries
4. Enable gzip compression
5. Minify CSS/JS

---

## 📝 Environment Variables Reference

### Backend (.env)
```
SECRET_KEY=your-secret-key
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://user:password@host:5432/db
CORS_ALLOWED_ORIGINS=https://frontend.yourdomain.com
```

### Frontend (.env)
```
REACT_APP_API_URL=https://api.yourdomain.com/api
```

---

## 🔗 Useful Links

- **Render Documentation**: https://render.com/docs
- **Django Documentation**: https://docs.djangoproject.com
- **React Documentation**: https://react.dev
- **PostgreSQL Documentation**: https://www.postgresql.org/docs
- **REST Framework**: https://www.django-rest-framework.org

---

## 📞 Support & Documentation

### Project Docs
- `IMPLEMENTATION_GUIDE.md` - Technical details
- `QUICK_START_GUIDE.md` - Local setup guide
- `BUSINESS_PLAN.md` - Business strategy
- `README.md` - Project overview

### Get Help
- Check logs in Render dashboard
- Read error messages carefully
- Google the error message
- Check documentation links above
- Create GitHub issue

---

## 🎉 Congratulations!

Your alumni mentoring platform is now live! 🚀

### Next Steps:
1. ✅ Create admin account
2. ✅ Customize settings
3. ✅ Add more features
4. ✅ Invite alumni
5. ✅ Monitor usage

---

## 📄 File Structure

```
alumni-platform/
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── apps/
│   ├── users/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── urls.py
│   │   └── ...
│   ├── mentorship/
│   │   └── ...
│   └── messages/
│       └── ...
├── frontend/
│   ├── src/
│   │   ├── App.js
│   │   ├── App.css
│   │   └── ...
│   ├── package.json
│   └── ...
├── Dockerfile
├── requirements.txt
├── manage.py
├── render.yaml
└── .env.example
```

---

## 🚀 Deploy Today!

You have everything needed. Just follow the 3 steps above and your platform will be live in 15 minutes!

**Questions?** Check the guides in the documentation or create a GitHub issue.

Happy building! 🎓

---

**Version**: 1.0.0  
**Last Updated**: March 22, 2024  
**Status**: Production Ready
