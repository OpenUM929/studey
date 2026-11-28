# 원천·기존 OCR 직접 확인 — 261008
작성: 메인 루프(Codex/OMX = gpt-6-astra). 원천 읽기·대조, 정제 및 독립 감사 아님.

## 사회2026-1M
- 원본 PDF를 PyMuPDF로 직접 열었다. 8쪽, 모든 쪽 text_chars=0. OCR 텍스트 레이어가 없고 각 쪽에2150×3035 이미지1장이 있다.
- PDF 내장 JPEG를 렌더링 없이 직접 추출해 scratch `output/261008/source_check/social_raw_p02.jpeg`를 실제 열람했다. 기존 native p02_L 및 p04_R도 실제 열람했다.
- 2번은 원본 JPEG 자체에서 발문 도중 파일 경계에 도달한다. 4번도 같은 원본 이미지의 경계에서 잘린다. 기존 p04_R의12번 역시 자료·선지에 도달하기 전에 끝난다. 적어도 확인한 결손은 OCR 누락이 아니라 원본 이미지 결손이다.
- 따라서 OCR을 다시 돌려 없어진 문면을 복원할 수 있다고 주장하지 않는다. 이번에11문항 모두를 새로 시각 검증한 것은 아니다. 나머지 미발견 목록은 기존 전수 판독 기록을 유지한다.

## 과학2024-1M — 원본 없음과 구별
- 원본 HWP의 OLE 스트림을 직접 열었다. PrvText에서 인쇄 선언 `총7쪽, 선택형24문항, 서답형4문항` 및 첫 문항·선지 텍스트를 확인했다. 기존 전사 header와 선언 수가 일치한다. 총점은 이번 확인에서 확정하지 않았다.
- HWP BinData35개를 읽어 압축 해제한 bytes와 기존 corpus bindata35개를 전수 비교:35/35일치. 첫 BMP 하나는 실제로 속도–시간 그래프이며 빈 파일이 아니다.
- flags=5(압축+배포용). BodyText/Section0은331bytes, ViewText/Section0은1972bytes, Section1은47492bytes. 일반 BodyText만 읽으면 본문 전체를 읽은 것이 아니다. PrvText 역시 미리보기 일부이므로 전 문항 충실도 근거로 쓰지 않는다.
- **원문이 없거나 전부 OCR 불능인 자료가 아니다.** 기존 HWP 변환 전사와 원본 삽입 그림이 있다. 현재 부족한 것은 전체 지면·수식·그림 배치의 대조 증거와 intake PASS다. pNN0을 원천 내용 부재로 확대 해석하지 않는다.

## 결과·경계
신규 유형 배정0. corpus/meta/원장 변경0. 원본 재확인으로 과학 선언28 및 삽입그림 원본일치를 추가 확인했으나 전체 정합성 PASS를 부여하지 않는다. 사회는 잘리지 않은 원본, 과학은 기존 HWP의 지면 보완이 필요하다. 기존 분류는 보존한다.
명령: Python fitz PDF page/get_text/get_images/extract_image; olefile PrvText/FileHeader/BinData/ViewText 읽기; zlib decompress 및 bytes 비교. 모두 exit0. 이미지 실제 열람 경로는 위에 명시.
