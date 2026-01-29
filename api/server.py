import asyncio
import sys
import os
from typing import Any

# Add the parent directory to sys.path so we can import from orchestrator, agents, etc.
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from orchestrator.pipeline import run_pipeline

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    
    try:
        while True:
            # Wait for client to send a topic
            data = await websocket.receive_json()
            topic = data.get("topic")
            
            if not topic:
                await websocket.send_json({"error": "No topic provided"})
                continue
            
            # Run the pipeline in a separate thread to not block the event loop
            # and bridge events back to the websocket
            await run_pipeline_async(websocket, topic)
            
    except WebSocketDisconnect:
        print("Client disconnected")

async def run_pipeline_async(websocket: WebSocket, topic: str):
    loop = asyncio.get_event_loop()
    
    def on_event(event_type: str, data: Any):
        # This callback runs in the thread, so we need to schedule the send on the loop
        asyncio.run_coroutine_threadsafe(
            websocket.send_json({"type": event_type, "data": data}),
            loop
        )

    try:
        # Run the synchronous pipeline in a separate executor
        await loop.run_in_executor(None, lambda: run_pipeline(topic, on_event=on_event))
        
        # Send a final 'done' message if not already handled primarily by completion events
        await websocket.send_json({"type": "pipeline_complete", "data": {}})
        
    except Exception as e:
        await websocket.send_json({"type": "error", "data": str(e)})

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
