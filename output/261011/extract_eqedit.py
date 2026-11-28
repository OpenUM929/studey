# HWP 수식(EQEDIT) 스크립트 원문 순서 추출 (261011): python output/261011/extract_eqedit.py <src.hwp> <out.json>
# BodyText/SectionN(배포용이면 ViewText/SectionN — 암호화되어 있으면 실패를 보고) 레코드에서 HWPTAG_EQEDIT(=16+72) 의 스크립트 문자열만 뽑는다.
import json, struct, sys, zlib
import olefile

src, out = sys.argv[1], sys.argv[2]
ole = olefile.OleFileIO(src)
hdr = ole.openstream('FileHeader').read()
flags = struct.unpack('<I', hdr[36:40])[0]
compressed, distributed = bool(flags & 1), bool(flags & 4)
root = 'ViewText' if distributed else 'BodyText'
secs = sorted([e for e in ole.listdir() if e[0] == root], key=lambda e: int(e[1][7:]))


def undist(raw):
    # 배포용 문서: 첫 레코드 HWPTAG_DISTRIBUTE_DOC_DATA(256B) → MS C rand LCG로 복원한 키 16B → 나머지 AES-128 ECB 복호
    from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    h = struct.unpack('<I', raw[:4])[0]
    assert h & 0x3FF == 28 and (h >> 20) & 0xFFF == 256, 'no DISTRIBUTE_DOC_DATA'
    rec = bytearray(raw[4:260])
    seed = struct.unpack('<I', rec[:4])[0]
    state = seed
    def rnd():
        nonlocal state
        state = (state * 214013 + 2531011) & 0xFFFFFFFF
        return (state >> 16) & 0x7FFF
    buf = bytearray(256)
    i = 0
    while i < 256:
        val = rnd() & 0xFF
        cnt = (rnd() & 0x0F) + 1
        for _ in range(cnt):
            if i < 256:
                buf[i] = val
                i += 1
    dec = bytes(a ^ b for a, b in zip(rec, buf))
    off = (seed & 0x0F) + 4
    key = dec[off:off + 16]
    body = raw[260:]
    body = body[:len(body) - len(body) % 16]
    d = Cipher(algorithms.AES(key), modes.ECB()).decryptor()
    return d.update(body) + d.finalize()


eqs = []
for e in secs:
    data = ole.openstream(e).read()
    if distributed:
        data = undist(data)
    if compressed:
        data = zlib.decompress(data, -15)
    i = 0
    while i + 4 <= len(data):
        h = struct.unpack('<I', data[i:i + 4])[0]
        tag, size = h & 0x3FF, (h >> 20) & 0xFFF
        i += 4
        if size == 0xFFF:
            size = struct.unpack('<I', data[i:i + 4])[0]
            i += 4
        body = data[i:i + size]
        i += size
        if tag == 88 and len(body) >= 6:
            n = struct.unpack('<H', body[4:6])[0]
            eqs.append(body[6:6 + 2 * n].decode('utf-16-le', 'replace'))
json.dump(eqs, open(out, 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print(json.dumps(dict(src=src, sections=len(secs), equations=len(eqs)), ensure_ascii=False))
