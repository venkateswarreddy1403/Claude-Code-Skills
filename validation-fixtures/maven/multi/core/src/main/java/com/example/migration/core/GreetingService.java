package com.example.migration.core;

import org.springframework.stereotype.Service;

@Service
public class GreetingService {

    public String greeting() {
        return "hello-from-core";
    }
}
