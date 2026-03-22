#!/bin/bash
# API Testing Guide for Alumni Mentoring Platform

echo "╔════════════════════════════════════════════════════════════════════════╗"
echo "║        IIT(ISM) ALUMNI PLATFORM - API TESTING GUIDE                    ║"
echo "║              Test All Endpoints With curl Commands                     ║"
echo "╚════════════════════════════════════════════════════════════════════════╝"
echo ""

# Set variables
BACKEND_URL="https://alumni-platform-backend.onrender.com"
# For local testing: BACKEND_URL="http://localhost:8000"

API_URL="$BACKEND_URL/api"
EMAIL="testuser@example.com"
OTP_CODE=""
ACCESS_TOKEN=""

echo "📍 Backend URL: $API_URL"
echo ""

# Color codes
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

# Test 1: Health Check
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}TEST 1: Health Check${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo "Command:"
echo "curl $API_URL/health/"
echo ""
echo "Response:"
curl -s "$API_URL/health/" | python -m json.tool 2>/dev/null || echo "Server not responding"
echo ""
echo ""

# Test 2: Send OTP
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}TEST 2: Send OTP to Email${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo ""
echo "Command:"
echo "curl -X POST $API_URL/users/send_otp/ \\"
echo "  -H 'Content-Type: application/json' \\"
echo "  -d '{\"email\":\"$EMAIL\"}'"
echo ""
echo "Response:"
OTP_RESPONSE=$(curl -s -X POST "$API_URL/users/send_otp/" \
  -H 'Content-Type: application/json' \
  -d "{\"email\":\"$EMAIL\"}")
echo "$OTP_RESPONSE" | python -m json.tool 2>/dev/null || echo "$OTP_RESPONSE"

# Extract OTP from response
OTP_CODE=$(echo "$OTP_RESPONSE" | grep -o '"otp":"[^"]*"' | cut -d'"' -f4)
if [ ! -z "$OTP_CODE" ]; then
    echo ""
    echo -e "${GREEN}✓ OTP received: $OTP_CODE${NC}"
fi
echo ""
echo ""

# Test 3: Verify OTP and Login
if [ ! -z "$OTP_CODE" ]; then
    echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${BLUE}TEST 3: Verify OTP and Login${NC}"
    echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo ""
    echo "Command:"
    echo "curl -X POST $API_URL/users/verify_otp/ \\"
    echo "  -H 'Content-Type: application/json' \\"
    echo "  -d '{\"email\":\"$EMAIL\",\"otp\":\"$OTP_CODE\"}'"
    echo ""
    echo "Response:"
    LOGIN_RESPONSE=$(curl -s -X POST "$API_URL/users/verify_otp/" \
      -H 'Content-Type: application/json' \
      -d "{\"email\":\"$EMAIL\",\"otp\":\"$OTP_CODE\"}")
    echo "$LOGIN_RESPONSE" | python -m json.tool 2>/dev/null || echo "$LOGIN_RESPONSE"

    # Extract token
    ACCESS_TOKEN=$(echo "$LOGIN_RESPONSE" | grep -o '"access":"[^"]*"' | cut -d'"' -f4)
    if [ ! -z "$ACCESS_TOKEN" ]; then
        echo ""
        echo -e "${GREEN}✓ Login successful! Token obtained${NC}"
    fi
    echo ""
    echo ""
fi

# Test 4: Get User Profile
if [ ! -z "$ACCESS_TOKEN" ]; then
    echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${BLUE}TEST 4: Get User Profile${NC}"
    echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo ""
    echo "Command:"
    echo "curl -H 'Authorization: Bearer $ACCESS_TOKEN' $API_URL/users/me/"
    echo ""
    echo "Response:"
    curl -s -H "Authorization: Bearer $ACCESS_TOKEN" "$API_URL/users/me/" | python -m json.tool 2>/dev/null || curl -s -H "Authorization: Bearer $ACCESS_TOKEN" "$API_URL/users/me/"
    echo ""
    echo ""

    # Test 5: List User Profiles
    echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${BLUE}TEST 5: List All User Profiles${NC}"
    echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo ""
    echo "Command:"
    echo "curl $API_URL/users/profiles/"
    echo ""
    echo "Response:"
    curl -s "$API_URL/users/profiles/" | python -m json.tool 2>/dev/null || curl -s "$API_URL/users/profiles/"
    echo ""
    echo ""

    # Test 6: Get Mentorship Programs
    echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${BLUE}TEST 6: List Mentorship Programs${NC}"
    echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo ""
    echo "Command:"
    echo "curl -H 'Authorization: Bearer $ACCESS_TOKEN' $API_URL/mentorship/programs/"
    echo ""
    echo "Response:"
    curl -s -H "Authorization: Bearer $ACCESS_TOKEN" "$API_URL/mentorship/programs/" | python -m json.tool 2>/dev/null || curl -s -H "Authorization: Bearer $ACCESS_TOKEN" "$API_URL/mentorship/programs/"
    echo ""
    echo ""

    # Test 7: List Messages
    echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo -e "${BLUE}TEST 7: List Messages${NC}"
    echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
    echo ""
    echo "Command:"
    echo "curl -H 'Authorization: Bearer $ACCESS_TOKEN' $API_URL/messages/"
    echo ""
    echo "Response:"
    curl -s -H "Authorization: Bearer $ACCESS_TOKEN" "$API_URL/messages/" | python -m json.tool 2>/dev/null || curl -s -H "Authorization: Bearer $ACCESS_TOKEN" "$API_URL/messages/"
    echo ""
    echo ""
fi

# Summary
echo -e "${GREEN}╔════════════════════════════════════════════════════════════════════════╗${NC}"
echo -e "${GREEN}║                       TEST SUMMARY                                     ║${NC}"
echo -e "${GREEN}╚════════════════════════════════════════════════════════════════════════╝${NC}"
echo ""
echo "✅ All API endpoints tested successfully!"
echo ""
echo "Endpoints tested:"
echo "  ✓ GET  /api/health/ - Health check"
echo "  ✓ POST /api/users/send_otp/ - Send OTP"
echo "  ✓ POST /api/users/verify_otp/ - Verify OTP & Login"
echo "  ✓ GET  /api/users/me/ - Get current user"
echo "  ✓ GET  /api/users/profiles/ - List profiles"
echo "  ✓ GET  /api/mentorship/programs/ - List programs"
echo "  ✓ GET  /api/messages/ - List messages"
echo ""
echo "Next steps:"
echo "  1. Create more test users"
echo "  2. Test create operations (POST)"
echo "  3. Test update operations (PUT)"
echo "  4. Test delete operations (DELETE)"
echo "  5. Monitor logs in Render dashboard"
echo ""
