# 영상 속 형 보정 준비 순서 (12/29 눈 영상 IMG_1373·1374)
`BEAUTY` = 작업 폴더(모델·결과가 들어감), `CLIPS` = 받은 영상이 있는 폴더
1. `prep.py raw|matte|fuse|face 73|74` — 장면 꺼내기 → 사람 대충 떼기 → 앞뒤 장면 겹쳐 화질 살리기 → 얼굴·머리 자리
2. `cam.py 73|74` — 손 떨림(배경 움직임) 재기
3. `sam.py 73|74 시작 끝 간격` — 형 모양을 또렷하게 따기
4. `sr.py shots 0/1` — 옷·머리 화질 살리기(얼굴·손은 원래 장면 그대로)
5. `../me.py <폴더>` — 장면 뽑기(보정은 `../look.py`) → 6. `../build.py` — 자막·눈 기계·소리 얹기
모델(저장소에 없음, `BEAUTY/models/`): RVM `rvm.onnx`, SAM2.1-tiny(ONNX), mediapipe pose·face·multiclass, Real-ESRGAN `sr.onnx`
