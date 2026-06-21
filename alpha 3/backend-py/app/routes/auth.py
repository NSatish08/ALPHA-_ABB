from flask import request, jsonify
from flask import Blueprint
from app.services.user_service import UserService

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register new user"""
    try:
        data = request.get_json()
        
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        display_name = data.get('displayName')
        
        if not all([username, email, password]):
            return jsonify({'success': False, 'message': 'Missing required fields'}), 400
        
        user = UserService.register_user(username, email, password, display_name)
        
        return jsonify({
            'success': True,
            'message': 'User registered successfully',
            'userId': user.id,
            'username': user.username
        }), 201
    
    except ValueError as e:
        return jsonify({'success': False, 'message': str(e)}), 400
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.get_json()
        
        username = data.get('username')
        password = data.get('password')
        
        if not all([username, password]):
            return jsonify({'success': False, 'message': 'Missing credentials'}), 400
        
        user = UserService.get_user_by_username(username)
        if not user:
            return jsonify({'success': False, 'message': 'User not found'}), 401
        
        if not UserService.validate_password(user, password):
            return jsonify({'success': False, 'message': 'Invalid password'}), 401
        
        return jsonify({
            'success': True,
            'message': 'Login successful',
            'userId': user.id,
            'username': user.username,
            'displayName': user.display_name,
            'score': user.score
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500


@auth_bp.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get user profile"""
    try:
        user = UserService.get_user_by_id(user_id)
        if not user:
            return jsonify({'success': False, 'message': 'User not found'}), 404
        
        return jsonify({
            'success': True,
            'user': user.to_dict()
        }), 200
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
