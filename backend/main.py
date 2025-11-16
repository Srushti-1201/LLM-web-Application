from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any
from fastapi.middleware.cors import CORSMiddleware


class Edge(BaseModel):
    id: str = None
    source: str
    target: str


class Node(BaseModel):
    id: str
    type: str = None
    data: Dict[str, Any] = None


class PipelinePayload(BaseModel):
    nodes: List[Node]
    edges: List[Edge]


app = FastAPI(title="VectorShift Test Backend")

# allow frontend dev server to talk to backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for dev only; lock this down for prod
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root():
    return {"Ping": "Pong"}


@app.post("/pipelines/parse")
def parse_pipeline(payload: PipelinePayload):
    nodes = payload.nodes or []
    edges = payload.edges or []

    num_nodes = len(nodes)
    num_edges = len(edges)

    # Build adjacency and in-degree maps
    adj = {n.id: [] for n in nodes}
    indeg = {n.id: 0 for n in nodes}

    # Edges might reference node ids not in nodes list; skip or include as necessary
    id_set = set(adj.keys())

    for e in edges:
        s = e.source
        t = e.target
        # ignore edges referencing unknown nodes (optionally you can treat as error)
        if s not in id_set or t not in id_set:
            # skip edges connecting to unknown nodes
            continue
        adj[s].append(t)
        indeg[t] += 1

    # Kahn's algorithm to detect cycle
    from collections import deque

    q = deque([nid for nid, d in indeg.items() if d == 0])
    visited = 0
    while q:
        u = q.popleft()
        visited += 1
        for v in adj.get(u, []):
            indeg[v] -= 1
            if indeg[v] == 0:
                q.append(v)
    is_dag = visited == num_nodes

    return {"num_nodes": num_nodes, "num_edges": num_edges, "is_dag": is_dag}
