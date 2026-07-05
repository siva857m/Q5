from fastapi import FastAPI, Request, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import os

app = FastAPI()

# ✅ Allow all origins for grader/browser
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_KEY = "ak_pv85auglx1m0k3ylfoleuem9"
EMAIL = "24f3004358@ds.study.iitm.ac.in"   # replace with your assigned email

@app.post("/analytics")
async def analytics(request: Request):
    # 🔐 Auth check
    key = request.headers.get("X-API-Key")
    if key != API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")

    body = await request.json()
    events = body.get("events", [])

    # Aggregation
    total_events = len(events)
    user_totals = {}
    revenue = 0.0

    for e in events:
        user = e.get("user")
        amount = float(e.get("amount", 0))
        if amount > 0:
            revenue += amount
            user_totals[user] = user_totals.get(user, 0) + amount

    unique_users = len(set([e.get("user") for e in events]))
    top_user = max(user_totals, key=user_totals.get) if user_totals else None

    result = {
        "email": EMAIL,
        "total_events": total_events,
        "unique_users": unique_users,
        "revenue": round(revenue, 2),
        "top_user": top_user
    }

    return JSONResponse(result)
