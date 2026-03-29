package com.codereview.backend;

import java.util.List;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RestController;

@RestController
public class PullRequestController {

    private final PullRequestRepository repository;

    @Autowired // EKLENDİ: AiService bağlantısı
    private AiService aiService;

    public PullRequestController(PullRequestRepository repository) {
        this.repository = repository;
    }

    @GetMapping("/ping")
    public String ping() {
        return "Sunucu çalışıyor!";
    }

    @GetMapping("/pullrequests")
    public List<PullRequest> getPullRequests() {
        return repository.findAll();
    }

    @PostMapping("/pullrequests")
    public PullRequest addPullRequest(@RequestBody PullRequest pr) {
        String analiz = aiService.analyzeCode(pr.getBaslik(), "Yazar: " + pr.getYazar());
        pr.setAiReview(analiz);
        return repository.save(pr);
    }

    @DeleteMapping("/pullrequests/{id}")
    public String deletePullRequest(@PathVariable Long id) {
        repository.deleteById(id);
        return "Silindi!";
    }

    @PutMapping("/pullrequests/{id}")
    public PullRequest updatePullRequest(@PathVariable Long id, @RequestBody PullRequest yeniPr) {
        PullRequest pr = repository.findById(id).orElse(null);
        if (pr != null) {
            pr.setBaslik(yeniPr.getBaslik());
            pr.setYazar(yeniPr.getYazar());
            pr.setSatirSayisi(yeniPr.getSatirSayisi());
            return repository.save(pr);
        }
        return null;
    }
}
