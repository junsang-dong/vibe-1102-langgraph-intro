# LangChain + LangGraph 입문 프로젝트

LangChain과 LangGraph의 기본 개념을 확인하는 입문 프로젝트입니다.

## 📋 목표

### LangChain 테스트
- LangChain과 OpenAI 연동 정상 동작 확인
- 두 가지 체인 방식 테스트
  - **LLMChain**: 전통적인 프롬프트 템플릿 기반 체인
  - **LCEL 파이프라인**: LangChain Expression Language 방식

### LangGraph 데모
- **노드, 엣지, 조건 분기** 등 LangGraph 기본 작동 원리 시각화
- **실행 트레이스**: 콘솔 로그로 노드 전환 추적
- **Mermaid 다이어그램**: HTML로 그래프 구조 시각화
- **체크포인트**: 실행 상태 저장 및 재개 기능

## 📁 파일 구조

```
vibe-1102-langgraph-intro/
├── requirements.txt      # 의존성 패키지
├── .env.example         # API 키 템플릿
├── .env                 # 실제 API 키 (gitignore 필요)
├── test_langchain.py    # LangChain 테스트 스크립트
├── demo_graph.py        # 🆕 LangGraph 데모 (노드/엣지/분기)
├── graph_viz.py         # 🆕 Mermaid 시각화 생성기
├── viz.html            # 🆕 생성된 시각화 파일
└── README.md           # 이 문서
```

## 🚀 설치 및 실행 방법

### 1. 가상환경 생성 및 활성화 (선택사항)

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. 의존성 설치

```bash
pip install -r requirements.txt
```

### 3. 환경변수 파일 설정

```bash
# .env.example을 복사하여 .env 생성
cp .env.example .env

# .env 파일을 열어서 실제 OpenAI API 키 입력
# OPENAI_API_KEY=sk-your-actual-key-here
```

### 4. 테스트 실행

#### LangChain 테스트
```bash
python test_langchain.py
```

#### 🆕 LangGraph 데모
```bash
# 그래프 실행 (노드 전환 로그 확인)
python demo_graph.py

# 시각화 생성 (Mermaid 다이어그램)
python graph_viz.py

# 생성된 viz.html을 브라우저로 열기
open viz.html  # macOS
# start viz.html  # Windows
# xdg-open viz.html  # Linux
```

## 📦 의존성 패키지

- `langchain` - LangChain 프레임워크
- `langchain-openai` - OpenAI 모델 통합
- `langgraph` - 🆕 LangGraph 그래프 워크플로우
- `python-dotenv` - 환경변수 관리

## 🧪 테스트 내용

### Test A: LLMChain (전통 방식)

프롬프트 템플릿을 사용한 기본적인 체인 방식입니다.

```python
template = "You are a helpful assistant.\nIn one Korean sentence, explain what LangChain is for Python beginners."
prompt = PromptTemplate(template=template, input_variables=[])
chain = LLMChain(llm=llm, prompt=prompt)
resp = chain.invoke({})
```

⚠️ **참고**: `LLMChain`은 LangChain 0.1.17부터 deprecated되었으며, LCEL 파이프라인 방식을 권장합니다.

### Test B: LCEL 파이프라인 (최신 방식)

LangChain Expression Language를 사용한 최신 체인 방식입니다.

```python
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a concise assistant."),
    ("user", "Summarize the following in Korean in one sentence:\n\n{topic}")
])
chain = prompt | llm | StrOutputParser()
resp = chain.invoke({"topic": "LangChain과 LangGraph의 차이"})
```

## ✅ 실행 결과 예시

```
✅ OPENAI_API_KEY 발견
✅ langchain & langchain-openai 임포트 성공
✅ 모델 초기화 성공: gpt-4o-mini

▶ Test A: LLMChain 실행...
✅ LLMChain 응답:
LangChain은 파이썬에서 자연어 처리 모델을 쉽게 연결하고 활용할 수 있도록 도와주는 라이브러리입니다.

▶ Test B: LCEL 파이프라인 실행...
✅ LCEL 응답:
LangChain은 언어 모델을 활용한 애플리케이션 개발을 위한 프레임워크인 반면, LangGraph는 언어 모델과 데이터 간의 관계를 시각적으로 표현하는 도구입니다.

🎉 모든 테스트 통과: LangChain이 정상 작동합니다.
```

## 🔧 트러블슈팅

### API 키 오류

```
❌ OPENAI_API_KEY가 설정되지 않았어요.
```

**해결**: `.env` 파일에 유효한 OpenAI API 키를 입력했는지 확인하세요.

### 모듈 임포트 오류

```
ModuleNotFoundError: No module named 'langchain_openai'
```

**해결**: `pip install -r requirements.txt`로 의존성을 설치했는지 확인하세요.

### OpenAI 인증 오류

```
AuthenticationError: Incorrect API key provided
```

**해결**: API 키가 유효한지, 조직/프로젝트 제한이 없는지 확인하세요.

### SSL 경고

```
NotOpenSSLWarning: urllib3 v2 only supports OpenSSL 1.1.1+
```

