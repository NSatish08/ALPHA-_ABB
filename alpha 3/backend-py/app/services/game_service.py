from app import db
from app.models import GameSession, User
from datetime import datetime
import json

class GameSessionService:
    """Game session service"""
    
    @staticmethod
    def create_game_session(user_id, game_type):
        """Create new game session"""
        user = User.query.get(user_id)
        if not user:
            raise ValueError("User not found")
        
        session = GameSession(
            user_id=user_id,
            game_type=game_type,
            status='ongoing',
            player_score=0,
            ai_score=0,
            move_count=0
        )
        
        db.session.add(session)
        db.session.commit()
        return session
    
    @staticmethod
    def update_game_state(session_id, game_state, player_score, ai_score, move_count):
        """Update game state"""
        session = GameSession.query.get(session_id)
        if not session:
            raise ValueError("Game session not found")
        
        session.game_state = game_state if isinstance(game_state, dict) else json.loads(game_state)
        session.player_score = player_score
        session.ai_score = ai_score
        session.move_count = move_count
        
        db.session.commit()
        return session
    
    @staticmethod
    def complete_game_session(session_id, winner, player_score, ai_score):
        """Complete game session"""
        session = GameSession.query.get(session_id)
        if not session:
            raise ValueError("Game session not found")
        
        session.status = 'completed'
        session.winner = winner
        session.player_score = player_score
        session.ai_score = ai_score
        session.ended_at = datetime.utcnow()
        
        db.session.commit()
        return session
    
    @staticmethod
    def get_user_game_history(user_id, limit=50):
        """Get user game history"""
        return GameSession.query.filter_by(user_id=user_id).order_by(
            GameSession.created_at.desc()
        ).limit(limit).all()
    
    @staticmethod
    def get_user_ongoing_games(user_id):
        """Get user ongoing games"""
        return GameSession.query.filter_by(user_id=user_id, status='ongoing').all()
    
    @staticmethod
    def get_game_session(session_id):
        """Get game session"""
        return GameSession.query.get(session_id)
    
    @staticmethod
    def get_user_stats(user_id):
        """Get user game statistics"""
        sessions = GameSession.query.filter_by(user_id=user_id, status='completed').all()
        wins = sum(1 for s in sessions if s.winner == 'player')
        losses = sum(1 for s in sessions if s.winner == 'ai')
        draws = sum(1 for s in sessions if s.winner == 'draw')
        
        return {
            'total_games': len(sessions),
            'wins': wins,
            'losses': losses,
            'draws': draws,
            'win_rate': wins / len(sessions) if sessions else 0
        }
