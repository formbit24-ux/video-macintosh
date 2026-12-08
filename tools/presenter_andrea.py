# -*- coding: utf-8 -*-
"""DEPRECATO (regola 22): NON usare. Nessun avatar/persona IA nei nuovi video.

Presentatore standard FORMbit24: ANDREA (regola 22, versione abrogata).

Volto, luce, capelli, occhiali, giacca, gesti e labiale sono IDENTICI in
ogni video: questo modulo e' l'UNICA fonte del personaggio. Non modificare
i parametri del volto (colori pelle/capelli, proporzioni, semi) altrimenti
Andrea cambia da un video all'altro.

Uso in un renderer:
    import presenter_andrea
    A = presenter_andrea.crea_andrea(fonts_dir, tts_dir)
    img = A.frame("line0", 0.62, W, H, t01, fmt)            # scena Andrea
    img = A.frame("line2", 0.38, W, H, t01, fmt, ov=ov_fn)   # con grafica

Il labiale e' guidato dall'inviluppo RMS del file tts/<line>.wav a 30 fps;
i battiti di ciglia usano semi fissi: stesso risultato ad ogni render.
"""
import os, json, wave, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

NAVY = (13, 22, 38)
AMBER = (245, 176, 66); CREAM = (247, 243, 234); MUTED = (168, 182, 205)
SKIN = (222, 178, 142); SKIN_D = (198, 152, 118); SKIN_DD = (168, 122, 92)
HAIR = (46, 36, 32); HAIR_D = (32, 25, 22)
JACKET = (34, 40, 52); MOUTH_D = (74, 38, 32)
CHIP_TEXT = "ANDREA \u00b7 FORMBIT24"
NOME = "Andrea"

_AB_CACHE = {}

