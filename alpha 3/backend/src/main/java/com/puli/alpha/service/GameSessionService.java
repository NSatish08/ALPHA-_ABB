package com.puli.alpha.service;

import com.puli.alpha.model.GameSession;
import com.puli.alpha.model.User;
import com.puli.alpha.repository.GameSessionRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.LocalDateTime;
import java.util.List;
import java.util.Optional;

@Service
@RequiredArgsConstructor
@Transactional
public class GameSessionService {

    private final GameSessionRepository gameSessionRepository;

    public GameSession createGameSession(User user, String gameType) {
        GameSession session = GameSession.builder()
                .user(user)
                .gameType(gameType)
                .status("ongoing")
                .playerScore(0)
                .aiScore(0)
                .moveCount(0)
                .startedAt(LocalDateTime.now())
                .build();
        return gameSessionRepository.save(session);
    }

    public GameSession updateGameState(Long sessionId, String gameState, int playerScore, int aiScore, int moveCount) {
        GameSession session = gameSessionRepository.findById(sessionId)
                .orElseThrow(() -> new RuntimeException("Game session not found"));
        session.setGameState(gameState);
        session.setPlayerScore(playerScore);
        session.setAiScore(aiScore);
        session.setMoveCount(moveCount);
        return gameSessionRepository.save(session);
    }

    public GameSession completeGameSession(Long sessionId, String winner, int finalPlayerScore, int finalAiScore) {
        GameSession session = gameSessionRepository.findById(sessionId)
                .orElseThrow(() -> new RuntimeException("Game session not found"));
        session.setStatus("completed");
        session.setWinner(winner);
        session.setPlayerScore(finalPlayerScore);
        session.setAiScore(finalAiScore);
        session.setEndedAt(LocalDateTime.now());
        return gameSessionRepository.save(session);
    }

    public List<GameSession> getUserGameHistory(Long userId) {
        return gameSessionRepository.findByUserId(userId);
    }

    public List<GameSession> getUserOngoingGames(Long userId) {
        return gameSessionRepository.findByUserIdAndStatus(userId, "ongoing");
    }

    public GameSession getGameSession(Long sessionId) {
        return gameSessionRepository.findById(sessionId)
                .orElseThrow(() -> new RuntimeException("Game session not found"));
    }

    public long getUserWinCount(Long userId) {
        return gameSessionRepository.countWinsByUserId(userId);
    }

    public long getUserLossCount(Long userId) {
        return gameSessionRepository.countLossesByUserId(userId);
    }

    public long getUserTotalGames(Long userId) {
        return gameSessionRepository.countCompletedGamesByUserId(userId);
    }
}
