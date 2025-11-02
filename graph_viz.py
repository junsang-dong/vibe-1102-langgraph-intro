"""
LangGraph 시각화 - Mermaid 다이어그램 생성
==========================================

demo_graph.py의 그래프 구조를 Mermaid flowchart로 시각화하여
viz.html 파일로 저장합니다.

실행: python graph_viz.py
결과: viz.html (브라우저로 열어서 확인)
"""


def generate_mermaid_diagram() -> str:
    """
    LangGraph 구조를 Mermaid flowchart 문법으로 표현
    
    노드:
    - analyze: 질의 분석
    - search_docs: 문서 검색
    - draft_answer: 답변 생성
    - END: 종료
    
    엣지:
    - 조건부: analyze → search_docs (need_search=True)
    - 조건부: analyze → draft_answer (need_search=False)
    - 고정: search_docs → draft_answer
    - 고정: draft_answer → END
    """
    
    mermaid_code = """
flowchart TD
    START([시작]) --> A
    A[analyze<br/>질의 분석] -->|need_search=True| B[search_docs<br/>문서 검색]
    A -->|need_search=False| C[draft_answer<br/>답변 생성]
    B --> C
    C --> D([END])
    
    style A fill:#e1f5ff,stroke:#01579b,stroke-width:2px
    style B fill:#fff9c4,stroke:#f57f17,stroke-width:2px
    style C fill:#c8e6c9,stroke:#2e7d32,stroke-width:2px
    style D fill:#ffccbc,stroke:#d84315,stroke-width:2px
    style START fill:#f3e5f5,stroke:#4a148c,stroke-width:2px
"""
    
    return mermaid_code.strip()


def create_html_with_mermaid(mermaid_code: str, output_path: str = "viz.html"):
    """
    Mermaid 다이어그램을 포함한 HTML 파일 생성
    
    CDN을 통해 Mermaid 라이브러리를 로드하므로
    추가 설치 없이 브라우저에서 바로 렌더링됩니다.
    """
    
    html_content = f"""<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>LangGraph 시각화 - Mermaid</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            max-width: 1200px;
            margin: 0 auto;
            padding: 40px 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        .container {{
            background: white;
            border-radius: 12px;
            padding: 40px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
        }}
        h1 {{
            color: #333;
            text-align: center;
            margin-bottom: 10px;
            font-size: 2.5em;
        }}
        .subtitle {{
            text-align: center;
            color: #666;
            margin-bottom: 40px;
            font-size: 1.1em;
        }}
        .diagram-wrapper {{
            background: #f8f9fa;
            border-radius: 8px;
            padding: 30px;
            margin: 30px 0;
            border: 2px solid #e0e0e0;
        }}
        .info-box {{
            background: #e3f2fd;
            border-left: 4px solid #2196f3;
            padding: 20px;
            margin: 20px 0;
            border-radius: 4px;
        }}
        .info-box h3 {{
            margin-top: 0;
            color: #1976d2;
        }}
        .info-box ul {{
            margin: 10px 0;
            padding-left: 20px;
        }}
        .info-box li {{
            margin: 8px 0;
            color: #555;
        }}
        .footer {{
            text-align: center;
            margin-top: 40px;
            color: #888;
            font-size: 0.9em;
        }}
        code {{
            background: #f5f5f5;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
            color: #d32f2f;
        }}
    </style>
    <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
    <script>
        mermaid.initialize({{ 
            startOnLoad: true,
            theme: 'default',
            flowchart: {{
                useMaxWidth: true,
                htmlLabels: true,
                curve: 'basis'
            }}
        }});
    </script>
</head>
<body>
    <div class="container">
        <h1>🔄 LangGraph 구조 시각화</h1>
        <p class="subtitle">노드, 엣지, 조건 분기를 한눈에 확인하세요</p>
        
        <div class="diagram-wrapper">
            <div class="mermaid">
{mermaid_code}
            </div>
        </div>
        
        <div class="info-box">
            <h3>📋 그래프 설명</h3>
            <ul>
                <li><strong>analyze</strong>: 사용자 질의를 분석하여 검색 필요 여부 판단</li>
                <li><strong>search_docs</strong>: 문서 검색 수행 (need_search=True일 때)</li>
                <li><strong>draft_answer</strong>: 최종 답변 생성</li>
                <li><strong>조건 분기</strong>: analyze 후 need_search 값에 따라 경로 분기</li>
            </ul>
        </div>
        
        <div class="info-box">
            <h3>🚀 실행 방법</h3>
            <ul>
                <li>그래프 실행: <code>python demo_graph.py</code></li>
                <li>시각화 재생성: <code>python graph_viz.py</code></li>
                <li>체크포인트 확인: <code>checkpoints.db</code> 파일 생성 확인</li>
            </ul>
        </div>
        
        <div class="info-box" style="background: #fff3e0; border-left-color: #ff9800;">
            <h3>💡 핵심 개념</h3>
            <ul>
                <li><strong>State</strong>: 그래프를 통해 전달되는 데이터 구조 (TypedDict)</li>
                <li><strong>Node</strong>: 상태를 변환하는 함수 (analyze, search_docs, draft_answer)</li>
                <li><strong>Edge</strong>: 노드 간 연결 (고정 또는 조건부)</li>
                <li><strong>Conditional Edge</strong>: 상태 값에 따라 다음 노드를 동적 선택</li>
                <li><strong>Checkpoint</strong>: 실행 상태 저장으로 재개/재실행 가능</li>
            </ul>
        </div>
        
        <div class="footer">
            <p>Generated by graph_viz.py | LangGraph Minimal Demo</p>
        </div>
    </div>
</body>
</html>
"""
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(html_content)
    
    return output_path


# ============================================================
# 메인 실행
# ============================================================
if __name__ == "__main__":
    print("\n🎨 LangGraph 시각화 생성 시작...")
    print("="*60)
    
    # 1) Mermaid 다이어그램 코드 생성
    mermaid_diagram = generate_mermaid_diagram()
    print("✅ Mermaid 다이어그램 코드 생성 완료")
    
    # 2) HTML 파일 생성
    output_file = create_html_with_mermaid(mermaid_diagram)
    print(f"✅ HTML 파일 생성 완료: {output_file}")
    
    print("="*60)
    print(f"\n📊 시각화 파일이 생성되었습니다: {output_file}")
    print("🌐 브라우저로 열어서 확인하세요:")
    print(f"   open {output_file}  (macOS)")
    print(f"   start {output_file}  (Windows)")
    print(f"   xdg-open {output_file}  (Linux)")
    print("\n✨ 그래프 구조를 한눈에 확인할 수 있습니다!\n")