class _Andrea(object):
    def __init__(self, fonts_dir, tts_dir):
        self.fonts_dir = fonts_dir
        self.tts_dir = tts_dir
        self.durs = json.load(open(os.path.join(tts_dir, "durs.json")))
        self.env = {}
        for i in range(8):
            ln = "line%d" % i
            p = os.path.join(tts_dir, ln + ".wav")
            if not os.path.exists(p):
                continue
            wf = wave.open(p, "rb")
            a = np.frombuffer(wf.readframes(wf.getnframes()), np.int16).astype(np.float32) / 32767
            wf.close()
            win = 22050 // 30
            n = len(a) // win
            rms = np.sqrt((a[:n * win].reshape(n, win) ** 2).mean(axis=1))
            m = rms.max() if rms.max() > 1e-6 else 1.0
            self.env[ln] = rms / m

    def F(self, s):
        return ImageFont.truetype(os.path.join(self.fonts_dir, "Poppins-Bold.ttf"), s)

    def FS(self, s):
        return ImageFont.truetype(os.path.join(self.fonts_dir, "Poppins-SemiBold.ttf"), s)

    # ---- sfondo studio + glow (identici in ogni video)
    def bg_gradient(self, W, H, t01, seed=41):
        img = Image.new("RGB", (W, H), NAVY)
        d = ImageDraw.Draw(img, "RGBA")
        for y in range(H):
            k = y / H
            d.line([(0, y), (W, y)], fill=(int(NAVY[0] + 6 * k), int(NAVY[1] + 11 * k), int(NAVY[2] + 17 * k)))
        rng = np.random.RandomState(seed)
        for i in range(60):
            d.point([(rng.rand() * W, rng.rand() * H * 0.75)], fill=(190, 205, 235, int(26 + 44 * math.sin(t01 * 4 + i))))
        return img, d

    def soft_glow(self, W, H, cx, cy, r, color, amax=70):
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        dist = np.sqrt(((xx - cx) / r) ** 2 + ((yy - cy) / r) ** 2)
        a = np.clip(1.0 - dist, 0, 1) ** 2 * amax
        g = np.zeros((H, W, 4), dtype=np.uint8)
        g[..., 0], g[..., 1], g[..., 2] = color
        g[..., 3] = a.astype(np.uint8)
        return Image.fromarray(g, "RGBA")

    def chip(self, d, xy, txt, fg, bg_, fs, pad=14):
        f = self.F(fs)
        b = d.textbbox((0, 0), txt, font=f)
        w, h = b[2] - b[0], b[3] - b[1]
        x, y = xy
        d.rounded_rectangle([x, y, x + w + 2 * pad, y + h + pad], radius=8, fill=bg_ + (255,))
        d.text((x + pad, y + pad // 2 - 2), txt, font=f, fill=fg + (255,))
        return w + 2 * pad, h + pad

    def blink_amount(self, t01, dur, seed):
        rng = np.random.RandomState(seed)
        ts = np.sort(rng.rand(14)) * dur
        t = t01 * dur
        b = 0.0
        for tb in ts:
            dt = abs(t - tb)
            if dt < 0.075:
                b = max(b, 1.0 - dt / 0.075)
        return b

    def _blob(self, S, cx, cy, rw, rh, color, alpha, blur):
        b = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        db = ImageDraw.Draw(b)
        db.ellipse([cx - rw, cy - rh, cx + rw, cy + rh], fill=color + (alpha,))
        return b.filter(ImageFilter.GaussianBlur(blur))

    # ---- parti statiche del volto: costruite UNA volta per dimensione
    def _andrea_parts(self, u):
        key = int(u * 100)
        if key in _AB_CACHE:
            return _AB_CACHE[key]
        S = int(u * 2.3)
        fcx, fcy = S / 2, S * 0.40
        fw, fh = u * 0.62, u * 0.80
        ey = fcy - fh * 0.12
        my = fcy + fh * 0.335
        below = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        dl = ImageDraw.Draw(below)
        sh_y = fcy + fh * 0.55
        dl.rounded_rectangle([fcx - u * 0.15, fcy + fh * 0.22, fcx + u * 0.15, sh_y + u * 0.18],
                             radius=int(u * 0.07), fill=SKIN_D + (255,))
        below.alpha_composite(self._blob(S, fcx, fcy + fh * 0.30, u * 0.13, fh * 0.08, (120, 82, 58), 70, u * 0.03))
        shw = u * 1.05
        dl.rounded_rectangle([fcx - shw, sh_y + u * 0.12, fcx + shw, S + 40],
                             radius=int(u * 0.18), fill=JACKET + (255,))
        dl.line([fcx - shw * 0.94, sh_y + u * 0.30, fcx - shw * 0.55, sh_y + u * 0.13], fill=(22, 27, 36, 200), width=max(2, int(u * 0.008)))
        dl.line([fcx + shw * 0.94, sh_y + u * 0.30, fcx + shw * 0.55, sh_y + u * 0.13], fill=(22, 27, 36, 200), width=max(2, int(u * 0.008)))
        for k in range(3):
            dl.arc([fcx - shw * (0.30 + 0.22 * k), sh_y + u * 0.20, fcx - shw * (0.05 + 0.22 * k), sh_y + u * 0.75],
                   250, 290, fill=(24, 29, 39, 130), width=max(2, int(u * 0.006)))
        dl.arc([fcx + shw * 0.10, sh_y + u * 0.20, fcx + shw * 0.55, sh_y + u * 0.75],
               250, 290, fill=(24, 29, 39, 130), width=max(2, int(u * 0.006)))
        dl.line([fcx, sh_y + u * 0.40, fcx, S], fill=(58, 66, 82, 220), width=max(2, int(u * 0.010)))
        dl.line([fcx + u * 0.012, sh_y + u * 0.40, fcx + u * 0.012, S], fill=(90, 100, 118, 140), width=max(1, int(u * 0.004)))
        dl.rounded_rectangle([fcx - u * 0.34, sh_y + u * 0.10, fcx - u * 0.10, sh_y + u * 0.24], radius=int(u * 0.03), fill=(42, 50, 64, 255))
        dl.rounded_rectangle([fcx + u * 0.10, sh_y + u * 0.10, fcx + u * 0.34, sh_y + u * 0.24], radius=int(u * 0.03), fill=(30, 36, 47, 255))
        lsz = int(u * 0.10)
        lx, ly = fcx + u * 0.30, sh_y + u * 0.34
        dl.rounded_rectangle([lx - lsz * 1.3, ly - lsz * 0.55, lx + lsz * 1.3, ly + lsz * 0.55], radius=int(lsz * 0.25),
                             outline=AMBER + (200,), width=max(2, int(u * 0.012)))
        dl.text((lx, ly), "F24", font=self.F(int(lsz * 0.62)), fill=AMBER + (215,), anchor="mm")
        for sgn in (-1, 1):
            dl.ellipse([fcx + sgn * fw * 0.46 - u * 0.045, fcy - u * 0.02, fcx + sgn * fw * 0.46 + u * 0.045, fcy + u * 0.09],
                       fill=SKIN_D + (255,))
        skin = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        ds = ImageDraw.Draw(skin)
        ds.ellipse([fcx - fw / 2, fcy - fh / 2, fcx + fw / 2, fcy + fh / 2], fill=SKIN + (255,))
        ds.ellipse([fcx - fw * 0.32, fcy + fh * 0.08, fcx + fw * 0.32, fcy + fh * 0.60], fill=SKIN + (255,))
        arr = np.asarray(skin, dtype=np.float32)
        gx = np.linspace(1.16, 0.62, S, dtype=np.float32)[None, :, None]
        gy = np.linspace(1.06, 0.92, S, dtype=np.float32)[:, None, None]
        arr[..., :3] = np.clip(arr[..., :3] * gx * gy, 0, 255)
        skin = Image.fromarray(arr.astype(np.uint8), "RGBA").filter(ImageFilter.GaussianBlur(3))
        below.alpha_composite(skin)
        rim = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        dr = ImageDraw.Draw(rim)
        dr.arc([fcx - fw / 2, fcy - fh / 2, fcx + fw / 2, fcy + fh / 2], 115, 205, fill=(255, 232, 200, 170), width=max(3, int(u * 0.020)))
        dr.arc([fcx - fw * 0.32, fcy + fh * 0.08, fcx + fw * 0.32, fcy + fh * 0.60], 120, 175, fill=(255, 228, 195, 120), width=max(2, int(u * 0.012)))
        below.alpha_composite(rim.filter(ImageFilter.GaussianBlur(u * 0.012)))
        below.alpha_composite(self._blob(S, fcx + fw * 0.30, fcy + fh * 0.02, fw * 0.24, fh * 0.40, (110, 72, 46), 80, u * 0.045))
        below.alpha_composite(self._blob(S, fcx, fcy + fh * 0.52, fw * 0.24, fh * 0.06, (100, 66, 46), 75, u * 0.04))
        for sgn in (-1, 1):
            below.alpha_composite(self._blob(S, fcx + sgn * fw * 0.30, fcy + fh * 0.16, fw * 0.10, fh * 0.10, (140, 96, 66), 55, u * 0.035))
            below.alpha_composite(self._blob(S, fcx + sgn * fw * 0.20, fcy - fh * 0.06, fw * 0.11, fh * 0.05, (130, 90, 62), 50, u * 0.03))
        below.alpha_composite(self._blob(S, fcx, fcy - fh * 0.28, fw * 0.24, fh * 0.12, (255, 228, 198), 42, u * 0.05))
        hl = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        dh = ImageDraw.Draw(hl)
        dh.pieslice([fcx - fw / 2 - u * 0.025, fcy - fh / 2 - u * 0.10, fcx + fw / 2 + u * 0.025, fcy + fh * 0.12],
                    180, 360, fill=HAIR + (255,))
        dh.polygon([(fcx - fw * 0.48, fcy - fh * 0.02), (fcx - fw * 0.30, fcy - fh * 0.30),
                    (fcx - fw * 0.05, fcy - fh * 0.44), (fcx + fw * 0.22, fcy - fh * 0.40),
                    (fcx + fw * 0.40, fcy - fh * 0.22), (fcx + fw * 0.48, fcy - fh * 0.02),
                    (fcx + fw * 0.30, fcy - fh * 0.12), (fcx - fw * 0.10, fcy - fh * 0.10)],
                   fill=HAIR + (255,))
        dh.rounded_rectangle([fcx - fw * 0.52, fcy - fh * 0.10, fcx - fw * 0.40, fcy + u * 0.06], radius=int(u * 0.03), fill=HAIR + (255,))
        dh.rounded_rectangle([fcx + fw * 0.40, fcy - fh * 0.10, fcx + fw * 0.52, fcy + u * 0.06], radius=int(u * 0.03), fill=HAIR_D + (255,))
        for k in range(9):
            a0 = math.pi * (0.10 + 0.80 * k / 8)
            x1 = fcx + math.cos(a0) * fw * 0.54
            y1 = fcy - fh * 0.08 + math.sin(a0) * fh * 0.08 - fh * 0.32
            x2 = fcx + math.cos(a0) * fw * 0.40
            y2 = fcy - fh * 0.02 + math.sin(a0) * fh * 0.06
            dh.line([x1, y1, x2, y2], fill=HAIR_D + (170,), width=max(2, int(u * 0.009)))
        for k in range(5):
            a0 = math.pi * (0.16 + 0.55 * k / 4)
            x1 = fcx + math.cos(a0) * fw * 0.50
            y1 = fcy - fh * 0.12 + math.sin(a0) * fh * 0.06 - fh * 0.30
            x2 = fcx + math.cos(a0) * fw * 0.42
            y2 = fcy - fh * 0.06 + math.sin(a0) * fh * 0.05
            dh.line([x1, y1, x2, y2], fill=(96, 78, 64, 130), width=max(2, int(u * 0.006)))
        dh.arc([fcx - fw * 0.26, fcy - fh * 0.48, fcx - fw * 0.02, fcy - fh * 0.20], 210, 330, fill=(18, 14, 12, 160), width=max(2, int(u * 0.007)))
        dh.arc([fcx + fw * 0.04, fcy - fh * 0.46, fcx + fw * 0.30, fcy - fh * 0.18], 210, 330, fill=(18, 14, 12, 140), width=max(2, int(u * 0.007)))
        below.alpha_composite(hl.filter(ImageFilter.GaussianBlur(u * 0.008)))
        below.alpha_composite(self._blob(S, fcx, fcy - fh * 0.44, fw * 0.34, fh * 0.08, (20, 15, 12), 80, u * 0.02))
        below.alpha_composite(self._blob(S, fcx - fw * 0.30, fcy - fh * 0.30, fw * 0.10, fh * 0.12, (120, 100, 84), 50, u * 0.025))
        for sgn in (-1, 1):
            ex = fcx + sgn * fw * 0.20
            dl.rounded_rectangle([ex - u * 0.097, ey - u * 0.072, ex + u * 0.092, ey - u * 0.046],
                                 radius=int(u * 0.012), fill=HAIR + (255,))
        dl.polygon([(fcx - u * 0.014, ey + u * 0.015), (fcx + u * 0.014, ey + u * 0.015),
                    (fcx + u * 0.045, fcy + fh * 0.135), (fcx - u * 0.026, fcy + fh * 0.15)], fill=SKIN_D + (255,))
        below.alpha_composite(self._blob(S, fcx + u * 0.02, fcy + fh * 0.04, u * 0.012, fh * 0.10, (130, 90, 62), 55, u * 0.02))
        for sgn in (-1, 1):
            dl.ellipse([fcx + sgn * u * 0.030 - u * 0.011, fcy + fh * 0.145, fcx + sgn * u * 0.030 + u * 0.011, fcy + fh * 0.163],
                       fill=(104, 70, 50, 210))
        for sgn in (-1, 1):
            dl.arc([fcx + sgn * u * 0.05 - u * 0.03, fcy + fh * 0.16, fcx + sgn * u * 0.05 + u * 0.03, fcy + fh * 0.30],
                   250 if sgn < 0 else 290, 290 if sgn < 0 else 250, fill=(150, 106, 78, 90), width=max(2, int(u * 0.006)))
        below.alpha_composite(self._blob(S, fcx - fw * 0.26, fcy + fh * 0.40, fw * 0.14, fh * 0.13, HAIR, 70, u * 0.035))
        below.alpha_composite(self._blob(S, fcx + fw * 0.26, fcy + fh * 0.40, fw * 0.14, fh * 0.13, HAIR, 70, u * 0.035))
        below.alpha_composite(self._blob(S, fcx, fcy + fh * 0.50, fw * 0.26, fh * 0.09, HAIR, 65, u * 0.04))
        below.alpha_composite(self._blob(S, fcx, fcy + fh * 0.245, fw * 0.13, fh * 0.028, HAIR, 95, u * 0.02))
        below = below.filter(ImageFilter.GaussianBlur(0.8))
        above = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        da = ImageDraw.Draw(above)
        gl = (22, 22, 28, 225)
        gw = max(2, int(u * 0.010))
        for sgn in (-1, 1):
            ex = fcx + sgn * fw * 0.20
            da.rounded_rectangle([ex - u * 0.100, ey - u * 0.066, ex + u * 0.100, ey + u * 0.066],
                                 radius=int(u * 0.030), outline=gl, width=gw)
            da.ellipse([ex - u * 0.098, ey - u * 0.064, ex + u * 0.098, ey + u * 0.064], fill=(26, 34, 50, 20))
            poly = [(ex - u * 0.075, ey - u * 0.052), (ex + u * 0.005, ey - u * 0.052),
                    (ex - u * 0.042, ey + u * 0.012)]
            da.polygon(poly, fill=(255, 255, 255, 24))
            da.line([ex + sgn * u * 0.100, ey - u * 0.018, ex + sgn * fw * 0.47, ey - u * 0.028], fill=gl, width=gw)
        da.line([fcx - fw * 0.098, ey - u * 0.040, fcx + fw * 0.098, ey - u * 0.040], fill=gl, width=gw)
        above = above.filter(ImageFilter.GaussianBlur(0.8))
        meta = dict(S=S, fcx=fcx, ey=ey, my=my, ex_off=fw * 0.20)
        _AB_CACHE[key] = (below, above, meta)
        return _AB_CACHE[key]

    def draw_andrea(self, img, d, t01, jaw, blink, W, H, fmt, cxs=0.5, sc=1.0):
        if fmt == "h":
            u = H * 0.50 * sc; hy = H * 0.52
        else:
            u = W * 0.46 * sc; hy = H * 0.26
        below, above, m = self._andrea_parts(u)
        S = m["S"]
        bob = u * (0.006 * math.sin(t01 * 13.0) + 0.004 * jaw)
        sway = u * 0.008 * math.sin(t01 * 5.0 + 1.0)
        hx = W * cxs + sway
        px = int(hx - S / 2); py = int(hy - S * 0.40 + bob)
        img.paste(below, (px, py), below)
        dl = ImageDraw.Draw(img, "RGBA")
        for sgn in (-1, 1):
            ex = m["fcx"] + sgn * m["ex_off"] + px
            ey = m["ey"] + py
            ew, eh = u * 0.092, u * 0.040 * (1.0 - 0.92 * blink)
            if eh > u * 0.006:
                dl.ellipse([ex - ew, ey - eh, ex + ew, ey + eh], fill=(232, 226, 218, 255))
                ir = u * 0.024 * (1.0 - 0.9 * blink)
                dl.ellipse([ex - ir, ey - ir, ex + ir, ey + ir], fill=(52, 78, 120, 255))
                dl.ellipse([ex - ir * 0.45, ey - ir * 0.45, ex + ir * 0.45, ey + ir * 0.45], fill=(12, 15, 22, 255))
                dl.ellipse([ex - ir * 0.45, ey - ir * 0.55, ex - ir * 0.08, ey - ir * 0.18], fill=(255, 255, 255, 170))
                dl.arc([ex - ew, ey - eh * 1.1, ex + ew, ey + eh * 1.6], 190, 350, fill=(122, 86, 62, 150), width=max(2, int(u * 0.008)))
            else:
                dl.line([ex - ew, ey, ex + ew, ey], fill=(66, 48, 38, 255), width=max(2, int(u * 0.012)))
        my = m["my"] + py; fcx_i = m["fcx"] + px
        mw = u * 0.072 * (1.0 + 0.35 * jaw)
        mh = u * (0.005 + 0.080 * jaw)
        dl.ellipse([fcx_i - mw, my - mh, fcx_i + mw, my + mh], fill=MOUTH_D + (255,))
        if jaw > 0.30:
            tl_a = int(190 * max(0.0, min(1.0, (jaw - 0.30) / 0.3)))
            dl.rounded_rectangle([fcx_i - mw * 0.82, my - mh * 0.9, fcx_i + mw * 0.82, my - mh * 0.35],
                                 radius=int(u * 0.006), fill=(224, 217, 205, tl_a))
        dl.line([fcx_i - mw * 1.05, my - mh - u * 0.008, fcx_i + mw * 1.05, my - mh - u * 0.008],
                fill=(116, 68, 56, 220), width=max(2, int(u * 0.010)))
        img.paste(above, (px, py), above)
        return img, ImageDraw.Draw(img, "RGBA")

    def frame(self, line, cxs, W, H, t01, fmt, ov=None, sc=1.0):
        """Frame completo della scena Andrea: sfondo studio + presentatore + chip nome."""
        dur = self.durs[line]
        env = self.env[line]
        idx = min(int(t01 * dur * 30), len(env) - 1)
        i0, i2 = max(0, idx - 1), min(idx + 1, len(env) - 1)
        r = float(env[i0]) * 0.25 + float(env[idx]) * 0.5 + float(env[i2]) * 0.25
        jaw = max(0.0, min(1.0, r * 2.4)) * 0.75
        bl = self.blink_amount(t01, dur, 5 + len(line))
        img, d = self.bg_gradient(W, H, t01, 41)
        rgba = img.convert("RGBA")
        gy = H * 0.50 if fmt == "h" else H * 0.28
        gr = H * 0.75 if fmt == "h" else W * 0.85
        rgba.alpha_composite(self.soft_glow(W, H, W * cxs, gy, gr, (150, 180, 235), amax=42))
        img = rgba.convert("RGB")
        d = ImageDraw.Draw(img, "RGBA")
        img, d = self.draw_andrea(img, d, t01, jaw, bl, W, H, fmt, cxs, sc)
        self.chip(d, (int(W * 0.07), int(H * 0.115 if fmt == "h" else H * 0.085)),
                  CHIP_TEXT, NAVY, AMBER, int(W * 0.020) if fmt == "h" else int(W * 0.028))
        if ov:
            ov(img, d, t01, W, H, fmt)
        return img


def crea_andrea(fonts_dir, tts_dir):
    """Carica il presentatore standard (volto identico ad ogni avvio)."""
    return _Andrea(fonts_dir, tts_dir)
