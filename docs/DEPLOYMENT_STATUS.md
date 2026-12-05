# Deployment status

## December 4, 2026 · Cover QR code

The **Scan to share** QR code and its clickable link use [churchfires.slopcopy.com](https://churchfires.slopcopy.com/). After GitHub Pages deployed commit `966f8881a2e6b0680c29ac081b9a00d889e5ee15`, the public cover's QR decoded at six desktop, projector, and phone viewport sizes. The target redirected to the presentation and returned HTTP 200. [Successful Pages run](https://github.com/ShootPara/church-fires/actions/runs/47455466760)

## December 3, 2026 · Children’s edition

The original cover now opens a ten-page lesson for ages 7–11. Teachers can read or print the timed script and give each student a double-sided handout. [Live lesson](https://shootpara.github.io/church-fires/children/) · [Teacher script](https://shootpara.github.io/church-fires/children/teacher-script.html) · [Student handout](https://shootpara.github.io/church-fires/children/kids-handout.html)

GitHub Pages deployed content commit `d2d57e03baaa12259851c07ab92647b917f04a14`. The first run uploaded the artifact, then failed to find it during deployment. A fresh run of the same commit passed build, validation, upload and deployment. [Pull request](https://github.com/ShootPara/church-fires/pull/1) · [Successful Pages run](https://github.com/ShootPara/church-fires/actions/runs/47252259354)

- Opened the public cover link with keyboard navigation, followed all ten pages, used the contents menu, and followed a source link back to the original March 24 investigation. Checked the public HTML and PDF links and the handout’s labeled fields.
- Checked every story page at 1366×768, 1280×720 and 1024×768. The pictures, prompts and page controls fit in the projected view. Checked narrow layouts at 390 and 320 CSS pixels. The local copy also opened with the network disabled, and the original cover link worked in a JavaScript-disabled browser.
- Matched the public PDFs byte for byte to the reviewed copies. Rendered all three teacher pages and both student pages. A fresh Letter print from each HTML version produced the same page count and page text. The ten teacher cues span 15 minutes, including discussion and handout time. Actual classroom timing and physical-phone use remain untested.
- Checked the original player’s opening audio, selected article recordings and transcripts, the two recordings on slide 44, direct YouTube timestamps, local video, fullscreen, and the final repository link. The adult HTML gained a single cover link. The original media and player script matched the pre-release build.

## November 11, 2026 · Original presentation

- Live site: https://shootpara.github.io/church-fires/
- Repository: https://github.com/ShootPara/church-fires
- Deployed content commit: `ae07f302d68740614a7f7f2ecc6da4b36d4af3f1`
- Successful GitHub Actions run: https://github.com/ShootPara/church-fires/actions/runs/43058904242
- Pages configuration: GitHub Actions workflow, public HTTPS, no custom domain.

### Verified

A new local Git clone containing only committed files built and passed `scripts/validate_site.py dist`. No credentials, Drive mount, ignored exports or third-party Python packages were used. The same build/validator passed on the GitHub Linux runner. Actions upload and Pages deployment completed successfully.

The public HTTPS site passed browser checks for the opening speaker, replacement article playback, silence on continuation slide 22, both slide 44 recordings and selected transcripts, corrected slides 51/52, slide 73 text, slide 75 MP4 playback at 1280x720, clean slide 6 label and enter/exit fullscreen icons. Local browser checks also verified the exact YouTube starts, no replacement JPG in those player areas, click-only iframe loading, iframe removal on slide changes and the last-page GitHub link inside slide bounds. YouTube network playback was not asserted; the direct timestamped links remain available if embedding fails.

The tracked source tree is about 259 MB; published files about 234 MB. Every individual committed file is below 100 MiB. Credentials and generated audio intermediates are excluded. All final media required for ordinary build/playback is committed, apart from the two explicitly external YouTube videos.

Limits: no physical-phone acceptance, complete human listening review of the article recordings, or guarantee of YouTube availability on visitor networks. Existing desktop and simulated phone viewport checks are documented in the prior results.

This status-only documentation commit does not change deployed site content and uses `[skip ci]` to avoid rebuilding the identical artifact. Future site changes should use the normal workflow.
