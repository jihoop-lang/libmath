# libmath: Jihoop 복구 개발과 통합

현재 통합 후보는 [Jihoop 0.33.0의 고정 소스](https://github.com/jihoop-lang/jihoop/tree/bbb30e4bd93c099b958e2214d8534cecc19d0c50)를
사용합니다. 기본 소스는 `.jhp`이며, 기존 `.jhl` 수학 연구는 별도
[Jihoop Lambda](https://github.com/jihoop-lang/jihoop-lambda)로 검사합니다.
0.2.2 릴리스와 기존 태그·릴리스 파일은 변경하지 않았습니다.
[기본 패키지 안내](ORIGINAL.md)의 실행 및 가져오기 방법을 참고하세요.

## 이전 Jihoop 0.29 복구 실험

원래 복구 개발 브랜치는 기존 libmath의 수학 코드와 Lambda 이식 결과를 보존하면서,
명령형 시스템 코드와 큐비컬 증명을 한 `.jhp` 문법으로 작성하던
Jihoop 0.29 계열을 다시 사용할 수 있도록 검사하는 개발 후보입니다.
새 릴리스나 main의 롤백이 아닙니다.

### 이전 실험 재현

Linux에서 [v0.29.0 소스](https://github.com/jihoop-lang/jihoop/tree/1c7da88b01e88317ff0238e063b45fcc54102411)를
체크아웃하고 `./bootstrap/stage1`을 실행한 뒤, 같은 소스의 `out`을
PATH에 추가합니다. 이 저장소의 복구 브랜치에서 다음을 실행합니다.

```sh
jihoop --version
jihoop check --offline mod.jhp
jihoop run --offline examples/switches.jhp
jihoop run --offline examples/lamps.jhp
jihoop test --offline lamps
jihoop test --offline package
jihoop test --offline
```

`switches`는 `false true false`, `lamps`는 각 줄에 `5`, `6`, `5`를 출력합니다.
전등의 `cancelMask`, `combineMasks`, `leaveUnselected`는
64비트 XOR의 성질을 `bv_decide`로 검사합니다. 두 번째 반전 마스크를
바꾼 잘못된 정리는 반례와 함께 거부되어야 합니다. 오프라인 Git 패키지 소비자 검사도 동일한 `.jhp` 예제를 실행합니다.

## 연구 이력과 제한

- 기존 `.jihoop` (Aleph) 예제 파일은 삭제하지 않았습니다.
  복구 테스트는 동일한 전등 법칙의 `.jhp` 이식본을 사용합니다.
- Lambda의 `.jhl` 정의와 정리도 그대로 보존합니다. Lambda는
  [별도 저장소](https://github.com/jihoop-lang/jihoop-lambda)의 0.32 소스로 검사합니다.
- 이전 복구 브랜치용 CI는 정확한 v0.29.0 커밋을 고정합니다.
  통과 여부는 [Actions](https://github.com/jihoop-lang/libmath/actions/workflows/recovery.yml)에서
  확인할 수 있습니다. 문서 사이트, 모든 프로그래밍 언어 구현, 전체 수학 라이브러리의
  건전성이 이 검사 하나로 검증되는 것은 아닙니다.
- 직접 확인한 호환성 범위를 넓혀 가되, 기존 태그와 다른 브랜치의 기록을
  덮어쓰지 않습니다.
