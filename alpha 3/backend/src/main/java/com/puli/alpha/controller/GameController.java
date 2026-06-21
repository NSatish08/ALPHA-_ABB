package com.puli.alpha.controller;

import com.puli.alpha.model.GameSession;
import com.puli.alpha.model.User;
import com.puli.alpha.service.GameSessionService;
import com.puli.alpha.service.UserService;
import lombok.RequiredArgsConstructor;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.HashMap;
import java.util.List;
import java.util.Map;

@RestController
@RequestMapping("/api/game")
@RequiredArgsConstructor
@CrossOrigin(origins = {"http://localhost:3000", "http://localhost:5173", "http://127.0.0.1:5500"})
public class GameController {

    private final GameSessionService gameSessionService;
    private final UserService userService;

    @PostMapping("/start")
    public ResponseEntity<?> startGame(@RequestBody Map<String, Object> request) {
        try {
            Long userId = Long.parseLong(request.get("userId").toString());
            String gameType = (String) request.get("gameType"); // "ai-vs-tiger", "ai-vs-goat", "p2p"

            User user = userService.getUserById(userId)
                    .orElseThrow(() -> new RuntimeException("User not found"));

            GameSession session = gameSessionService.createGameSession(user, gameType);

            Map<String, Object> response = new HashMap<>();
            response.put("success", true);
            response.put("sessionId", session.getId());
            response.put("gameType", session.getGameType());
            response.put("status", session.getStatus());

            return ResponseEntity.status(HttpStatus.CREATED).body(response);
        } catch (Exception e) {
            Map<String, Object> error = new HashMap<>();
            error.put("success", false);
            error.put("message", e.getMessage());
            return ResponseEntity.status(HttpStatus.BAD_REQUEST).body(error);
        }
    }

    @PostMapping("/move")
    public ResponseEntity<?> makeMove(@RequestBody Map<String, Object> request) {
        try {
            Long sessionId = Long.parseLong(request.get("sessionId").toString());
            String move = (String) request.get("move");
            String gameState = (String) request.get("gameState");
            int playerScore = Integer.parseInt(request.get("playerScore").toString());
            int aiScore = Integer.parseInt(request.get("aiScore").toString());
            int moveCount = Integer.parseInt(request.get("moveCount").toString());

            GameSession session = gameSessionService.updateGameState(sessionId, gameState, playerScore, aiScore, moveCount);

            Map<String, Object> response = new HashMap<>();
            response.put("success", true);
            response.put("sessionId", session.getId());
            response.put("move", move);
            response.put("gameState", session.getGameState());

            return ResponseEntity.ok(response);
        } catch (Exception e) {
            Map<String, Object> error = new HashMap<>();
            error.put("success", false);
            error.put("message", e.getMessage());
            return ResponseEntity.status(HttpStatus.BAD_REQUEST).body(error);
        }
    }

    @PostMapping("/end")
    public ResponseEntity<?> endGame(@RequestBody Map<String, Object> request) {
        try {
            Long sessionId = Long.parseLong(request.get("sessionId").toString());
            String winner = (String) request.get("winner");
            int playerScore = Integer.parseInt(request.get("playerScore").toString());
            int aiScore = Integer.parseInt(request.get("aiScore").toString());

            GameSession session = gameSessionService.completeGameSession(sessionId, winner, playerScore, aiScore);
            User user = session.getUser();

            // Update user stats
            if ("player".equals(winner)) {
                userService.recordGameResult(user.getId(), "win");
            } else {
                userService.recordGameResult(user.getId(), "loss");
            }

            Map<String, Object> response = new HashMap<>();
            response.put("success", true);
            response.put("sessionId", session.getId());
            response.put("winner", session.getWinner());
            response.put("finalScore", "Player: " + playerScore + ", AI: " + aiScore);

            return ResponseEntity.ok(response);
        } catch (Exception e) {
            Map<String, Object> error = new HashMap<>();
            error.put("success", false);
            error.put("message", e.getMessage());
            return ResponseEntity.status(HttpStatus.BAD_REQUEST).body(error);
        }
    }

    @GetMapping("/history/{userId}")
    public ResponseEntity<?> getGameHistory(@PathVariable Long userId) {
        try {
            List<GameSession> sessions = gameSessionService.getUserGameHistory(userId);

            Map<String, Object> response = new HashMap<>();
            response.put("success", true);
            response.put("totalGames", sessions.size());
            response.put("sessions", sessions);

            return ResponseEntity.ok(response);
        } catch (Exception e) {
            Map<String, Object> error = new HashMap<>();
            error.put("success", false);
            error.put("message", e.getMessage());
            return ResponseEntity.status(HttpStatus.BAD_REQUEST).body(error);
        }
    }

    @GetMapping("/session/{sessionId}")
    public ResponseEntity<?> getGameSession(@PathVariable Long sessionId) {
        try {
            GameSession session = gameSessionService.getGameSession(sessionId);

            Map<String, Object> response = new HashMap<>();
            response.put("success", true);
            response.put("session", session);

            return ResponseEntity.ok(response);
        } catch (Exception e) {
            Map<String, Object> error = new HashMap<>();
            error.put("success", false);
            error.put("message", e.getMessage());
            return ResponseEntity.status(HttpStatus.NOT_FOUND).body(error);
        }
    }
}
