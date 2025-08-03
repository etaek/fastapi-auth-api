# FastAPI Authentication Server - Development Guidelines

## Project Overview
This is a FastAPI-based authentication server that provides simple user registration and login functionality using email/password authentication with JWT tokens.

## Development Rules and Standards

### Code Structure
- Keep the main API implementation in `main.py` for simplicity
- Use Pydantic models for request/response validation
- Store user data in memory or JSON file (no database for development)
- Follow FastAPI best practices for endpoint definitions

### Authentication Standards
- Use bcrypt for password hashing with proper salt rounds
- Implement JWT tokens for session management
- Include proper token validation middleware
- Return appropriate HTTP status codes (200, 201, 400, 401, 409)

### API Endpoints
- `POST /register` - User registration with email/password
- `POST /login` - User authentication returning JWT token
- `GET /me` - Protected endpoint requiring valid JWT token

### Security Requirements
- Hash passwords using bcrypt before storage
- Validate email format and password strength
- Check for duplicate email addresses during registration
- Implement proper JWT token validation
- Use Authorization Bearer token format

### Error Handling
- Return meaningful error messages
- Use appropriate HTTP status codes
- Handle duplicate email registration attempts
- Validate input data format

### Dependencies
- fastapi - Web framework
- uvicorn - ASGI server
- bcrypt - Password hashing
- pyjwt - JWT token handling
- python-multipart - Form data handling

### Development Workflow
1. Install dependencies: `pip install -r requirements.txt`
2. Run server: `uvicorn main:app --reload`
3. Access API docs: `http://localhost:8000/docs`
4. Test endpoints using FastAPI interactive documentation

### Code Quality
- Use type hints for all function parameters and returns
- Follow PEP 8 style guidelines
- Include docstrings for main functions
- Keep functions focused and single-purpose
- Use meaningful variable and function names

### Testing Guidelines
- Test all endpoints with valid and invalid data
- Verify password hashing and JWT token generation
- Test authentication middleware functionality
- Validate error responses and status codes
