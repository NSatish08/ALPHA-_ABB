from flask import request, jsonify
from flask import Blueprint
from app.services.game_service import GameSessionService
from app.services.user_service import UserService
from app.services.ai_engine import AIGameEngine

game_bp = Blueprint('game', __name__)
ai_engine = AIGameEngine()

@game_bp.route('/start', methods=['POST'])
def start_game():
    """Start new game"""
    try:
        data = request.get_json()
        
        user_id = data.get('userId')
        game_type = data.get('gameType')
        
        if not all([user_id, game_type]):
            return jsonify({'success': False, 'message': 'Missing required fields'}), 400
        
        session = GameSessionService.create_game_session(user_id, game_type)
        
        return jsonify({
            'success': True,
            'sessionId': session.id,
            'gameType': session.game_type,
            'status': session.status
        }), 201
    
    except ValueError as e:
        return jsonify({'success': False, 'message': str(e)}), 400
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@game_bp.route('/move', methods=['POST'])
def make_move():
    """Make game move"""
    try:
        data = request.get_json()
        
        session_id = data.get('sessionId')
        move = data.get('move')
        game_state = data.get('gameState')
        player_score = data.get('playerScore', 0)
        ai_score = data.get('aiScore', 0)
        move_count = data.get('moveCount', 0)
        
        if not all([session_id, move]):
            return jsonify({'success': False, 'message': 'Missing required fields'}), 400
        
        session = GameSessionService.update_game_state(
            session_id, game_state, player_score, ai_score, move_count
        )
        
        return jsonify({
            'success': True,
            'sessionId': session.id,
            'move': move,
            'gameState': session.game_state
        }), 200
    
    except ValueError as e:
        return jsonify({'success': False, 'message': str(e)}), 400
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@game_bp.route('/end', methods=['POST'])
def end_game():
    """End game session"""
    try:
        data = request.get_json()
        
        session_id = data.get('sessionId')
        winner = data.get('winner')
        player_score = data.get('playerScore', 0)
        ai_score = data.get('aiScore', 0)
        
        if not all([session_id, winner]):
            return jsonify({'success': False, 'message': 'Missing required fields'}), 400
        
        session = GameSessionService.complete_game_session(session_id, winner, player_score, ai_score)
        user = session.user
        
        # Update user stats
        if winner == 'player':
            UserService.record_game_result(user.id, 'win')
        else:
            UserService.record_game_result(user.id, 'loss')
        
        return jsonify({
            'success': True,
            'sessionId': session.id,
            'winner': session.winner,
            'finalScore': f"Player: {player_score}, AI: {ai_score}"
        }), 200
    
    except ValueError as e:
        return jsonify({'success': False, 'message': str(e)}), 400
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@game_bp.route('/history/<int:user_id>', methods=['GET'])
def get_game_history(user_id):
    """Get user game history"""
    try:
        sessions = GameSessionService.get_user_game_history(user_id)
        
        return jsonify({
            'success': True,
            'totalGames': len(sessions),
            'sessions': [s.to_dict() for s in sessions]
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@game_bp.route('/session/<int:session_id>', methods=['GET'])
def get_game_session(session_id):
    """Get game session"""
    try:
        session = GameSessionService.get_game_session(session_id)
        if not session:
            return jsonify({'success': False, 'message': 'Game session not found'}), 404
        
        return jsonify({
            'success': True,
            'session': session.to_dict()
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@game_bp.route('/stats/<int:user_id>', methods=['GET'])
def get_game_stats(user_id):
    """Get user game statistics"""
    try:
        stats = GameSessionService.get_user_stats(user_id)
        
        return jsonify({
            'success': True,
            'stats': stats
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
