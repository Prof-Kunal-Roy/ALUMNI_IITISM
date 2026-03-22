# 🚨 Troubleshooting Guide

## Common Issues & Solutions

---

## 🔴 Backend Issues

### Issue 1: "ModuleNotFoundError: No module named 'django'"

**Cause**: Virtual environment not activated or dependencies not installed

**Solution**:
```bash
# Activate virtual environment
source venv/bin/activate  # Mac/Linux
venv\Scripts\activate     # Windows

# Install requirements
pip install -r requirements.txt
```

---

### Issue 2: "NameError: name 'models' is not defined" in Django

**Cause**: Missing import in serializers or views

**Solution**: Add this at the top of your file:
```python
from django.db.models import Q
```

---

### Issue 3: "CORS error" when accessing from frontend

**Cause**: CORS not configured properly

**Solution**: Update `config/settings.py`:
```python
CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:8000",
    "https://your-domain.com",
]
```

---

### Issue 4: "Database integrity error" during migration

**Cause**: Migration conflict or existing data

**Solution**:
```bash
# Reset database (be careful!)
python manage.py migrate apps.users zero
python manage.py migrate
```

---

### Issue 5: "Port 8000 already in use"

**Cause**: Another process is using the port

**Solution**:
```bash
# Use different port
python manage.py runserver 8001

# Or kill the process using port 8000
# Mac/Linux:
lsof -i :8000
kill -9 <PID>

# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F
```

---

### Issue 6: "Secret key not found" on production

**Cause**: Missing SECRET_KEY environment variable

**Solution**: 
1. Go to Render dashboard
2. Click your service
3. Go to "Environment"
4. Add: `SECRET_KEY=your-secure-key-here`
5. Redeploy

---

## 🔴 Frontend Issues

### Issue 1: "Cannot find module 'react'" 

**Cause**: Dependencies not installed

**Solution**:
```bash
cd frontend
npm install
npm start
```

---

### Issue 2: "API endpoint returns 404"

**Cause**: Wrong API URL configured

**Solution**: 
1. Check `REACT_APP_API_URL` in `.env`
2. Ensure backend is running
3. Clear browser cache (Ctrl+Shift+Delete)
4. Check browser console for exact error

---

### Issue 3: "Blank white screen"

**Cause**: JavaScript error or build issue

**Solution**:
```bash
# Clear cache and rebuild
rm -rf node_modules package-lock.json
npm install
npm start
```

---

### Issue 4: "OTP login not working"

**Cause**: API not responding or CORS issue

**Solution**:
1. Check if backend is running
2. Test with: `curl http://localhost:8000/api/health/`
3. Check browser Console (F12) for errors
4. Verify CORS settings in backend

---

### Issue 5: "Styles not loading"

**Cause**: CSS file import issue

**Solution**:
1. Ensure `App.css` is imported in `App.js`
2. Clear browser cache
3. Rebuild: `npm run build`

---

## 🟡 Deployment Issues (Render)

### Issue 1: "Build failed" on Render

**Cause**: Missing dependencies or wrong build command

**Solution**:
1. Check Render logs: Click service → Logs tab
2. Common fixes:
   - Wrong Python version: Add `runtime.txt` with `python-3.11.5`
   - Missing requirements: Ensure `requirements.txt` exists
   - Wrong build command: Use `pip install -r requirements.txt && python manage.py migrate`

---

### Issue 2: "Application crashed" after deployment

**Cause**: Runtime error or missing environment variables

**Solution**:
1. Check logs in Render dashboard
2. Add missing environment variables
3. Ensure database is configured
4. Check SECRET_KEY is set

---

### Issue 3: "Frontend shows "Cannot GET /"

**Cause**: Build command incorrect

**Solution**:
1. Ensure build command: `cd frontend && npm install && npm run build`
2. Ensure start command: `npx serve -s frontend/build -l 3000`
3. Check logs for build errors

---

### Issue 4: "Database connection refused"

**Cause**: DATABASE_URL not set or database not running

**Solution**:
1. Add PostgreSQL database in Render
2. Copy DATABASE_URL
3. Add to backend environment variables
4. Redeploy backend

---

## 🟢 Database Issues

### Issue 1: "relation does not exist"

**Cause**: Migrations not run

**Solution**:
```bash
python manage.py migrate
```

---

### Issue 2: "integrity constraint violation"

**Cause**: Data conflicts or duplicate entries

**Solution**:
```bash
# Reset database
python manage.py flush
python manage.py migrate
```

---

## 📊 Debugging Tips

### Enable Debug Mode (Local Only)
```python
# In config/settings.py
DEBUG = True  # Only for development!
```

### Check Logs
```bash
# Backend logs
tail -f /path/to/logs/django.log

# Frontend logs
# Open browser DevTools: F12 → Console tab
```

### Test API Endpoints
```bash
# Health check
curl http://localhost:8000/api/health/

# Send OTP
curl -X POST http://localhost:8000/api/users/send_otp/ \
  -H 'Content-Type: application/json' \
  -d '{"email":"test@example.com"}'
```

---

## 📞 Getting Help

### Check These First
1. ✅ Read error message carefully
2. ✅ Check if service is running
3. ✅ Google the error message
4. ✅ Check logs (Render dashboard or terminal)

### If Still Stuck
1. Check Django docs: https://docs.djangoproject.com
2. Check React docs: https://react.dev
3. Check Render docs: https://render.com/docs
4. Create GitHub issue with full error message and logs

---

## 🧪 Test Everything

### Backend Test
```bash
python manage.py test
```

### Frontend Test
```bash
cd frontend
npm test
```

### Full Integration Test
1. Start backend: `python manage.py runserver`
2. Start frontend: `cd frontend && npm start`
3. Go to http://localhost:3000
4. Test login flow
5. Test API calls

---

## 📝 Performance Issues

### Backend Slow
- Check database queries
- Enable caching (Redis)
- Use pagination: `?page=1`
- Monitor logs for errors

### Frontend Slow
- Check Network tab (DevTools)
- Minimize bundle size
- Enable compression
- Use lazy loading

---

## 🔒 Security Check

- ✅ SECRET_KEY is set (Render auto-generates)
- ✅ DEBUG is False in production
- ✅ ALLOWED_HOSTS is configured
- ✅ Using HTTPS everywhere
- ✅ CORS properly configured
- ✅ No sensitive data in logs

---

## 🆘 Emergency Procedures

### Reset Everything
```bash
# Backend
rm db.sqlite3
python manage.py migrate
python manage.py createsuperuser

# Frontend
rm -rf node_modules package-lock.json
npm install
npm start
```

### Redeploy to Render
```bash
git add .
git commit -m "Fix: [description]"
git push origin main
# Render auto-deploys
```

---

**Still having issues?** 

1. Share the full error message
2. Share the logs
3. Share what you were trying to do
4. Describe what happened and what you expected

Happy troubleshooting! 🔧

---

**Last Updated**: March 22, 2024
**Status**: Keep this page handy!
