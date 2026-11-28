"""코드 출력 문항 작성 도우미."""


def C(id, tier, code, ch=None, ans=None, exp="", src="", tid="", q=None, **kw):
    """ch가 있으면 선택형(ans=번호), 없으면 단답형(ans=출력 문자열)."""
    d = dict(id=id, tier=tier, code=code, exp=exp, src=src, tid=tid, run=True)
    if ch:
        d.update(form="선택", q=q or "파이썬 코드의 출력 결과로 가장 적절한 것은?", ch=ch, ans=ans)
    else:
        d.update(form="단답", q=q or "파이썬 코드의 출력 결과를 쓰시오.", ans=ans)
    d.update(kw)
    return d
