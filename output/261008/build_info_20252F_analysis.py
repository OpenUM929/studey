from pathlib import Path
import json
b=Path('output/261008');u='EX-info-20252F';src=json.loads((b/'source_check/info_20252F/refinement_evidence.json').read_text(encoding='utf8'))
DATA='''
IN-19|두인수add 함수·호출|인수전달과반환값 계산|a3,b4→return7→print7(⑤)|정의만보고호출인수누락|단순산술보다호출-반환이핵심
NEW-반복중단제어|리스트순회·홀수break·루프밖print|최초중단시점 변수값 추적|2,4,6,8통과→9에서break→i9출력⑤|마지막원소10까지진행|종료조건과출력위치결합
NEW-순차탐색|탐색설명5개|알고리즘 정의 식별|앞에서하나씩검색②;정렬필수아님|이진탐색의정렬전제혼입|정의형과실행형6을동일알고리즘에통합
NEW-반복중단제어|range1~5·4에서break·본문print|중단직전 출력열 작성|1,2,3출력,4는print도달전break→③|중단원소4도출력|선택2의루프밖출력과대조되는축
IN-12|리스트길이기능·함수이름선택|len 식별|원소개수반환len→①|chr/ord형변환함수와혼동|기존함수기능식별;실행문len()자체는인수필요
NEW-순차탐색|target7을인덱스순회검색|일치위치출력 추적|0부터검색,arr[3]=7→3출력④|검색값7과인덱스3혼동|정의형3에코드실행하위형추가
NEW-치환암호정의|암호화설명5개|치환과압축/삭제 구별|문자나기호를다른문자기호로교체⑤|압축과암호화혼동|IN-17보안요소식별과요구행동다름
IN-21|홀짝에따라인자감소가다른재귀2회호출|호출경로별 누적후합산|17→8→6→4→2→0=37;15→7→3→1=26;합63④|최초홀짝가지를끝까지고정|분기별감소규칙전환의숨은하위구조
IN-08|while i<7·먼저증가·3배수continue|종료값과누적누락 추적|1,2,4,5,7합19④;continue때도i갱신됨|continue를break로;7미포함|조건검사시점+중간건너뜀 확장
IN-20|전역x7·지역x3·returnx+2|지역/전역바인딩 구별|지역3으로반환5,전역7유지;출력5③|함수안대입이전역을덮음|기존지역변수유효범위의기출확인
NEW-딕셔너리상태연산|정수키딕셔너리조회+30|키/값대응 추적|키14의값15+30=45②|숫자키를인덱스로해석|IN-09리스트인덱스와별도자료구조
NEW-전치암호순열|문자열·1기반키배열·누적함수|키순서대로문자재배열|5,1,3,2,4→e,m,u,o,s→emuos①|키를암호문목적위치로역적용|IN-14인덱싱보조,순열의방향이핵심
IN-21|n-1선형재귀·기저1|되돌아오며합 누적|f3=3+2+1=6③|기저값1누락|선택8분기형과달리단일감소형
IN-20|global x·return후쌍출력|전역갱신과반환동기화|x3→5,b5→5 5④|반환만5고전역3으로유지|함수부작용과반환값동시관측
NEW-딕셔너리상태연산|문자열키·values·sum|값뷰의합 계산|3+5+2=10⑤|키문자열abc를합으로|딕셔너리조회에서전체값집계로변형
NEW-정렬교환횟수|버블정렬·if내count|실제인접교환 횟수 계산|첫패스3회,둘째1회,이후0→4③|비교횟수·패스수와교환수혼동|알고리즘상태변화사건을계수
IN-20|global v갱신+인수n+호출뒤v|표현식평가순서와부작용 추적|v12,n17,return17후v12조회→29④|오른쪽v를호출전10으로계산|같은식내호출전후시점분리
IN-06|for·3배수continue·5배수2배누적|분기별가중합 계산|전체55-3-6-9+5+10=52③|continue다음elif도실행한다고생각|조건부누적에건너뜀과배가중치결합
NEW-딕셔너리상태연산|기존키바나나에재대입|원소값갱신후조회|5를7로교체→7|같은키가추가되어두개존재|키유일성에따른대입형
IN-21|기저2·(n+1)곱재귀|기저와곱인자 포함계산|5×4×3×2×2=240|일반팩토리얼4!=24로대체|기저값과곱범위를동시에변경
NEW-딕셔너리상태연산|update·pop·별도변수누적|구조변경과반환값 이중추적|추가후키3의값4를꺼내삭제,c7;남은합24+7=31|pop은삭제만/반환만한다고판단|객체상태와반환값을분리하는하위구조
IN-21|피보나치이중재귀·n<=1|두기저·중복호출 결과 합성|f0=0,f1=1→1,2,3,5,8,13→f7=13|선형재귀로한가지호출만더함|단일호출/이중호출관측축추가
IN-07|이중for·i+j==3에서break|안쪽루프만잘리는누적 계산|i0:0+1+2=3;i1:10+11=21;i2:20;합44|break로바깥도종료;else를for-else로|내부중단이만드는비직사각순회영역
IN-19|함수명s와지역누적변수s|호출후지역상태와반환 추적|함수진입후지역s0→1+2+3+4+5=15|함수명과변수명같으면정의오류라고판단|이름재사용은합법;반복누적반환형
NEW-정렬교환횟수|선택정렬·최솟값위치·조건교환|실제서로다른자리교환만 계수|패스별교환1,1,1,1,0→4|매패스반드시교환으로5|버블의인접교환과선택의패스당교환대조
'''.strip().splitlines()
assert len(DATA)==25
rows=[]
for r,l in zip(src['items'],DATA):
 t,g,a,sol,tr,th=l.split('|');rows.append(dict(**r,type=t,given=g,action=a,solution=sol,trap=tr,thought=th,status='candidate' if t.startswith('NEW') else 'assigned',tier='▲ blocked — 승인 기준 미완',page_path=f"corpus/_images/{u}/{r['page']}"))
(b/'261008_info_20252F_assignments.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf8')
s='''---
class: proposal
author: 메인 루프
executor: Codex/OMX = gpt-6-astra
independence: author-selfcheck
unit: EX-info-20252F
scope: full — 25 items
---
# 정보 2025-2 기말 문항별 유형 분석
## 0. 원본·산출 대조
표지선택18+단답7=25,배점70+30=100,원본4면=표지1+본문3. 코드22문항은실제Python실행,나머지3문항은개념선택. 정합성보고서 `analysis/refine/261008_EX-info-20252F_intake_audit.md`. 커버리지검증 `verify_info_20252F.py` 및 `261008_info_20252F_gate.json`.
기존유형13문항·신규설명후보12문항(6묶음). 확정Tier·독립감사미실행. 학교키사후대조는맹목풀이가아니다.
## 1. 문항별 해부
| ID·배점 | 근거 | 주어진 것 | 요구행동 | 풀이골격 | 함정 | 유형·배정근거 |
|---|---|---|---|---|---|---|
'''
for r in rows:s+=f"| {r['id']} ({r['score']:g}) | corpus/{u}/transcript.md L{r['lines'][0]}–{r['lines'][1]}; {r['page_path']} | {r['given']} | {r['action']} | {r['solution']} | {r['trap']} | {r['type']}: {r['thought']} |\n"
s+=(b/'info_20252F_synthesis.md').read_text(encoding='utf8');(b/'261008_13_type_analysis_EX-info-20252F.md').write_text(s,encoding='utf8')
