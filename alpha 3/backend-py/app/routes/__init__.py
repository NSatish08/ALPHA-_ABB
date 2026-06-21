# Routes init
from flask import Blueprint

auth_bp = Blueprint('auth', __name__)
game_bp = Blueprint('game', __name__)
leaderboard_bp = Blueprint('leaderboard', __name__)
health_bp = Blueprint('health', __name__)
