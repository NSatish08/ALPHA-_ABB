from app import db
from datetime import datetime
from sqlalchemy.dialects.postgresql import JSON

class User(db.Model):
    """User model"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False, index=True)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password = db.Column(db.String(255), nullable=False)
    display_name = db.Column(db.String(120))
    profile_image_url = db.Column(db.String(255))
    
    score = db.Column(db.Integer, default=0)
    wins_against_ai = db.Column(db.Integer, default=0)
    losses_against_ai = db.Column(db.Integer, default=0)
    total_games_played = db.Column(db.Integer, default=0)
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
    is_active = db.Column(db.Boolean, default=True)
    
    # Relationships
    game_sessions = db.relationship('GameSession', backref='user', lazy=True, cascade='all, delete-orphan')
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'display_name': self.display_name,
            'profile_image_url': self.profile_image_url,
            'score': self.score,
            'wins_against_ai': self.wins_against_ai,
            'losses_against_ai': self.losses_against_ai,
            'total_games_played': self.total_games_played,
            'created_at': self.created_at.isoformat(),
            'is_active': self.is_active
        }


class GameSession(db.Model):
    """Game session model"""
    __tablename__ = 'game_sessions'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    
    game_type = db.Column(db.String(50), nullable=False)  # "ai-vs-tiger", "ai-vs-goat", "p2p"
    game_state = db.Column(JSON)  # Store board state as JSON
    status = db.Column(db.String(20), default='ongoing')  # "ongoing", "completed", "abandoned"
    winner = db.Column(db.String(20))  # "player", "ai", "draw", None
    
    player_score = db.Column(db.Integer, default=0)
    ai_score = db.Column(db.Integer, default=0)
    move_count = db.Column(db.Integer, default=0)
    
    started_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    ended_at = db.Column(db.DateTime)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    
    def to_dict(self):
        return {
            'id': self.id,
            'user_id': self.user_id,
            'game_type': self.game_type,
            'game_state': self.game_state,
            'status': self.status,
            'winner': self.winner,
            'player_score': self.player_score,
            'ai_score': self.ai_score,
            'move_count': self.move_count,
            'started_at': self.started_at.isoformat(),
            'ended_at': self.ended_at.isoformat() if self.ended_at else None,
            'created_at': self.created_at.isoformat()
        }
