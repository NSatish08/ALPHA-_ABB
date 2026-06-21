package com.puli.alpha.service;

import com.puli.alpha.model.User;
import com.puli.alpha.repository.UserRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.Optional;

@Service
@RequiredArgsConstructor
@Transactional
public class UserService {

    private final UserRepository userRepository;
    private final PasswordEncoder passwordEncoder;

    public User registerUser(String username, String email, String password, String displayName) {
        if (userRepository.existsByUsername(username)) {
            throw new RuntimeException("Username already exists");
        }
        if (userRepository.existsByEmail(email)) {
            throw new RuntimeException("Email already exists");
        }

        User user = User.builder()
                .username(username)
                .email(email)
                .password(passwordEncoder.encode(password))
                .displayName(displayName != null ? displayName : username)
                .score(0)
                .winsAgainstAI(0)
                .lossesAgainstAI(0)
                .totalGamesPlayed(0)
                .isActive(true)
                .build();

        return userRepository.save(user);
    }

    public Optional<User> getUserByUsername(String username) {
        return userRepository.findByUsername(username);
    }

    public Optional<User> getUserById(Long id) {
        return userRepository.findById(id);
    }

    public User updateUserScore(Long userId, int scoreIncrement) {
        User user = userRepository.findById(userId)
                .orElseThrow(() -> new RuntimeException("User not found"));
        user.setScore(user.getScore() + scoreIncrement);
        return userRepository.save(user);
    }

    public User recordGameResult(Long userId, String result) {
        User user = userRepository.findById(userId)
                .orElseThrow(() -> new RuntimeException("User not found"));
        user.setTotalGamesPlayed(user.getTotalGamesPlayed() + 1);
        if ("win".equals(result)) {
            user.setWinsAgainstAI(user.getWinsAgainstAI() + 1);
            user.setScore(user.getScore() + 10);
        } else if ("loss".equals(result)) {
            user.setLossesAgainstAI(user.getLossesAgainstAI() + 1);
        }
        return userRepository.save(user);
    }

    public List<User> getTopPlayers(int limit) {
        return userRepository.findAll().stream()
                .sorted((a, b) -> b.getScore().compareTo(a.getScore()))
                .limit(limit)
                .toList();
    }

    public boolean validatePassword(String rawPassword, String encodedPassword) {
        return passwordEncoder.matches(rawPassword, encodedPassword);
    }
}
