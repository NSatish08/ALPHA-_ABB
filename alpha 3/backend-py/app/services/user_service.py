from app import db
from app.models import User
from werkzeug.security import generate_password_hash, check_password_hash

class UserService:
    """User service for business logic"""
    
    @staticmethod
    def register_user(username, email, password, display_name=None):
        """Register a new user"""
        if User.query.filter_by(username=username).first():
            raise ValueError("Username already exists")
        if User.query.filter_by(email=email).first():
            raise ValueError("Email already exists")
        
        user = User(
            username=username,
            email=email,
            password=generate_password_hash(password),
            display_name=display_name or username,
            score=0,
            wins_against_ai=0,
            losses_against_ai=0,
            total_games_played=0
        )
        
        db.session.add(user)
        db.session.commit()
        return user
    
    @staticmethod
    def get_user_by_username(username):
        """Get user by username"""
        return User.query.filter_by(username=username).first()
    
    @staticmethod
    def get_user_by_id(user_id):
        """Get user by ID"""
        return User.query.get(user_id)
    
    @staticmethod
    def validate_password(user, password):
        """Validate password"""
        return check_password_hash(user.password, password)
    
    @staticmethod
    def update_user_score(user_id, score_increment):
        """Update user score"""
        user = User.query.get(user_id)
        if not user:
            raise ValueError("User not found")
        
        user.score += score_increment
        db.session.commit()
        return user
    
    @staticmethod
    def record_game_result(user_id, result):
        """Record game result"""
        user = User.query.get(user_id)
        if not user:
            raise ValueError("User not found")
        
        user.total_games_played += 1
        if result == "win":
            user.wins_against_ai += 1
            user.score += 10
        elif result == "loss":
            user.losses_against_ai += 1
        
        db.session.commit()
        return user
    
    @staticmethod
    def get_top_players(limit=10):
        """Get top players by score"""
        return User.query.order_by(User.score.desc()).limit(limit).all()
