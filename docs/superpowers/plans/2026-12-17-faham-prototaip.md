# Faham Prototaip Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Prototaip web 7 skrin app "Faham" dalam bingkai telefon, boleh ditekan, untuk presentation.

**Architecture:** Satu fail HTML statik (CSS + JS sebaris), navigasi antara skrin dengan `data-screen`. Diterbitkan sebagai artifact (jenis Design) supaya ada pautan untuk dibuka di telefon.

**Tech Stack:** HTML/CSS/vanilla JS; Playwright (sedia ada) untuk semakan.

**Spec:** `docs/superpowers/specs/2026-12-17-faham-prototaip-design.md`

## Global Constraints
- Warna: #9BC453 (utama), #E4E6E5 (latar kad), #4B5E50 (teks). Bahasa: BM.
- Fardu ain & isi mualaf berlabel "Percuma". Markah = topik, bukan orang.
- Suis notifikasi berasingan: Azan / Peringatan / Promosi.
- Slot ustaz: "3/5 slot hari ini".

## Review Focus
- Paparan telefon sebenar (lebar 360–430px): tiada skrol mendatar, bingkai tak dipaparkan; desktop: bingkai telefon di tengah.
- Setiap skrin boleh dicapai dan boleh kembali (tab bawah / butang kembali).
- Pilihan pembuka mengubah kandungan Utama (mualaf vs dalami).
- Butang "Rakam" mensimulasikan rakaman → keputusan teguran ustaz.
- Teks panjang BM tidak terpotong dalam kad.

---

### Task 1: Prototaip lengkap
**Files:** Create `projects/faham-app/index.html`; Test `projects/faham-app/check.cjs`
**Interfaces:** `go(screenId: string)`; skrin: `onboard, home, learn, analysis, recite, ask, premium, notif`; atribut `data-go="<screenId>"` pada elemen boleh tekan; `<body data-path="baru|dalami">`.

- [ ] Step 1: Tulis `check.cjs` (Playwright, viewport 390x844): buka fail, tekan "Baru kenal Islam" → jangka `#home` kelihatan dan teks "Asas Solat untuk Mualaf"; untuk setiap tab bawah jangka skrin sepadan kelihatan; di `recite` tekan `#recBtn`, tunggu, jangka teks "Teguran Ustaz"; jangka `scrollWidth <= 390`; simpan tangkapan skrin setiap skrin ke scratchpad.
- [ ] Step 2: Jalankan `node projects/faham-app/check.cjs` → GAGAL (fail tiada).
- [ ] Step 3: Bina `index.html` ikut spec (8 skrin termasuk notif).
- [ ] Step 4: Jalankan semula → LULUS; semak tangkapan skrin secara visual.
- [ ] Step 5: Commit.

### Task 2: Terbit & kongsi
- [ ] Step 1: create_from_type (Design) → masukkan `index.html`, terbitkan.
- [ ] Step 2: Beri pautan kepada pengguna.
