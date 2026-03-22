# 📖 API Documentation

## Base URL
- **Local**: `http://localhost:8000/api`
- **Production**: `https://alumni-platform-backend.onrender.com/api`

---

## Authentication

### OTP-Based Authentication Flow

#### 1. Send OTP
```http
POST /users/send_otp/
Content-Type: application/json

{
  "email": "user@example.com"
}
```

**Response (200)**:
```json
{
  "message": "OTP sent to your email",
  "expires_in": 600,
  "otp": "123456"
}
```

---

#### 2. Verify OTP & Login
```http
POST /users/verify_otp/
Content-Type: application/json

{
  "email": "user@example.com",
  "otp": "123456"
}
```

**Response (200)**:
```json
{
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "user_id": 1,
  "email": "user@example.com"
}
```

---

#### 3. Use Access Token
```http
GET /users/me/
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
```

---

#### 4. Refresh Token
```http
POST /token/refresh/
Content-Type: application/json

{
  "refresh": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Response (200)**:
```json
{
  "access": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

---

## Users API

### Get Current User Profile
```http
GET /users/me/
Authorization: Bearer {token}
```

**Response (200)**:
```json
{
  "id": 1,
  "user": {
    "id": 1,
    "username": "user@example.com",
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "date_joined": "2024-03-22T10:00:00Z"
  },
  "user_type": "mentor",
  "bio": "Passionate about helping others",
  "headline": "Senior Software Engineer",
  "company": "Google",
  "position": "Technical Lead",
  "years_experience": 8,
  "batch_year": 2016,
  "department": "CSE",
  "expertise": ["Python", "Django", "React"],
  "location": "Bangalore, India",
  "timezone": "IST",
  "phone": "+91-9876543210",
  "verified": true,
  "avatar_url": "https://...",
  "linkedin_url": "https://linkedin.com/in/johndoe",
  "created_at": "2024-03-22T10:00:00Z",
  "updated_at": "2024-03-22T10:00:00Z"
}
```

---

### Update Current User Profile
```http
PUT /users/me/profile/
Authorization: Bearer {token}
Content-Type: application/json

{
  "bio": "Updated bio",
  "headline": "New headline",
  "company": "Facebook",
  "position": "Engineering Manager",
  "years_experience": 9,
  "expertise": ["Python", "Django", "React", "DevOps"],
  "location": "San Francisco, USA",
  "timezone": "PST"
}
```

**Response (200)**: Updated profile object

---

### List All User Profiles
```http
GET /users/profiles/
```

**Query Parameters**:
- `page`: Page number (default: 1)
- `search`: Search by name or email
- `user_type`: Filter by 'mentor' or 'mentee'

**Response (200)**:
```json
{
  "count": 150,
  "next": "http://api.example.com/users/profiles/?page=2",
  "previous": null,
  "results": [
    {
      "id": 1,
      "user": {...},
      "user_type": "mentor",
      ...
    }
  ]
}
```

---

### Register New User
```http
POST /users/register/
Content-Type: application/json

{
  "email": "newuser@example.com",
  "password": "SecurePassword123!",
  "first_name": "Jane",
  "last_name": "Smith",
  "user_type": "mentee"
}
```

**Response (201)**:
```json
{
  "id": 5,
  "email": "newuser@example.com",
  "message": "User registered successfully"
}
```

---

## Mentorship API

### List All Mentorship Programs
```http
GET /mentorship/programs/
Authorization: Bearer {token}
```

**Query Parameters**:
- `page`: Page number
- `status`: Filter by 'pending', 'active', 'completed', 'cancelled'
- `program_type`: Filter by program type
- `search`: Search by title

**Response (200)**:
```json
{
  "count": 45,
  "results": [
    {
      "id": 1,
      "mentor": 1,
      "mentee": 5,
      "mentor_name": "John Doe",
      "mentee_name": "Jane Smith",
      "program_type": "student_excellence",
      "status": "active",
      "title": "Career guidance for recent graduate",
      "description": "Helping Jane with career planning...",
      "goals": ["Secure internship", "Build projects"],
      "start_date": "2024-03-15T00:00:00Z",
      "end_date": null,
      "expected_duration_months": 3,
      "total_sessions_planned": 12,
      "total_sessions_completed": 3,
      "total_hours": 6,
      "created_at": "2024-03-15T10:00:00Z",
      "updated_at": "2024-03-22T10:00:00Z",
      "sessions": [...]
    }
  ]
}
```

---

### Create Mentorship Program
```http
POST /mentorship/programs/
Authorization: Bearer {token}
Content-Type: application/json

{
  "mentee": 5,
  "program_type": "student_excellence",
  "title": "Career guidance for recent graduate",
  "description": "Helping Jane with career planning",
  "goals": ["Secure internship", "Build portfolio"],
  "expected_duration_months": 3,
  "total_sessions_planned": 12
}
```

**Response (201)**: Created program object

---

### Get Program Details
```http
GET /mentorship/programs/{id}/
Authorization: Bearer {token}
```

**Response (200)**: Program object with all sessions and reviews

---

### Update Program
```http
PUT /mentorship/programs/{id}/
Authorization: Bearer {token}
Content-Type: application/json

{
  "status": "active",
  "title": "Updated title",
  "description": "Updated description"
}
```

---

### Get My Mentees
```http
GET /mentorship/programs/my_mentees/
Authorization: Bearer {token}
```

Returns all active programs where user is mentor.

---

### Get My Mentors
```http
GET /mentorship/programs/my_mentors/
Authorization: Bearer {token}
```

Returns all active programs where user is mentee.

---

## Sessions API

### List All Sessions
```http
GET /mentorship/sessions/
Authorization: Bearer {token}
```

**Query Parameters**:
- `status`: Filter by 'scheduled', 'completed', 'cancelled', 'no_show'
- `meeting_type`: Filter by 'video', 'phone', 'in_person', 'async'

**Response (200)**:
```json
{
  "count": 30,
  "results": [
    {
      "id": 1,
      "program": 1,
      "scheduled_date": "2024-03-25T14:00:00Z",
      "duration_minutes": 60,
      "meeting_type": "video",
      "meeting_link": "https://zoom.us/meeting/...",
      "notes": "Discuss career goals",
      "mentor_notes": "Jane is progressing well",
      "mentee_notes": "Great insights from John",
      "status": "completed",
      "mentor_confirmed": true,
      "mentee_confirmed": true,
      "created_at": "2024-03-22T10:00:00Z",
      "updated_at": "2024-03-25T15:00:00Z"
    }
  ]
}
```

---

### Create Session
```http
POST /mentorship/sessions/
Authorization: Bearer {token}
Content-Type: application/json

{
  "program": 1,
  "scheduled_date": "2024-03-25T14:00:00Z",
  "duration_minutes": 60,
  "meeting_type": "video",
  "meeting_link": "https://zoom.us/meeting/...",
  "notes": "Discuss career goals"
}
```

**Response (201)**: Created session object

---

### Confirm Session
```http
POST /mentorship/sessions/{id}/confirm/
Authorization: Bearer {token}
```

Mentor or mentee confirms they will attend the session.

**Response (200)**: Updated session object

---

### Complete Session
```http
POST /mentorship/sessions/{id}/complete/
Authorization: Bearer {token}
Content-Type: application/json

{
  "notes": "Session notes here"
}
```

Only mentor can complete session.

**Response (200)**: Updated session with status='completed'

---

## Reviews API

### Create Review
```http
POST /mentorship/reviews/
Authorization: Bearer {token}
Content-Type: application/json

{
  "program": 1,
  "rating": 4.5,
  "comment": "John provided excellent guidance throughout the program"
}
```

**Response (201)**:
```json
{
  "id": 5,
  "program": 1,
  "reviewer": 5,
  "reviewer_name": "Jane Smith",
  "rating": 4.5,
  "comment": "John provided excellent guidance...",
  "created_at": "2024-03-22T10:00:00Z"
}
```

---

### List Reviews for User
```http
GET /mentorship/reviews/?reviewer={user_id}
```

---

## Messages API

### List All Messages
```http
GET /messages/
Authorization: Bearer {token}
```

**Query Parameters**:
- `page`: Page number
- `recipient`: Filter by recipient ID
- `sender`: Filter by sender ID

**Response (200)**:
```json
{
  "count": 125,
  "results": [
    {
      "id": 1,
      "sender": 1,
      "sender_name": "John Doe",
      "recipient": 5,
      "recipient_name": "Jane Smith",
      "content": "Hi Jane! How are you doing?",
      "created_at": "2024-03-22T10:00:00Z",
      "read_at": "2024-03-22T10:30:00Z"
    }
  ]
}
```

---

### Send Message
```http
POST /messages/
Authorization: Bearer {token}
Content-Type: application/json

{
  "recipient": 5,
  "content": "Hi Jane! How are you doing?"
}
```

**Response (201)**: Created message object

---

### Get Conversations
```http
GET /messages/conversations/
Authorization: Bearer {token}
```

Returns list of unique conversations (sender-recipient pairs).

---

## Error Responses

### 400 Bad Request
```json
{
  "field_name": [
    "Error message describing what's wrong"
  ]
}
```

### 401 Unauthorized
```json
{
  "detail": "Authentication credentials were not provided."
}
```

### 403 Forbidden
```json
{
  "detail": "You do not have permission to perform this action."
}
```

### 404 Not Found
```json
{
  "detail": "Not found."
}
```

### 500 Server Error
```json
{
  "detail": "Internal server error. Please try again later."
}
```

---

## Status Codes

| Code | Meaning |
|------|---------|
| 200 | OK - Request successful |
| 201 | Created - Resource created |
| 204 | No Content - Successful deletion |
| 400 | Bad Request - Invalid input |
| 401 | Unauthorized - Missing/invalid token |
| 403 | Forbidden - No permission |
| 404 | Not Found - Resource doesn't exist |
| 500 | Server Error - Internal error |

---

## Rate Limiting

- **Free tier**: 100 requests/minute per IP
- **Authenticated**: 1000 requests/hour per user
- **Headers**: Include `X-RateLimit-Remaining` and `X-RateLimit-Reset`

---

## Pagination

All list endpoints support pagination:

```http
GET /users/profiles/?page=2&page_size=20
```

Response includes:
- `count`: Total number of items
- `next`: URL for next page
- `previous`: URL for previous page
- `results`: Items for current page

---

## Filtering & Search

### Search
```http
GET /users/profiles/?search=john
```

### Filter
```http
GET /mentorship/programs/?status=active&program_type=student_excellence
```

### Ordering
```http
GET /mentorship/programs/?ordering=-created_at
```

---

## Testing Endpoints

### Health Check
```bash
curl https://alumni-platform-backend.onrender.com/api/health/
```

### Send OTP
```bash
curl -X POST https://alumni-platform-backend.onrender.com/api/users/send_otp/ \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com"}'
```

### With Authentication
```bash
curl -X GET https://alumni-platform-backend.onrender.com/api/users/me/ \
  -H "Authorization: Bearer YOUR_TOKEN"
```

---

## Best Practices

1. **Always use HTTPS** in production
2. **Include proper headers** (Content-Type, Authorization)
3. **Handle errors gracefully** - check status codes
4. **Use pagination** for large datasets
5. **Cache responses** where appropriate
6. **Rate limit your requests** - don't spam the API
7. **Validate input** before sending
8. **Use meaningful error messages** in responses

---

**Last Updated**: March 22, 2024  
**Status**: Production Ready ✅

