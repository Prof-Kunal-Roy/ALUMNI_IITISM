#!/bin/bash

# Color codes
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

echo -e "${BLUE}"
echo "╔════════════════════════════════════════════════════════════════════════╗"
echo "║  IIT(ISM) ALUMNI PLATFORM - LOCAL DEVELOPMENT SETUP                    ║"
echo "║  This script will set up your development environment                  ║"
echo "╚════════════════════════════════════════════════════════════════════════╝"
echo -e "${NC}"
echo ""

# Check if Python is installed
echo -e "${YELLOW}Checking prerequisites...${NC}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python 3 is not installed${NC}"
    echo "Please install Python 3.9 or higher from https://python.org"
    exit 1
fi

echo -e "${GREEN}✓ Python 3 installed${NC}"

if ! command -v pip &> /dev/null; then
    echo -e "${RED}❌ pip is not installed${NC}"
    exit 1
fi

echo -e "${GREEN}✓ pip installed${NC}"
echo ""

# Create virtual environment
echo -e "${YELLOW}Creating virtual environment...${NC}"
python3 -m venv venv

if [ $? -ne 0 ]; then
    echo -e "${RED}❌ Failed to create virtual environment${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Virtual environment created${NC}"
echo ""

# Activate virtual environment
echo -e "${YELLOW}Activating virtual environment...${NC}"
source venv/bin/activate || . venv/Scripts/activate

echo -e "${GREEN}✓ Virtual environment activated${NC}"
echo ""

# Upgrade pip
echo -e "${YELLOW}Upgrading pip...${NC}"
pip install --upgrade pip setuptools wheel

echo -e "${GREEN}✓ pip upgraded${NC}"
echo ""

# Install requirements
echo -e "${YELLOW}Installing Python dependencies...${NC}"
pip install -r requirements.txt

if [ $? -ne 0 ]; then
    echo -e "${RED}❌ Failed to install dependencies${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Dependencies installed${NC}"
echo ""

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo -e "${YELLOW}Creating .env file...${NC}"
    cp .env.example .env
    echo -e "${GREEN}✓ .env file created${NC}"
    echo "⚠️  Please edit .env file with your settings"
else
    echo -e "${GREEN}✓ .env file already exists${NC}"
fi
echo ""

# Run migrations
echo -e "${YELLOW}Running database migrations...${NC}"
python manage.py migrate

if [ $? -ne 0 ]; then
    echo -e "${RED}❌ Migration failed${NC}"
    exit 1
fi

echo -e "${GREEN}✓ Migrations completed${NC}"
echo ""

# Create superuser (optional)
echo -e "${YELLOW}Do you want to create a superuser (admin) account? (y/n)${NC}"
read -r create_superuser

if [ "$create_superuser" = "y" ] || [ "$create_superuser" = "Y" ]; then
    python manage.py createsuperuser
fi
echo ""

# Collect static files
echo -e "${YELLOW}Collecting static files...${NC}"
python manage.py collectstatic --noinput

echo -e "${GREEN}✓ Static files collected${NC}"
echo ""

# Setup frontend
echo -e "${YELLOW}Setting up frontend...${NC}"
if command -v node &> /dev/null; then
    cd frontend
    npm install
    cd ..
    echo -e "${GREEN}✓ Frontend dependencies installed${NC}"
else
    echo -e "${YELLOW}⚠️  Node.js not found. Skipping frontend setup.${NC}"
    echo "Install Node.js from https://nodejs.org if you want to run frontend locally"
fi
echo ""

# Display summary
echo -e "${GREEN}"
echo "╔════════════════════════════════════════════════════════════════════════╗"
echo "║                  ✅ SETUP COMPLETE!                                    ║"
echo "╚════════════════════════════════════════════════════════════════════════╝"
echo -e "${NC}"
echo ""
echo -e "${BLUE}Next steps:${NC}"
echo ""
echo "1. Start backend server:"
echo -e "   ${YELLOW}python manage.py runserver${NC}"
echo ""
echo "2. In another terminal, start frontend:"
echo -e "   ${YELLOW}cd frontend && npm start${NC}"
echo ""
echo "3. Open in browser:"
echo -e "   Frontend: ${YELLOW}http://localhost:3000${NC}"
echo -e "   Backend:  ${YELLOW}http://localhost:8000${NC}"
echo -e "   Admin:    ${YELLOW}http://localhost:8000/admin${NC}"
echo ""
echo "4. Stop servers with Ctrl+C"
echo ""
echo -e "${GREEN}Happy coding! 🚀${NC}"
echo ""
