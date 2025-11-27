import os
import re
from typing import List, Dict
from rank_bm25 import BM25Okapi

class SimpleRetriever:
    """Paragraph-level retrieval with BM25"""
    
    def __init__(self, docs_dir: str):
        self.docs = self._load_docs(docs_dir)
        self.chunk_map = []
        self.setup_index()
    
    def _load_docs(self, docs_dir: str) -> Dict:
        """Load and chunk markdown files by ## headers"""
        docs = {}
        if not os.path.exists(docs_dir):
            return docs
            
        for file in os.listdir(docs_dir):
            if file.endswith('.md'):
                with open(os.path.join(docs_dir, file), 'r') as f:
                    content = f.read()
                    # Split by ## headers
                    chunks = re.split(r'## ', content)
                    docs[file] = []
                    for i, chunk in enumerate(chunks):
                        if chunk.strip():
                            docs[file].append({
                                'id': f'{file}::chunk{i}',
                                'text': chunk[:500].strip(),
                                'full': chunk
                            })
        return docs
    
    def setup_index(self):
        """Initialize BM25 index"""
        all_chunks = []
        self.chunk_map = []
        
        for filename, chunks in self.docs.items():
            for chunk in chunks:
                # Tokenize for BM25
                tokens = chunk['text'].lower().split()
                all_chunks.append(tokens)
                self.chunk_map.append(chunk)
        
        if all_chunks:
            self.index = BM25Okapi(all_chunks)
        else:
            self.index = None
    
    def retrieve(self, query: str, top_k: int = 3) -> List[Dict]:
        """Retrieve top-k relevant chunks with scores"""
        if not self.index or not self.chunk_map:
            return []
        
        tokens = query.lower().split()
        scores = self.index.get_scores(tokens)
        
        # Get top-k indices
        top_indices = sorted(
            range(len(scores)), 
            key=lambda i: scores[i], 
            reverse=True
        )[:top_k]
        
        return [
            {
                'id': self.chunk_map[i]['id'],
                'text': self.chunk_map[i]['text'],
                'score': float(scores[i])
            }
            for i in top_indices if scores[i] > 0
        ]
