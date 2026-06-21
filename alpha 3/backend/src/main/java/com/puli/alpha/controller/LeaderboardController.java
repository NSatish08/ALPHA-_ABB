package com.puli.alpha.controller;

import com.puli.alpha.service.UserService;
import lombok.RequiredArgsConstructor;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.HashMap;
import java.util.Map;

@RestController
@RequestMapping("/api/leaderboard")
@RequiredArgsConstructor
@CrossOrigin(origins = {"http://localhost:3000", "http://localhost:5173", "http://127.0.0.1:5500"})
public class LeaderboardController {

    private final UserService userService;

    @GetMapping("/top/{limit}")
    public ResponseEntity<?> getTopPlayers(@PathVariable int limit) {
        try {
            Map<String, Object> response = new HashMap<>();
            response.put("success", true);
            response.put("players", userService.getTopPlayers(limit));
            return ResponseEntity.ok(response);
        } catch (Exception e) {
            Map<String, Object> error = new HashMap<>();
            error.put("success", false);
            error.put("message", e.getMessage());
            return ResponseEntity.badRequest().body(error);
        }
    }
}
