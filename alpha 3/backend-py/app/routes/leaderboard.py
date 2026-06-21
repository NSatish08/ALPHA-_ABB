from flask import jsonify
from flask import Blueprint
from app.services.user_service import UserService

leaderboard_bp = Blueprint('leaderboard', __name__)

@leaderboard_bp.route('/top/<int:limit>', methods=['GET'])
def get_top_players(limit=10):
    """Get top players by score"""
    try:
        if limit > 100:
            limit = 100
        
        players = UserService.get_top_players(limit)
        
        return jsonify({
            'success': True,
            'players': [p.to_dict() for p in players]
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
