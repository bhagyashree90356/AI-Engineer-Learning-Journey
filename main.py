from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="AI Learning Tracker")

# 1. Define the expected data
class LearningTopic(BaseModel):
    topic: str
    status: str

# 2. Store learning topics temporarily
topics = [
    {"id": 1, "topic": "Python", "status": "Completed"},
    {"id": 2, "topic": "REST API", "status": "Completed"}
]

# 3. Home endpoint
@app.get("/")
def home():
    return {"message": "Welcome to AI Learning Tracker"}

# 4. Get all topics
@app.get("/topics")
def get_topics():
    return {"topics": topics}

# 5. Get one topic using its ID
@app.get("/topics/{topic_id}")
def get_topic(topic_id: int):
    for item in topics:
        if item["id"] == topic_id:
            return item

    return {"message": "Topic not found"}

# 6. Add a new topic
@app.post("/topics")
def add_topic(new_topic: LearningTopic):

    topic = {
        "id": max((item["id"] for item in topics), default=0) + 1,
        "topic": new_topic.topic,
        "status": new_topic.status
    }

    topics.append(topic)

    return {
        "message": "Topic added successfully",
        "data": topic
    }
from fastapi import HTTPException

@app.delete("/topics/{topic_id}")
def delete_topic(topic_id: int):

    for item in topics:
        if item["id"] == topic_id:
            topics.remove(item)
            return {
                "message": "Topic deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Topic not found"
    )
@app.put("/topics/{topic_id}")
def update_topic(topic_id: int, updated_topic: LearningTopic):

    for item in topics:
        if item["id"] == topic_id:
            item["topic"] = updated_topic.topic
            item["status"] = updated_topic.status

            return {
                "message": "Topic updated successfully",
                "data": item
            }

    raise HTTPException(
        status_code=404,
        detail="Topic not found"
    )