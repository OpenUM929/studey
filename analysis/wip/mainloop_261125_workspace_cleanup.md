---
actor: main-loop
author: 메인 루프
task: workspace_cleanup
target: repository file placement, disposable artifacts, relocated asset paths
status: done
updated: 2026-11-25
model_mode: user-authorized-file-maintenance
executor: Codex/OMX = gpt-6.1-sol
---

# 사용자 요청에 따른 파일 정리

## 계획 및 보존 기준

1. 현재 파일·참조·기존 검사 결과를 측정한다.
2. 루트의 근거 보고서 3개는 내용 보존하여 표준 위치로 이동하고 상대 링크를 보정한다.
3. 완료 자료 이미지는 사용자 지정 수집 폴더에만 실물을 유지한다. corpus/_images의 기존 경로는 디렉터리 연결로 복구한다. 복사본은 만들지 않는다.
4. 9월의 오래된 OMX 복구 로그·상태 백업과 재생성 가능한 Python 캐시만 삭제한다. 현재 런타임 상태·WIP·원장·판정·원천·bindata .tmp는 보존한다.
5. README의 현위치 안내와 이동 이력을 갱신한다. 보호 자와 판정 기준·유형 내용·실행 코드는 변경하지 않는다.
6. 자료 SHA256, 연결 대상, 보고서 참조, 기존 검사 전후를 확인한다. 미통과 게이트를 통과로 표시하지 않는다.

## 범위 밖

과거 기록의 모델 표현·판정·미결 과제, 다른 작성자의 변경, 신규 원천 ZIP, 사용자 데이터와 의미 있는 진단 로그는 임의 삭제하지 않는다. 시스템 전역 설정·공유 스킬은 변경하지 않는다.

NEXT: 파일 정리 완료. 보호 자·퇴역 adapter 검사·고정 맹목 입력의 잔여 9건은 analysis/rev/261125_01_workspace_cleanup.md 참조. 정리한 원천과 이미지를 재복사하지 않는다.
