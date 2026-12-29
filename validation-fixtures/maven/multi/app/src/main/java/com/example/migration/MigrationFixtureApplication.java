package com.example.migration;

import com.example.migration.core.GreetingService;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;

@SpringBootApplication
public class MigrationFixtureApplication {

    public static void main(String[] args) {
        SpringApplication.run(MigrationFixtureApplication.class, args);
    }

    @Bean
    GreetingService greetingService() {
        return new GreetingService();
    }
}
