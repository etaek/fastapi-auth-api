# FastAPI Authentication Server

A simple FastAPI-based authentication server that provides user registration and login functionality using email/password authentication with JWT tokens.

## Features

- **User Registration**: Register new users with email and password
- **User Login**: Authenticate users and receive JWT tokens
- **Protected Endpoints**: Access user information with valid JWT tokens
- **Password Security**: Bcrypt hashing for secure password storage
- **JWT Authentication**: Token-based authentication system
- **Data Persistence**: User data stored in JSON file for development

## API Endpoints

### Public Endpoints

- `GET /` - API information and available endpoints
- `POST /register` - Register a new user
- `POST /login` - Authenticate user and get JWT token
- `GET /health` - Health check endpoint

### Protected Endpoints

- `GET /me` - Get current user information (requires JWT token)

## Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Run the Server**
   ```bash
   uvicorn main:app --reload
   ```

3. **Access API Documentation**
   - Interactive docs: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## Usage Examples

### Register a New User
```bash
curl -X POST "http://localhost:8000/register" \
     -H "Content-Type: application/json" \
     -d '{"email": "user@example.com", "password": "securepassword"}'
```

### Login
```bash
curl -X POST "http://localhost:8000/login" \
     -H "Content-Type: application/json" \
     -d '{"email": "user@example.com", "password": "securepassword"}'
```

### Access Protected Endpoint
```bash
curl -X GET "http://localhost:8000/me" \
     -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

## Project Structure

```
fastapi-auth-server/
├── main.py              # Main FastAPI application
├── requirements.txt     # Python dependencies
├── README.md           # Project documentation
├── CLAUDE.md           # Development guidelines
├── users.json          # User data storage (created automatically)
├── src/                # Source code directory
└── tests/              # Test files directory
```

## Security Features

- **Password Hashing**: Uses bcrypt with salt for secure password storage
- **JWT Tokens**: Secure token-based authentication
- **Email Validation**: Validates email format using Pydantic
- **Duplicate Prevention**: Prevents duplicate email registration
- **Token Expiration**: JWT tokens expire after 30 minutes

## Development

This project is designed for development and learning purposes. For production use, consider:

- Using a proper database (PostgreSQL, MySQL, etc.)
- Implementing proper environment variable management
- Adding rate limiting and security headers
- Using HTTPS in production
- Implementing proper logging and monitoring

## Dependencies

- **FastAPI**: Modern web framework for building APIs
- **Uvicorn**: ASGI server for running FastAPI applications
- **bcrypt**: Password hashing library
- **PyJWT**: JWT token handling
- **python-multipart**: Form data handling support

## License

This project is for educational purposes and is provided as-is.
