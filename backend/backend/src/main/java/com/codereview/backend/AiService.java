package com.codereview.backend;

import org.springframework.stereotype.Service;

@Service
public class AiService {

    public String analyzeCode(String title, String description) {
        // Simülasyon mesajı
        return "AI Review: '" + title + "' incelendi. Mantık hatası bulunmadı.";
    }
}
