from flask import jsonify
from flask import Blueprint

health_bp = Blueprint('health', __name__)

@health_bp.route('', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'UP',
        'application': 'Alpha Strategy Portal',
        'version': '1.0.0'
    }), 200
