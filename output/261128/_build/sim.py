"""교과서 방식·수업 코드 방식 정렬/탐색 시뮬레이터 (문항 검산용)."""


def bubble_tb(a):
    """교과서 p.104: n-1회차 모두 수행(조기 종료 없음). (결과, 비교, 교환, 회차별 상태)"""
    a = list(a); n = len(a); c = s = 0; passes = []
    for i in range(n - 1):
        for j in range(n - 1 - i):
            c += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]; s += 1
        passes.append(list(a))
    return a, c, s, passes


def selection_tb(a, desc=False):
    """교과서 p.105: 정렬 안 된 부분의 최솟값(최댓값)을 첫 자리와 교환. 교환=자리가 실제로 바뀐 경우."""
    a = list(a); n = len(a); c = s = 0; passes = []
    for i in range(n - 1):
        m = i
        for j in range(i + 1, n):
            c += 1
            if (a[j] > a[m]) if desc else (a[j] < a[m]):
                m = j
        if m != i:
            a[i], a[m] = a[m], a[i]; s += 1
        passes.append(list(a))
    return a, c, s, passes


def insertion_tb(a):
    """교과서 p.106: 정렬된 부분을 앞에서부터 비교, 처음으로 key보다 큰 값 앞에 삽입.
    비교=비교 연산 수, 이동=뒤로 밀린 데이터 수(교과서는 '교환'으로 셈)."""
    a = list(a); c = mv = 0; passes = []
    for i in range(1, len(a)):
        key = a[i]; pos = i
        for j in range(i):
            c += 1
            if a[j] > key:
                pos = j; break
        mv += i - pos
        a = a[:pos] + [key] + a[pos:i] + a[i + 1:]
        passes.append(list(a))
    return a, c, mv, passes


def insertion_code(a):
    """수업 코드: 뒤에서 앞으로 data[j] > key 비교(j>=0일 때만 평가). (결과, 비교, 이동)"""
    a = list(a); c = mv = 0; passes = []
    for i in range(1, len(a)):
        key = a[i]; j = i - 1
        while j >= 0:
            c += 1
            if a[j] > key:
                a[j + 1] = a[j]; mv += 1; j -= 1
            else:
                break
        a[j + 1] = key
        passes.append(list(a))
    return a, c, mv, passes


def seq_search(a, key):
    for i, v in enumerate(a):
        if v == key:
            return i, i + 1
    return -1, len(a)


def bin_search(a, key):
    """중간 = (시작+끝)//2, 중간값 확인 1번 = 비교 1번. (인덱스, 비교 횟수, 확인한 중간값 목록)"""
    lo, hi, c, mids = 0, len(a) - 1, 0, []
    while lo <= hi:
        m = (lo + hi) // 2; c += 1; mids.append(a[m])
        if a[m] == key:
            return m, c, mids
        if a[m] < key:
            lo = m + 1
        else:
            hi = m - 1
    return -1, c, mids


if __name__ == "__main__":
    d = [19, 80, 77, 11, 54]
    print(bubble_tb(d)[1:3], selection_tb(d)[1:3], insertion_tb(d)[1:3])
    t = [1, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]
    print(seq_search(t, 5), seq_search(t, 29), bin_search(t, 5)[:2], bin_search(t, 29)[:2])
