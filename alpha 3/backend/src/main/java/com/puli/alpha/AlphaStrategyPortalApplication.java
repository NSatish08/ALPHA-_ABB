package com.puli.alpha;

import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.ComponentScan;

@SpringBootApplication
@ComponentScan(basePackages = "com.puli.alpha")
public class AlphaStrategyPortalApplication {

    public static void main(String[] args) {
        SpringApplication.run(AlphaStrategyPortalApplication.class, args);
    }

}
