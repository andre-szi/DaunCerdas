"""
leaf_cv.py - Modul Computer Vision DaunCerdas (pendekatan klasik, tanpa deep learning).

Semua hasil adalah PETUNJUK VISUAL berbasis aturan (heuristik), bukan keputusan botani.
Ambang batas perlu dikalibrasi dengan dataset daun sendiri sebelum dipakai di kelas.
"""
import cv2
import numpy as np

MAX_SIDE = 640

# --------------------------------------------------------------------------
# Muat gambar & cek kualitas
# --------------------------------------------------------------------------
def load_image(file_bytes: bytes):
    arr = np.frombuffer(file_bytes, np.uint8)
    img = cv2.imdecode(arr, cv2.IMREAD_COLOR)
    if img is None:
        return None
    h, w = img.shape[:2]
    s = MAX_SIDE / max(h, w)
    if s < 1:
        img = cv2.resize(img, (int(w * s), int(h * s)), interpolation=cv2.INTER_AREA)
    return img


def check_quality(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = float(cv2.Laplacian(gray, cv2.CV_64F).var())
    bright = float(gray.mean())
    issues = []
    if blur < 40:
        issues.append("Foto terlihat buram. Tahan kamera lebih stabil dan coba lagi.")
    if bright < 60:
        issues.append("Foto terlalu gelap. Cari tempat yang lebih terang.")
    elif bright > 205:
        issues.append("Foto terlalu terang. Hindari sinar matahari langsung.")
    return {"blur": blur, "brightness": bright, "issues": issues}


# --------------------------------------------------------------------------
# Segmentasi daun
# --------------------------------------------------------------------------
def _largest_filled(mask):
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not cnts:
        return None, None
    cnt = max(cnts, key=cv2.contourArea)
    filled = np.zeros_like(mask)
    cv2.drawContours(filled, [cnt], -1, 255, thickness=cv2.FILLED)
    filled = cv2.medianBlur(filled, 5)  # haluskan noise tepi
    cnts, _ = cv2.findContours(filled, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not cnts:
        return None, None
    cnt = max(cnts, key=cv2.contourArea)
    return filled, cnt


def _background_distance_mask(img):
    """Cadangan: pisahkan objek dari latar polos memakai jarak warna terhadap tepi foto."""
    lab = cv2.cvtColor(img, cv2.COLOR_BGR2LAB).astype(np.float32)
    b = 12
    border = np.concatenate([
        lab[:b].reshape(-1, 3), lab[-b:].reshape(-1, 3),
        lab[:, :b].reshape(-1, 3), lab[:, -b:].reshape(-1, 3)])
    med = np.median(border, axis=0)
    dist = np.linalg.norm(lab - med, axis=2)
    dist = cv2.normalize(dist, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    _, mask = cv2.threshold(cv2.GaussianBlur(dist, (5, 5), 0), 0, 255,
                            cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return mask


def segment_leaf(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, (15, 40, 30), (100, 255, 255))
    filled, cnt = _largest_filled(mask)
    total = img.shape[0] * img.shape[1]
    if filled is None or cv2.contourArea(cnt) / total < 0.03:
        filled, cnt = _largest_filled(_background_distance_mask(img))
    return filled, cnt


# --------------------------------------------------------------------------
# Fitur bentuk & tepi
# --------------------------------------------------------------------------
def _pca_axes(mask):
    ys, xs = np.nonzero(mask)
    pts = np.column_stack([xs, ys]).astype(np.float32)
    c = pts.mean(0)
    cov = np.cov((pts - c).T)
    vals, vecs = np.linalg.eigh(cov)
    axis = vecs[:, 1]   # sumbu utama
    perp = vecs[:, 0]
    return pts, c, axis, perp


def shape_features(mask, cnt):
    area = cv2.contourArea(cnt)
    per = cv2.arcLength(cnt, True)
    hull = cv2.convexHull(cnt)
    solidity = area / max(cv2.contourArea(hull), 1)
    circ = 4 * np.pi * area / max(per ** 2, 1)

    pts, c, axis, perp = _pca_axes(mask)
    p = (pts - c) @ axis
    q = (pts - c) @ perp
    L = float(p.max() - p.min())
    W = float(q.max() - q.min())
    ratio = L / max(W, 1.0)

    nb = 20
    edges = np.linspace(p.min(), p.max(), nb + 1)
    idx = np.clip(np.digitize(p, edges) - 1, 0, nb - 1)
    widths = np.array([q[idx == i].max() - q[idx == i].min() if np.any(idx == i) else 0
                       for i in range(nb)])
    wpos = (int(widths.argmax()) + 0.5) / nb
    asym = abs(wpos - 0.5) > 0.12

    if ratio >= 3.5:
        label = "memanjang (seperti pita)"
    elif ratio >= 2.0:
        label = "lanset (panjang dan ramping)"
    elif ratio >= 1.35:
        label = "bulat telur" if asym else "jorong (lonjong)"
    else:
        label = "membulat"

    return {"bentuk": label, "rasio_pl": round(ratio, 2), "solidity": round(float(solidity), 3),
            "circularity": round(float(circ), 3), "axis": axis, "perp": perp, "center": c,
            "length": L, "width": W, "area": float(area)}


def margin_features(cnt, area):
    scale = np.sqrt(max(area, 1))
    teeth = lobes = 0
    try:
        hull_idx = cv2.convexHull(cnt, returnPoints=False)
        defects = cv2.convexityDefects(cnt, hull_idx)
        if defects is not None:
            d = defects.reshape(-1, 4)  # kompatibel OpenCV 4.x (N,1,4) dan 5.x (N,4)
            depths = d[:, 3] / 256.0 / scale
            teeth = int(((depths > 0.010) & (depths < 0.06)).sum())
            lobes = int((depths >= 0.06).sum())
    except cv2.error:
        pass
    if lobes >= 2:
        label = "berlekuk dalam"
    elif teeth >= 8:
        label = "bergerigi"
    else:
        label = "rata"
    return {"tepi": label, "lekukan_kecil": teeth, "lekukan_dalam": lobes}


# --------------------------------------------------------------------------
# Tulang daun (venasi) - heuristik berbasis filter garis (ridge)
# --------------------------------------------------------------------------
def venation_features(img, mask, shp, mar=None):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8)).apply(gray)
    g = gray.astype(np.float32)
    inside = mask > 0
    g[~inside] = g[inside].mean()
    g = cv2.GaussianBlur(g, (0, 0), 1.6)

    Ixx = cv2.Sobel(g, cv2.CV_32F, 2, 0, ksize=3)
    Iyy = cv2.Sobel(g, cv2.CV_32F, 0, 2, ksize=3)
    Ixy = cv2.Sobel(g, cv2.CV_32F, 1, 1, ksize=3)
    tmp = np.sqrt(((Ixx - Iyy) / 2) ** 2 + Ixy ** 2)
    l1 = (Ixx + Iyy) / 2 + tmp
    l2 = (Ixx + Iyy) / 2 - tmp
    big_is_1 = np.abs(l1) >= np.abs(l2)
    lam_big = np.where(big_is_1, l1, l2)
    lam_small = np.where(big_is_1, l2, l1)
    resp = np.clip(np.abs(lam_big) - np.abs(lam_small), 0, None)  # garis kuat, blob/bintik ditekan

    # arah garis = tegak lurus vektor eigen terbesar
    th_big = 0.5 * np.arctan2(2 * Ixy, Ixx - Iyy)
    th_big = np.where(big_is_1, th_big, th_big + np.pi / 2)
    theta = th_big + np.pi / 2

    # abaikan area dekat tepi daun
    er = max(3, int(0.04 * np.sqrt(shp["area"])))
    core = cv2.erode(mask, np.ones((er * 2 + 1, er * 2 + 1), np.uint8)) > 0
    vals = resp[core]
    empty = {"tulang": "belum dapat ditentukan", "conf": "Belum yakin", "ridge_mask": None,
             "frac_paralel": 0.0, "frac_miring": 0.0, "dominasi_tengah": 0.0, "n_ridge": 0}
    if vals.size < 200 or vals.max() <= 0:
        return empty

    thr = np.percentile(vals, 92)
    ridge = ((resp >= thr) & core).astype(np.uint8)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(ridge, connectivity=8)
    keep = np.zeros_like(ridge)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] >= 25:
            keep[lab == i] = 1
    ys, xs = np.nonzero(keep)
    if len(xs) < 150:
        return empty

    axis, perp, c = shp["axis"], shp["perp"], shp["center"]
    phi = np.arctan2(axis[1], axis[0])
    d = np.abs(((theta[ys, xs] - phi + np.pi / 2) % np.pi) - np.pi / 2)  # 0..pi/2
    deg = np.degrees(d)
    frac_par = float((deg < 20).mean())
    frac_obl = float(((deg >= 25) & (deg <= 75)).mean())

    q = (np.column_stack([xs, ys]) - c) @ perp
    half = shp["width"] / 2
    nb = 9
    bins = np.clip(((q + half) / max(shp["width"], 1) * nb).astype(int), 0, nb - 1)
    par = deg < 20
    dens = np.array([(par & (bins == i)).sum() for i in range(nb)], dtype=float)
    center_d = dens[nb // 2 - 0:nb // 2 + 1].sum()
    others = (dens.sum() - center_d) / (nb - 1)
    dominance = float(center_d / max(others, 1.0))
    even = float(dens.max() / max(dens.mean(), 1.0))

    is_palmate_shape = (
        mar is not None
        and mar["lekukan_dalam"] >= 3
        and shp["solidity"] < 0.75
        and shp["rasio_pl"] < 2.0
    )

    if (frac_par > 0.5 and even < 2.5) or (shp["rasio_pl"] >= 3.5 and frac_par > 0.5 and frac_obl < 0.25):
        label = "sejajar"
        conf = "Yakin" if (frac_par > 0.65 and (even < 2.0 or shp["rasio_pl"] >= 3.5)) else "Cukup yakin"
    elif is_palmate_shape and frac_obl >= 0.30:
        label = "menjari"
        conf = "Yakin" if (mar["lekukan_dalam"] >= 3 and frac_obl >= 0.40 and len(xs) >= 300) else "Cukup yakin"
    elif dominance >= 2.0 and frac_obl >= 0.3:
        label, conf = "menyirip", ("Yakin" if dominance >= 3.5 and frac_obl >= 0.55 else "Cukup yakin")
    elif dominance >= 2.0 and frac_par < 0.5:
        label, conf = "menjari", ("Yakin" if frac_obl >= 0.35 and shp["rasio_pl"] < 1.8 else ("Cukup yakin" if frac_obl >= 0.15 else "Belum yakin"))
    elif dominance < 2.0 and frac_obl >= 0.3:
        label = "menjari"
        if frac_obl >= 0.45 and shp["rasio_pl"] < 1.8 and len(xs) >= 300:
            conf = "Yakin" if (mar is not None and mar["lekukan_dalam"] >= 2) else "Cukup yakin"
        else:
            conf = "Belum yakin"
    else:
        label, conf = "belum dapat ditentukan", "Belum yakin"

    return {"tulang": label, "conf": conf, "ridge_mask": keep,
            "frac_paralel": round(frac_par, 2), "frac_miring": round(frac_obl, 2),
            "dominasi_tengah": round(dominance, 2), "n_ridge": int(len(xs))}


# --------------------------------------------------------------------------
# Warna
# --------------------------------------------------------------------------
def green_ratio(img, mask):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    h, s = hsv[..., 0], hsv[..., 1]
    green = (h >= 35) & (h <= 85) & (s > 40)
    inside = mask > 0
    return float((green & inside).sum() / max(inside.sum(), 1))


# --------------------------------------------------------------------------
# Pipeline utama
# --------------------------------------------------------------------------
def analyze(img):
    q = check_quality(img)
    res = {"img": img, "issues": list(q["issues"]), "quality": q, "ok": False}

    mask, cnt = segment_leaf(img)
    if mask is None or cnt is None:
        res["issues"].append("Daun tidak ditemukan. Letakkan satu daun di tengah, di atas latar polos.")
        return res

    h, w = img.shape[:2]
    area_frac = cv2.contourArea(cnt) / (h * w)
    if area_frac < 0.05:
        res["issues"].append("Daun terlalu kecil di foto. Dekatkan kamera.")
        return res
    if area_frac > 0.92:
        res["issues"].append("Latar tidak terlihat. Gunakan latar polos (kertas putih) agar tepi daun jelas.")
    x, y, bw, bh = cv2.boundingRect(cnt)
    if x <= 2 or y <= 2 or x + bw >= w - 2 or y + bh >= h - 2:
        res["issues"].append("Daun terpotong di tepi foto. Mundurkan kamera sedikit.")

    shp = shape_features(mask, cnt)
    mar = margin_features(cnt, shp["area"])
    ven = venation_features(img, mask, shp, mar)

    contour_img = img.copy()
    cv2.drawContours(contour_img, [cnt], -1, (0, 200, 0), 3)

    ridge_img = img.copy()
    dark = (ridge_img * 0.45).astype(np.uint8)
    ridge_img = np.where(mask[..., None] > 0, ridge_img, dark)
    if ven["ridge_mask"] is not None:
        ridge_img[ven["ridge_mask"] > 0] = (40, 40, 255)  # merah (BGR)
    cv2.drawContours(ridge_img, [cnt], -1, (0, 200, 0), 2)

    res.update({
        "ok": True, "mask": mask, "contour_img": contour_img, "ridge_img": ridge_img,
        "bentuk": shp["bentuk"], "tepi": mar["tepi"], "tulang": ven["tulang"],
        "conf": ven["conf"], "hijau": green_ratio(img, mask),
        "metrics": {"rasio_panjang_lebar": shp["rasio_pl"], "solidity": shp["solidity"],
                    "circularity": shp["circularity"],
                    "lekukan_kecil": mar["lekukan_kecil"], "lekukan_dalam": mar["lekukan_dalam"],
                    "frac_paralel": ven["frac_paralel"], "frac_miring": ven["frac_miring"],
                    "dominasi_tengah": ven["dominasi_tengah"], "n_ridge": ven["n_ridge"],
                    "blur": round(q["blur"], 1), "brightness": round(q["brightness"], 1)},
    })
    return res
