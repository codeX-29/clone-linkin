# LinkedIn Clone - Mini Professional Networking Platform

A full-stack web application built with React (frontend) and Django (backend) that mimics the core features of LinkedIn.

## Features

- **User Authentication**: Register/Login with email & password
- **User Profile**: Name, email, bio with edit functionality
- **Public Post Feed**: Create and display text-only posts with timestamps
- **Profile Pages**: View user profiles and their posts

## Tech Stack

- **Frontend**: React, React Router, Axios
- **Backend**: Django, Django REST Framework, JWT Authentication
- **Database**: MySQL
- **Styling**: Custom CSS

## Project Structure

```
linkedin-clone/
├── backend/
│   ├── linkedin_clone/          # Django project settings
│   ├── accounts/                # User authentication app
│   ├── posts/                   # Posts management app
│   ├── manage.py
│   └── requirements.txt
└── frontend/
    ├── public/
    ├── src/
    │   ├── components/          # React components
    │   ├── contexts/            # React contexts
    │   └── App.js
    └── package.json
```

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 14+
- MySQL Server

### Backend Setup (Django)

1. Navigate to the backend directory:
   ```bash
   cd linkedin-clone/backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv env
   
   # On Windows:
   .\env\Scripts\activate
   
   # On macOS/Linux:
   source env/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure MySQL database:
   - Create a MySQL database named `linkedin_clone_db`
   - Update `linkedin_clone/settings.py` with your MySQL credentials:
     ```python
     DATABASES = {
         'default': {
             'ENGINE': 'django.db.backends.mysql',
             'NAME': 'linkedin_clone_db',
             'USER': 'your_mysql_username',
             'PASSWORD': 'your_mysql_password',
             'HOST': 'localhost',
             'PORT': '3306',
         }
     }
     ```

5. Run migrations:
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

6. Create a superuser (optional):
   ```bash
   python manage.py createsuperuser
   ```

7. Start the Django development server:
   ```bash
   python manage.py runserver
   ```

The backend will be available at `http://localhost:8000`

### Frontend Setup (React)

1. Navigate to the frontend directory:
   ```bash
   cd linkedin-clone/frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the React development server:
   ```bash
   npm start
   ```

The frontend will be available at `http://localhost:3000`

## API Endpoints

### Authentication
- `POST /api/auth/register/` - User registration
- `POST /api/auth/login/` - User login
- `GET /api/auth/profile/` - Get current user profile
- `GET /api/auth/profile/<user_id>/` - Get specific user profile
- `PUT /api/auth/profile/update/` - Update current user profile

### Posts
- `GET /api/posts/` - Get all posts (feed)
- `POST /api/posts/` - Create a new post
- `GET /api/posts/<post_id>/` - Get specific post
- `PUT /api/posts/<post_id>/` - Update post (own posts only)
- `DELETE /api/posts/<post_id>/` - Delete post (own posts only)
- `GET /api/posts/user/<user_id>/` - Get posts by specific user

## Usage

1. **Register**: Create a new account with email, username, name, and optional bio
2. **Login**: Sign in with your email and password
3. **Create Posts**: Share updates on the home feed
4. **View Feed**: See all posts from all users with author names and timestamps
5. **Profile**: View and edit your profile, see your posts
6. **User Profiles**: Click on author names to view their profiles and posts

## Development Notes

- The frontend uses JWT tokens for authentication
- CORS is configured to allow requests from the React development server
- The backend uses Django REST Framework for API development
- Custom User model extends Django's AbstractUser
- Posts are ordered by creation date (newest first)

## Future Enhancements

- Image upload for posts and profiles
- Like/comment functionality
- User connections/networking
- Search functionality
- Real-time notifications
- Email verification
- Password reset functionality

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational purposes and is not intended for commercial use.
