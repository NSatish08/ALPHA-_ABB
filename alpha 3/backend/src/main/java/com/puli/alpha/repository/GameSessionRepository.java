package com.puli.alpha.repository;

import com.puli.alpha.model.GameSession;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface GameSessionRepository extends JpaRepository<GameSession, Long> {
    List<GameSession> findByUserId(Long userId);
    List<GameSession> findByUserIdAndStatus(Long userId, String status);
    
    @Query("SELECT COUNT(g) FROM GameSession g WHERE g.user.id = :userId AND g.winner = 'player'")
    long countWinsByUserId(@Param("userId") Long userId);
    
    @Query("SELECT COUNT(g) FROM GameSession g WHERE g.user.id = :userId AND g.winner = 'ai'")
    long countLossesByUserId(@Param("userId") Long userId);
    
    @Query("SELECT COUNT(g) FROM GameSession g WHERE g.user.id = :userId AND g.status = 'completed'")
    long countCompletedGamesByUserId(@Param("userId") Long userId);
}
