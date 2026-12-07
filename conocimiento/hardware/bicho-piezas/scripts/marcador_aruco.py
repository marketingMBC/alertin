#!/usr/bin/env python3
"""Genera el ArUco 48 (DICT_4X4_50) para Bicho: PNG a 600 ppp y SVG vectorial, 80 mm de negro + 10 mm de borde blanco.
Uso: python3 -I marcador_aruco.py <carpeta_salida>   (necesita opencv-python-headless solo para comprobar el patrón)"""
import sys, os
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
ID, NEGRO, BORDE = 48, 80.0, 10.0
P = [[0,0,0,0,0,0],[0,0,1,0,1,0],[0,0,0,0,0,0],[0,0,0,1,0,0],[0,1,1,1,0,0],[0,0,0,0,0,0]]   # 1 = blanco
try:
    import cv2, numpy as np
    d = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)
    assert (d.generateImageMarker(ID, 6) // 255).tolist() == P, "el patrón no coincide con OpenCV"
    ppmm = 600 / 25.4; lado = int(round((NEGRO + 2 * BORDE) * ppmm)); celda = NEGRO / 6 * ppmm
    img = np.full((lado, lado), 255, np.uint8); b = int(round(BORDE * ppmm))
    for r in range(6):
        for c in range(6):
            if P[r][c] == 0:
                img[int(round(b + r * celda)):int(round(b + (r + 1) * celda)), int(round(b + c * celda)):int(round(b + (c + 1) * celda))] = 0
    cv2.imwrite(os.path.join(OUT, "aruco-48-80mm-600ppp.png"), img)
    det = cv2.aruco.ArucoDetector(d, cv2.aruco.DetectorParameters())
    small = cv2.resize(img, (100, 100), interpolation=cv2.INTER_AREA)        # ~ cómo lo ve una cámara: 100 px de lado
    corners, ids, _ = det.detectMarkers(cv2.copyMakeBorder(small, 40, 40, 40, 40, cv2.BORDER_CONSTANT, value=200))
    print("detección de prueba (100 px):", None if ids is None else ids.ravel().tolist())
except ImportError:
    print("sin OpenCV: solo SVG")
s = NEGRO / 6; T = NEGRO + 2 * BORDE
svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="%gmm" height="%gmm" viewBox="0 0 %g %g">' % (T, T, T, T),
       '<rect width="%g" height="%g" fill="#fff"/>' % (T, T)]
for r in range(6):
    for c in range(6):
        if P[r][c] == 0: svg.append('<rect x="%.4f" y="%.4f" width="%.4f" height="%.4f" fill="#000"/>' % (BORDE + c * s, BORDE + r * s, s + 0.01, s + 0.01))
svg.append('<text x="%g" y="%g" font-size="2.2" font-family="sans-serif" fill="#999">ArUco DICT_4X4_50 · ID 48 · Bicho · 80 mm · arriba = frente</text>' % (BORDE, T - 3))
svg.append('</svg>')
open(os.path.join(OUT, "aruco-48-80mm.svg"), "w").write("\n".join(svg))
print("OK", OUT)
