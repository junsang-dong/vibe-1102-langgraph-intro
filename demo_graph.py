"""
LangGraph 최소 데모 - 노드, 조건 분기, 체크포인트, 실행 트레이스
=================================================================

핵심 개념:
- State: 그래프를 통해 전달되는 데이터 (TypedDict)
- Node: 상태를 변환하는 함수
- Edge: 노드 간 연결 (고정 또는 조건부)
- Conditional Edge: 상태 값에 따라 다음 노드를 선택
- Checkpoint: 실행 상태를 저장하여 재실행/재개 가능
"""

from typing import TypedDict, Literal
from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver


# ============================================================
# State 정의: 그래프를 통해 흐르는 데이터 구조
# ============================================================
class MyState(TypedDict):
    query: str           # 사용자 질의
    need_search: bool    # 검색이 필요한지 여부
    docs: list[str]      # 검색된 문서들
    answer: str          # 최종 답변


# ============================================================
# 노드 1: analyze - 질의 분석 및 검색 필요 여부 판단
# ============================================================
def analyze(state: MyState) -> MyState:
    """질의를 분석하여 검색이 필요한지 판단"""
    print("\n" + "="*60)
    print("[ENTER] analyze")
    print("="*60)
    
    query = state.get("query", "")
    # "battery" 키워드가 있으면 검색 필요
    need_search = "battery" in query.lower()
    
    print(f"  📝 query='{query}'")
    print(f"  🔍 need_search={need_search}")
    
    print("[EXIT ] analyze")
    
    return {
        **state,
        "need_search": need_search
    }


# ============================================================
# 노드 2: search_docs - 문서 검색 (모의 구현)
# ============================================================
def search_docs(state: MyState) -> MyState:
    """문서 검색 수행 (실제로는 DB나 API 호출)"""
    print("\n" + "="*60)
    print("[ENTER] search_docs")
    print("="*60)
    
    # 모의 검색 결과
    docs = [
        "Document 1: Lithium-ion battery classification IPC H01M",
        "Document 2: Battery technology patents under IPC codes"
    ]
    
    print(f"  📚 fetched docs: {docs}")
    
    print("[EXIT ] search_docs")
    
    return {
        **state,
        "docs": docs
    }


# ============================================================
# 노드 3: draft_answer - 최종 답변 생성
# ============================================================
def draft_answer(state: MyState) -> MyState:
    """검색 결과를 기반으로 답변 생성"""
    print("\n" + "="*60)
    print("[ENTER] draft_answer")
    print("="*60)
    
    docs = state.get("docs", [])
    
    if docs:
        # 문서가 있는 경우
        answer = f"📄 검색 결과 기반 답변:\n  → {len(docs)}개 문서 참조: {', '.join(docs[:2])}"
    else:
        # 문서가 없는 경우 (검색 안 함)
        answer = "💬 간단한 답변: 검색 없이 직접 응답합니다."
    
    print(f"  ✨ answer: {answer}")
    
    print("[EXIT ] draft_answer")
    
    return {
        **state,
        "answer": answer
    }


# ============================================================
# 조건부 라우팅: analyze 후 다음 노드 결정
# ============================================================
def route_after_analyze(state: MyState) -> Literal["search_docs", "draft_answer"]:
    """
    analyze 노드 후 어디로 갈지 결정
    - need_search=True → search_docs
    - need_search=False → draft_answer (바로 답변)
    """
    if state.get("need_search", False):
        print("  ↪️  조건 분기: search_docs로 이동")
        return "search_docs"
    else:
        print("  ↪️  조건 분기: draft_answer로 바로 이동")
        return "draft_answer"


# ============================================================
# 그래프 구성
# ============================================================
def create_graph():
    """LangGraph 생성 및 노드/엣지 구성"""
    
    # 1) StateGraph 초기화
    workflow = StateGraph(MyState)
    
    # 2) 노드 추가
    workflow.add_node("analyze", analyze)
    workflow.add_node("search_docs", search_docs)
    workflow.add_node("draft_answer", draft_answer)
    
    # 3) 엔트리 포인트 설정
    workflow.set_entry_point("analyze")
    
    # 4) 조건부 엣지: analyze → (search_docs or draft_answer)
    workflow.add_conditional_edges(
        "analyze",
        route_after_analyze,
        {
            "search_docs": "search_docs",
            "draft_answer": "draft_answer"
        }
    )
    
    # 5) 고정 엣지
    workflow.add_edge("search_docs", "draft_answer")
    workflow.add_edge("draft_answer", END)
    
    # 6) 체크포인터 설정 (메모리 기반)
    # → 실행 상태를 메모리에 저장 (세션 종료 시 삭제됨)
    # 💡 영구 저장이 필요하면 langgraph-checkpoint-sqlite 패키지 설치 필요
    checkpointer = MemorySaver()
    
    # 7) 그래프 컴파일
    app = workflow.compile(checkpointer=checkpointer)
    
    return app


# ============================================================
# 메인 실행
# ============================================================
if __name__ == "__main__":
    print("\n" + "🚀 "*20)
    print("LangGraph 데모 시작: 노드 전환 추적 & 조건 분기 확인")
    print("🚀 "*20)
    
    app = create_graph()
    
    # ========================================
    # 테스트 1: battery 키워드 포함 → 검색 필요
    # ========================================
    print("\n\n" + "🔵 "*20)
    print("테스트 1: 'battery' 키워드 포함 → 검색 경로")
    print("🔵 "*20)
    
    config1 = {"configurable": {"thread_id": "test-1"}}
    result1 = app.invoke(
        {"query": "Find IPC codes for lithium-ion battery"},
        config=config1
    )
    
    print("\n" + "="*60)
    print("[END  ] ✅ 실행 완료")
    print("="*60)
    print(f"최종 상태: {result1}")
    
    # ========================================
    # 테스트 2: 일반 질의 → 검색 불필요
    # ========================================
    print("\n\n" + "🟢 "*20)
    print("테스트 2: 일반 질의 → 검색 없이 직접 답변")
    print("🟢 "*20)
    
    config2 = {"configurable": {"thread_id": "test-2"}}
    result2 = app.invoke(
        {"query": "Say hello"},
        config=config2
    )
    
    print("\n" + "="*60)
    print("[END  ] ✅ 실행 완료")
    print("="*60)
    print(f"최종 상태: {result2}")
    
    print("\n\n" + "🎉 "*20)
    print("데모 종료: 메모리 체크포인터 사용 (세션 종료 시 삭제됨)")
    print("💡 tip: 영구 저장이 필요하면 'langgraph-checkpoint-sqlite' 패키지 설치 후")
    print("        SqliteSaver를 사용하세요.")
    print("🎉 "*20 + "\n")

