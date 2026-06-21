package com.puli.alpha.model;

import jakarta.persistence.*;
import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;
import java.time.LocalDateTime;

@Entity
@Table(name = "game_sessions")
@Data
@NoArgsConstructor
@AllArgsConstructor
@Builder
public class GameSession {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "user_id", nullable = false)
    private User user;

    @Column(nullable = false)
    private String gameType; // "ai-vs-tiger", "ai-vs-goat", "p2p"

    @Column(columnDefinition = "TEXT")
    private String gameState; // JSON representation of board state

    @Column(nullable = false)
    private String status; // "ongoing", "completed", "abandoned"

    private String winner; // "player", "ai", "draw"

    @Column(columnDefinition = "integer default 0")
    private Integer playerScore = 0;

    @Column(columnDefinition = "integer default 0")
    private Integer aiScore = 0;

    @Column(columnDefinition = "integer default 0")
    private Integer moveCount = 0;

    @Column(nullable = false, columnDefinition = "TIMESTAMP DEFAULT CURRENT_TIMESTAMP")
    private LocalDateTime startedAt;

    private LocalDateTime endedAt;

    @Column(nullable = false, columnDefinition = "TIMESTAMP DEFAULT CURRENT_TIMESTAMP")
    private LocalDateTime createdAt;

    @PrePersist
    protected void onCreate() {
        createdAt = LocalDateTime.now();
        startedAt = LocalDateTime.now();
    }
}