**참고**: macOS의 LibreSSL과 관련된 경고로, 기능에는 영향이 없습니다.

---

## 🔄 LangGraph 데모 상세 가이드

### 📊 데모 구조

LangGraph는 **State Graph** 기반의 워크플로우 프레임워크입니다.

#### 핵심 개념

1. **State (상태)**
   - 그래프를 통해 전달되는 데이터 구조 (TypedDict)
   - 예: `query`, `need_search`, `docs`, `answer`

2. **Node (노드)**
   - 상태를 변환하는 함수
   - `analyze`: 질의 분석
   - `search_docs`: 문서 검색
   - `draft_answer`: 답변 생성

3. **Edge (엣지)**
   - 노드 간 연결
   - **고정 엣지**: `search_docs → draft_answer`
   - **조건부 엣지**: `analyze → (search_docs or draft_answer)`

4. **Checkpoint (체크포인트)**
   - 실행 상태를 메모리에 저장 (MemorySaver)
   - thread_id로 실행 이력 관리

### 🎯 실행 예시

#### 1. 검색이 필요한 경우 ("battery" 키워드 포함)
```
[ENTER] analyze
  📝 query='Find IPC codes for lithium-ion battery'
  🔍 need_search=True
[EXIT ] analyze
  ↪️  조건 분기: search_docs로 이동

[ENTER] search_docs
  📚 fetched docs: ['Document 1...', 'Document 2...']
[EXIT ] search_docs

[ENTER] draft_answer
  ✨ answer: 📄 검색 결과 기반 답변: → 2개 문서 참조...
[EXIT ] draft_answer
[END  ] ✅ 실행 완료
```

#### 2. 검색이 불필요한 경우
```
[ENTER] analyze
  📝 query='Say hello'
  🔍 need_search=False
[EXIT ] analyze
  ↪️  조건 분기: draft_answer로 바로 이동

[ENTER] draft_answer
  ✨ answer: 💬 간단한 답변: 검색 없이 직접 응답합니다.
[EXIT ] draft_answer
[END  ] ✅ 실행 완료
```

### 🎨 시각화 (Mermaid 다이어그램)

`python graph_viz.py` 실행 시 생성되는 `viz.html`에는:

- **flowchart 다이어그램**: 노드와 엣지의 관계를 시각적으로 표현
- **색상 구분**: 각 노드 타입별로 다른 색상
- **조건 분기 표시**: `need_search=True/False`에 따른 경로
- **인터랙티브**: 브라우저에서 확대/축소 가능

### 💡 확장 가능성

현재 데모는 **LLM 호출 없이** 작동하여 API 키가 필요 없습니다.  
실제 LLM을 붙이고 싶다면:

1. `.env` 파일에 `OPENAI_API_KEY` 설정
2. `draft_answer` 노드에서 ChatOpenAI 호출 추가
3. 문서 검색을 Vector Store나 실제 API로 대체

### 🔧 체크포인트 활용

```python
# 특정 thread_id로 실행
config = {"configurable": {"thread_id": "test-1"}}
result = app.invoke({"query": "..."}, config=config)

# MemorySaver는 메모리에만 저장 (세션 종료 시 삭제)
# 영구 저장이 필요하면:
# pip install langgraph-checkpoint-sqlite
# from langgraph.checkpoint.sqlite import SqliteSaver
# checkpointer = SqliteSaver.from_conn_string("checkpoints.db")
```

---

## 🔄 다음 단계

이 프로젝트를 완료하면 다음 기능들을 확장할 수 있습니다:

- **RAG (Retrieval-Augmented Generation)**: Vector Store 연동으로 실제 문서 검색
- **에이전트 (Agents)**: 도구를 사용하는 자율 에이전트 (LangGraph + Tools)
- **멀티 에이전트**: 여러 에이전트가 협력하는 복잡한 워크플로우
- **Human-in-the-Loop**: 사용자 개입이 필요한 단계 추가
- **스트리밍**: 실시간으로 노드 실행 결과 스트리밍

## ⚙️ 환경 설정

### 모델 변경

`.env` 파일에서 사용할 모델을 변경할 수 있습니다:

```env
OPENAI_MODEL=gpt-4o-mini  # 기본값 (빠르고 저렴)
# OPENAI_MODEL=gpt-4o      # 더 강력한 모델
# OPENAI_MODEL=gpt-3.5-turbo  # 구버전
```

### Temperature 조정

`test_langchain.py`의 모델 초기화 부분에서 temperature를 조정할 수 있습니다:

```python
llm = ChatOpenAI(model=MODEL, temperature=0.2)  # 0.0 ~ 2.0
```

- `0.0`: 결정적, 일관된 응답
- `1.0`: 균형잡힌 창의성
- `2.0`: 매우 창의적, 다양한 응답

## 📝 라이선스

이 프로젝트는 학습 목적으로 자유롭게 사용할 수 있습니다.

## 🙋 문의

LangChain 관련 문의사항은 [LangChain 공식 문서](https://python.langchain.com/)를 참고하세요.

