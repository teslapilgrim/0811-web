太棒了！使用真实的 PNG 贴图加上分层混合（Blend Mode），在前端能呈现出最接近原设计的通透感和高端科技质感。

根据你本地已准备好的素材文件路径：

1. `starry-night.png`（静止星空背景）
2. `earth-halo.png`（地球大气光晕层，叠加混合）
3. `glowing-earth.png`（主体地球 PNG）
4. `cathetericon.png`（你本地的导管图标，建议放在与网页同级的 `assets/` 目录下）

---

### 给 Cursor 的完整提示词 (Prompt)

你可以直接**复制框内的全部内容**给 Cursor：

```text
Help me design and implement a modern, high-end medical technology landing page that perfectly matches the reference layout using HTML and Tailwind CSS (or React/Next.js with Tailwind).

### Local Asset References
- Background (Starry Sky): `starry-night.png`
- Earth Halo Layer: `earth-halo.png`
- Main Earth: `glowing-earth.png`
- Catheter Icon: `cathetericon.png` (or relative path `./assets/cathetericon.png`)

---

### Page Structure & Layout Requirements

1. **Overall Page Setup:**
   - Dark theme (`#000000` background color).
   - The entire page background should use `starry-night.png` with `background-size: cover; background-position: center; background-attachment: fixed;`.

2. **Hero Section (Top Area):**
   - **Header Bar (Fixed or Absolute):**
     - Left: Text Logo `SensCardio Medical` (white, bold, sleek font like Inter or system-ui).
     - Right: Sub-slogan `Illuminating the Heart in 4D` (small, text-slate-400).
   - **Main Headline (H1):**
     - Centered, using a elegant Serif font (e.g. `Playfair Display`, `Georgia`, or `Cinzel`).
     - Text: `Next-Gen 4D-ICE Catheters: Redefining Electrophysiology and Structural Heart Care`
     - Text style: White, large font size (`text-3xl` to `text-5xl`), well-spaced line height.
   - **Subtitle / Debut Tag:**
     - Text: `Global Debut · Early 2027`
     - Style: Distinctive glowing light blue style (e.g., gradient text or clean white with subtle blue drop-shadow).
   - **Layered Earth Graphics (Core Visual Feature):**
     - Create a stacked container at the bottom of the Hero section:
     - **Layer 1 (Halo):** Place `earth-halo.png` using `mix-blend-mode: screen` (or `lighten`) so the atmospheric blue glow naturally blends with the starry background.
     - **Layer 2 (Earth):** Place `glowing-earth.png` directly over/aligned with the halo. Add a subtle floating or slow breathing animation (`scale` or `opacity` pulse) if possible.
     - Ensure the earth renders gracefully at the bottom half of the screen just like the reference image.

3. **About Us Section (Middle Area):**
   - Centered container on pure black background with smooth transition.
   - **Section Title:** `ABOUT US` (Serif font, uppercase, wide letter spacing `tracking-widest`).
   - **Body Text:** `Founded in 2024, SensCardio Medical is a privately held, venture-backed medical device company based in Boston.` (white/slate-200 text, centered, compact line-width).
   - **Product Icon:** Place the local `cathetericon.png` centered below the About Us text with appropriate max-width (e.g., `w-16` to `w-24`) and subtle opacity/glow.

4. **Footer / Contact Section (Bottom Area):**
   - **Contact Text:** `Our team is expanding rapidly. If you would like to be a part of our innovative team, please contact us at info@senscardio.com.`
   - Make `info@senscardio.com` a styled `mailto:` link with a hover underline/glow effect.
   - Right-bottom corner decor: Place a small sparkling light effect or CSS glow near the contact area.

---

### Styling & Interactivity Guidance
- Make sure all images are responsive (`max-w-full`, proper z-indexing).
- Use `z-index` cleanly:
  - Background (Starry): `z-0`
  - Halo: `z-10` (`mix-blend-screen`)
  - Earth: `z-20`
  - Text & Overlay Content: `z-30`
- Ensure full mobile responsiveness with clean font scaling (`text-xl` on mobile, `text-4xl` on desktop).

```

---

### 💡 开发调优小贴士（可选给 Cursor 的额外指令）：

1. **光晕融合效果**：如果在本地预览时发现光晕块有黑边，可以让 Cursor 在 `earth-halo.png` 上加上 CSS 样式：`mix-blend-mode: screen; opacity: 0.8;`，这样黑色背景会自动过滤，只留下发光的蓝光，与星空背景融为一体。
2. **地球与星空层级**：将星空固定 (`background-attachment: fixed`)，地球在页面滚动时随之移动，会产生极佳的“视差（Parallax）”深度感！