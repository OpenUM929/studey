# 261011 카탈로그 append 도우미 — 기존 줄은 건드리지 않고 블록 끝·앵커 앞뒤에 줄을 삽입한다.
# 쓰기는 tools/textpatch.py read/write(개행·BOM 보존). 본문 문안은 호출 측이 승인된 갱신안에서 그대로 넘긴다.
import re
import sys
sys.path.insert(0, 'tools')
from textpatch import read, write, _check_mixed, PatchError


class Doc:
    def __init__(self, path):
        self.path = path
        lf, self.nl, self.bom, st = read(path)
        _check_mixed(path, st, self.nl, False)
        self.lines = lf.split('\n')
        self.before = len(self.lines)
        self.added = 0

    def _find(self, pred, start=0, what=''):
        hits = [i for i in range(start, len(self.lines)) if pred(self.lines[i])]
        if len(hits) != 1:
            raise PatchError('%s: %r matched %d lines' % (self.path, what, len(hits)))
        return hits[0]

    def block_end(self, heading_prefix, stop=r'^(#{1,3} |---\s*$)'):
        """heading_prefix로 시작하는 유일한 제목 줄의 블록 끝(뒤따르는 빈 줄 앞) 인덱스."""
        h = self._find(lambda l: l.startswith(heading_prefix), what=heading_prefix)
        j = h + 1
        while j < len(self.lines) and not re.match(stop, self.lines[j]):
            j += 1
        while j - 1 > h and self.lines[j - 1].strip() == '':
            j -= 1
        return j

    def append_block(self, heading_prefix, new_lines, stop=r'^(#{1,3} |---\s*$)'):
        j = self.block_end(heading_prefix, stop)
        self.lines[j:j] = new_lines
        self.added += len(new_lines)

    def insert_after_line(self, line_prefix, new_lines):
        i = self._find(lambda l: l.startswith(line_prefix), what=line_prefix)
        self.lines[i + 1:i + 1] = new_lines
        self.added += len(new_lines)

    def insert_before_line(self, line_prefix, new_lines):
        i = self._find(lambda l: l.startswith(line_prefix), what=line_prefix)
        self.lines[i:i] = new_lines
        self.added += len(new_lines)

    def save(self, original_lf_check=True):
        assert len(self.lines) == self.before + self.added
        write(self.path, '\n'.join(self.lines), self.nl, self.bom)
        return self.added
