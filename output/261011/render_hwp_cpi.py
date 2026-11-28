# HWP COM CreatePageImage → 무손실 PNG(pNN.png) 렌더 (261011, 261008 선례 재현: SaveAs(PDF) 실패 환경용).
# 사용: python output/261011/render_hwp_cpi.py <source.hwp> <out_dir> [--dpi 160]
# 결과 JSON(페이지 수·크기·sha256)을 stdout으로 낸다. 기존 pNN.png가 있으면 덮어쓰지 않고 멈춘다.
import argparse
import hashlib
import json
import pathlib
import tempfile

import pythoncom
import win32com.client
from PIL import Image


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('source', type=pathlib.Path)
    ap.add_argument('out_dir', type=pathlib.Path)
    ap.add_argument('--dpi', type=int, default=160)
    a = ap.parse_args()
    src = a.source.resolve()
    out = a.out_dir.resolve()
    out.mkdir(parents=True, exist_ok=True)
    if list(out.glob('p[0-9][0-9].png')):
        raise SystemExit('refuse: %s already has pNN.png' % out)
    pythoncom.CoInitialize()
    hwp = win32com.client.gencache.EnsureDispatch('HWPFrame.HwpObject')
    try:
        hwp.RegisterModule('FilePathCheckDLL', 'FilePathCheckerModuleExample')
        hwp.SetMessageBoxMode(0x00000001)
        try:
            hwp.XHwpWindows.Item(0).Visible = False
        except Exception:
            pass
        if not hwp.Open(str(src)):
            raise SystemExit('HWP Open failed: %s' % src)
        n = hwp.PageCount
        pages = []
        with tempfile.TemporaryDirectory() as tmp:
            for i in range(n):
                bmp = pathlib.Path(tmp) / ('p%02d.bmp' % (i + 1))
                if not hwp.CreatePageImage(str(bmp), i, a.dpi, 24, 'bmp'):
                    raise SystemExit('CreatePageImage failed at page %d' % (i + 1))
                png = out / ('p%02d.png' % (i + 1))
                with Image.open(bmp) as im:
                    im.save(png, 'PNG', optimize=True)
                    size = im.size
                pages.append({'path': png.as_posix(), 'size': size,
                              'sha256': hashlib.sha256(png.read_bytes()).hexdigest()})
    finally:
        try:
            hwp.Quit()
        except Exception:
            pass
        pythoncom.CoUninitialize()
    print(json.dumps({'source': str(src), 'page_count': n, 'dpi': a.dpi,
                      'tool': 'HWP CreatePageImage + Pillow PNG', 'pages': pages}, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
