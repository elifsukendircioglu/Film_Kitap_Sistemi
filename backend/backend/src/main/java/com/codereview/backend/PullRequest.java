package com.codereview.backend;

import jakarta.persistence.Entity;
import jakarta.persistence.GeneratedValue;
import jakarta.persistence.GenerationType;
import jakarta.persistence.Id;

@Entity
public class PullRequest {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String baslik;
    private String yazar;
    private int satirSayisi;

    public PullRequest() {}

    public PullRequest(String baslik, String yazar, int satirSayisi) {
        this.baslik = baslik;
        this.yazar = yazar;
        this.satirSayisi = satirSayisi;
    }

    public Long getId() { return id; }
    public void setId(Long id) { this.id = id; }
    public String getBaslik() { return baslik; }
    public void setBaslik(String baslik) { this.baslik = baslik; }
    public String getYazar() { return yazar; }
    public void setYazar(String yazar) { this.yazar = yazar; }
    public int getSatirSayisi() { return satirSayisi; }
    public void setSatirSayisi(int satirSayisi) { this.satirSayisi = satirSayisi; }
    // Mevcut değişkenlerin altına ekle
private String aiReview;

// Getter ve Setter metotlarını ekle
public String getAiReview() {
    return aiReview;
}

public void setAiReview(String aiReview) {
    this.aiReview = aiReview;
}
}

