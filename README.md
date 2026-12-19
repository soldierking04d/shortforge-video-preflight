<!-- instant-browser-diagnostic:start -->
> **[Try Instant Browser Diagnostic (Zero Install)](https://soldierking04d.github.io/dev-creator-tools/?utm_source=github&utm_medium=repo_readme&utm_campaign=shortforge-video-preflight&utm_content=top_banner#video-preflight)**<br>
> Score your first three seconds and export settings. No video upload. [Run the local FFmpeg check](#free-open-source-preflight-check-30-seconds).
<!-- instant-browser-diagnostic:end -->

# ShortForge Preflight — Local FFmpeg Quality Gate & Viral Hook Analyzer for Short-Form Video

> **Stop burning TikTok Shop, YouTube Shorts, and Reels accounts on corrupted renders, `<720p` exports, black-frame hooks, `>25dB` audio spikes, or duplicate perceptual hashes.**

[![Get ShortForge Pro CLI ($29)](https://img.shields.io/badge/Get_ShortForge_Pro_CLI-Teardown_&_Anti--Dedup_($29)-eb5757?style=for-the-badge)](https://soldierking8.gumroad.com/l/ayazln)
[![Payhip Mirror](https://img.shields.io/badge/Payhip_Mirror-Instant_ZIP-00b894?style=for-the-badge)](https://payhip.com/b/Txd4y)

![ShortForge Cover](assets/shortforge_cover_1280x720.jpg)

---

## Why Batch & AI Short Videos Stall at 0–200 Views

80% of sudden 0–200 view stalls in automated or AI-assisted vertical video pipelines come from silent engineering defects rather than "bad luck":
1. **Broken Mux Timestamps** (e.g., a 15s clip muxed with a 5000s container duration);
2. **Dark / Static 0–2s Opening Frames** (mean luma `<18` or near-zero optical motion causing immediate swipe-away);
3. **Sub-720p Exports or Missing Audio Streams** auto-throttled by feed ranking gates;
4. **`>25 dB` Audio Cut Pops & Duplicate Multi-Frame Hashes** across re-exported templates.

---

## Free Open-Source Preflight Check (30 Seconds)

Requires Python `3.10+` and `ffmpeg` / `ffprobe` in `PATH`:
```bash
python3 shortforge_preflight_lite.py your_short.mp4 --expected-sec 60
```
Exits with code `2` (`BLOCK`) if any hard technical defect is detected so broken renders never reach your upload queue.

---

## Upgrade to ShortForge Pro CLI ($29 One-Time, Zero Monthly SaaS Fee)

Want to reverse-engineer winning TikTok Shop / Shorts / Douyin competitor videos in 10 seconds locally? **ShortForge Pro v1.0** adds:
1. **10-Second Viral Commerce Video Deconstructor (`viral_commerce_deconstructor.py`)**: Extracts exact scene-cut timestamps (`0–3s Golden Hook`, `Body Demo`, `CTA Close`) and renders an annotated **3×3 Storyboard Contact Sheet JPG** + Markdown shot-by-shot replication blueprint;
2. **Full CV + Audio Continuity Hard-Gate (`algo_preflight_scorer.py`)**: `0–2s` hook motion energy scoring, `>3s` frozen-frame detector, `>25 dB` active audio spike detector, and **5-point multi-frame `dHash` duplicate ledger**;
3. **Multi-Platform Banned Ad-Claim & Title Compliance Scanner** + ready-to-run **FFmpeg Anti-Dedup Remix Command**.

👉 **Download ShortForge Pro CLI ($29)**:
- **Gumroad**: https://soldierking8.gumroad.com/l/ayazln
- **Payhip Mirror**: https://payhip.com/b/Txd4y

## License
MIT (Lite Preflight Script)
