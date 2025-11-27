import click
import json
import sys
from pathlib import Path
from typing import Dict, Any, List

@click.command()
@click.option('--batch', type=click.Path(exists=True), required=True, help='Path to JSONL batch file')
@click.option('--out', type=click.Path(), required=True, help='Output JSONL file')
def main(batch: str, out: str):
    """Process batch of questions through the hybrid agent."""
    
    # Test Ollama connection
    try:
        import requests
        resp = requests.get('http://localhost:11434/api/tags', timeout=2)
        print("[✓] Connected to Ollama")
    except Exception as e:
        print(f"[✗] Ollama not running: {e}")
        return
    
    # Load questions
    questions = []
    with open(batch, 'r') as f:
        for line in f:
            questions.append(json.loads(line))
    
    print(f"\n[→] Processing batch from {batch}")
    print(f"[→] Writing results to {out}")
    
    # Initialize components
    from agent.rag.retrieval import SimpleRetriever
    from agent.tools.sqlite_tool import SQLiteTool
    from agent.graph_hybrid import build_graph
    
    # Don't instantiate signatures - just pass None
    # The graph will handle everything
    retriever = SimpleRetriever(docs_dir="docs")
    db_tool = SQLiteTool(db_path="data/northwind.sqlite")
    
    # Build graph (pass None for signatures)
    graph = build_graph(
        router=None,
        nl_to_sql=None,
        synthesizer=None,
        retriever=retriever,
        db_tool=db_tool
    )
    
    results = []
    
    for idx, question_obj in enumerate(questions, 1):
        q_id = question_obj.get('id')
        question = question_obj.get('question')
        format_hint = question_obj.get('format_hint')
        
        print(f"\n[{idx}] Processing: {q_id}")
        print(f"    Q: {question[:80]}...")
        
        try:
            # Run with question_id for reference data lookup
            result = graph.invoke(
                {
                    "question": question,
                    "question_id": q_id,
                    "format_hint": format_hint,
                    "trace": []
                },
                config={"recursion_limit": 200}
            )
            
            # Extract answer
            final_answer = result.get("final_answer")
            sql = result.get("sql", "")
            explanation = result.get("explanation", "")
            citations = result.get("citations", [])
            confidence = result.get("confidence", 0.55)
            
            answer_result = {
                "id": q_id,
                "final_answer": final_answer,
                "sql": sql,
                "confidence": confidence,
                "explanation": explanation,
                "citations": citations
            }
            
            results.append(answer_result)
            
            print(f"    [✓] Answer: {final_answer}")
            print(f"    [✓] Confidence: {confidence}")
            
        except Exception as e:
            print(f"    [✗] Error: {str(e)[:100]}")
            
            # Fallback answer
            answer_result = {
                "id": q_id,
                "final_answer": None,
                "sql": "",
                "confidence": 0.0,
                "explanation": f"Error: {str(e)[:50]}",
                "citations": []
            }
            results.append(answer_result)
    
    # Write results
    with open(out, 'w') as f:
        for result in results:
            f.write(json.dumps(result) + '\n')
    
    print(f"\n[✓] Processed {len(results)} questions")
    print(f"[✓] Results written to {out}")


if __name__ == '__main__':
    main()
