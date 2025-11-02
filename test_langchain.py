import os
import sys
from dotenv import load_dotenv

# --- 0) 환경 로드 & 기본 점검 ---
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    print("❌ OPENAI_API_KEY가 설정되지 않았어요. .env 파일을 만들거나 환경변수로 설정하세요.")
    sys.exit(1)

print("✅ OPENAI_API_KEY 발견")

# --- 1) LangChain / OpenAI 모듈 임포트 ---
try:
    from langchain_openai import ChatOpenAI
    from langchain.prompts import PromptTemplate
    from langchain.chains import LLMChain
    print("✅ langchain & langchain-openai 임포트 성공")
except Exception as e:
    print("❌ LangChain 임포트 실패:", e)
    sys.exit(1)

# --- 2) 모델 준비 ---
MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
try:
    llm = ChatOpenAI(model=MODEL, temperature=0.2)
    print(f"✅ 모델 초기화 성공: {MODEL}")
except Exception as e:
    print("❌ 모델 초기화 실패:", e)
    sys.exit(1)

# --- 3) Test A: LLMChain (프롬프트 템플릿 기반) ---
try:
    template = (
        "You are a helpful assistant.\n"
        "In one Korean sentence, explain what LangChain is for Python beginners."
    )
    prompt = PromptTemplate(template=template, input_variables=[])
    chain = LLMChain(llm=llm, prompt=prompt)

    print("\n▶ Test A: LLMChain 실행...")
    resp_a = chain.invoke({})
    print("✅ LLMChain 응답:")
    print(resp_a['text'].strip())
except Exception as e:
    print("❌ LLMChain 실행 실패:", e)
    sys.exit(1)

# --- 4) Test B: LCEL 파이프라인 (.invoke) ---
try:
    # LCEL 스타일: 프롬프트 → 모델 → 출력텍스트
    from langchain.prompts import ChatPromptTemplate
    from langchain.schema.output_parser import StrOutputParser

    prompt_b = ChatPromptTemplate.from_messages([
        ("system", "You are a concise assistant."),
        ("user", "Summarize the following in Korean in one sentence:\n\n{topic}")
    ])
    chain_b = prompt_b | llm | StrOutputParser()

    print("\n▶ Test B: LCEL 파이프라인 실행...")
    resp_b = chain_b.invoke({"topic": "LangChain과 LangGraph의 차이"})
    print("✅ LCEL 응답:")
    print(resp_b.strip())
except Exception as e:
    print("❌ LCEL 파이프라인 실행 실패:", e)
    sys.exit(1)

print("\n🎉 모든 테스트 통과: LangChain이 정상 작동합니다.")

