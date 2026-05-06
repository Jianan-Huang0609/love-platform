from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from database import get_db, init_db

app = FastAPI(title="Love Platform API")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

init_db()


# ── Auth ──
class AuthRequest(BaseModel):
    pin: str

@app.post("/api/auth")
def auth(req: AuthRequest):
    db = get_db()
    user = db.execute("SELECT * FROM users WHERE pin = ?", (req.pin,)).fetchone()
    if not user:
        raise HTTPException(404, "Wrong PIN")
    return {"id": user["id"], "name": user["name"]}


# ── Goals ──
@app.get("/api/goals")
def list_goals(user_id: int = Query(None)):
    db = get_db()
    if user_id:
        rows = db.execute("SELECT * FROM goals WHERE user_id = ? OR type = 'shared' ORDER BY created_at DESC", (user_id,)).fetchall()
    else:
        rows = db.execute("SELECT * FROM goals ORDER BY created_at DESC").fetchall()
    return [dict(r) for r in rows]

class GoalCreate(BaseModel):
    user_id: int
    title: str
    type: str = "personal"

@app.post("/api/goals")
def create_goal(g: GoalCreate):
    db = get_db()
    cur = db.execute("INSERT INTO goals (user_id, title, type) VALUES (?, ?, ?)", (g.user_id, g.title, g.type))
    db.commit()
    return {"id": cur.lastrowid, "title": g.title, "type": g.type, "progress": 0}

class GoalUpdate(BaseModel):
    progress: int

@app.patch("/api/goals/{goal_id}")
def update_goal(goal_id: int, u: GoalUpdate):
    db = get_db()
    db.execute("UPDATE goals SET progress = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?", (u.progress, goal_id))
    db.commit()
    return {"id": goal_id, "progress": u.progress}


# ── Meeting Notes ──
@app.get("/api/meeting-notes")
def list_meeting_notes():
    db = get_db()
    rows = db.execute("SELECT * FROM meeting_notes ORDER BY created_at DESC").fetchall()
    return [dict(r) for r in rows]

class MeetingNoteCreate(BaseModel):
    title: str
    content: str
    created_by: int

@app.post("/api/meeting-notes")
def create_meeting_note(m: MeetingNoteCreate):
    db = get_db()
    cur = db.execute("INSERT INTO meeting_notes (title, content, created_by) VALUES (?, ?, ?)", (m.title, m.content, m.created_by))
    db.commit()
    return {"id": cur.lastrowid, "title": m.title}


# ── Dates ──
@app.get("/api/dates")
def list_dates():
    db = get_db()
    rows = db.execute("SELECT * FROM dates ORDER BY created_at DESC").fetchall()
    return [dict(r) for r in rows]

class DateCreate(BaseModel):
    title: str
    location: str = None
    category: str = "other"
    rating: int = None
    note: str = None
    photo_url: str = None

@app.post("/api/dates")
def create_date(d: DateCreate):
    db = get_db()
    cur = db.execute("INSERT INTO dates (title, location, category, rating, note, photo_url) VALUES (?, ?, ?, ?, ?, ?)",
                     (d.title, d.location, d.category, d.rating, d.note, d.photo_url))
    db.commit()
    return {"id": cur.lastrowid, "title": d.title}


# ── Anniversaries ──
@app.get("/api/anniversaries")
def list_anniversaries():
    db = get_db()
    rows = db.execute("SELECT * FROM anniversaries ORDER BY date ASC").fetchall()
    return [dict(r) for r in rows]

class AnniversaryCreate(BaseModel):
    title: str
    date: str
    photo_url: str = None
    note: str = None

@app.post("/api/anniversaries")
def create_anniversary(a: AnniversaryCreate):
    db = get_db()
    cur = db.execute("INSERT INTO anniversaries (title, date, photo_url, note) VALUES (?, ?, ?, ?)",
                     (a.title, a.date, a.photo_url, a.note))
    db.commit()
    return {"id": cur.lastrowid, "title": a.title}


# ── Challenges ──
@app.get("/api/challenges")
def list_challenges(status: str = Query(None)):
    db = get_db()
    if status:
        rows = db.execute("SELECT * FROM challenges WHERE status = ? ORDER BY created_at DESC", (status,)).fetchall()
    else:
        rows = db.execute("SELECT * FROM challenges ORDER BY created_at DESC").fetchall()
    return [dict(r) for r in rows]

class ChallengeCreate(BaseModel):
    task_description: str
    assigned_to: int

@app.post("/api/challenges")
def create_challenge(c: ChallengeCreate):
    db = get_db()
    cur = db.execute("INSERT INTO challenges (task_description, assigned_to) VALUES (?, ?)", (c.task_description, c.assigned_to))
    db.commit()
    return {"id": cur.lastrowid, "task": c.task_description}

class ChallengeUpdate(BaseModel):
    status: str

@app.patch("/api/challenges/{challenge_id}")
def update_challenge(challenge_id: int, u: ChallengeUpdate):
    db = get_db()
    db.execute("UPDATE challenges SET status = ? WHERE id = ?", (u.status, challenge_id))
    db.commit()
    return {"id": challenge_id, "status": u.status}


# ── Judge Sessions ──
@app.get("/api/judge-sessions")
def list_judge_sessions():
    db = get_db()
    rows = db.execute("SELECT * FROM judge_sessions ORDER BY created_at DESC").fetchall()
    return [dict(r) for r in rows]

class JudgeSessionCreate(BaseModel):
    person_a_statement: str
    person_b_statement: str

@app.post("/api/judge-sessions")
def create_judge_session(j: JudgeSessionCreate):
    db = get_db()
    cur = db.execute("INSERT INTO judge_sessions (person_a_statement, person_b_statement) VALUES (?, ?)",
                     (j.person_a_statement, j.person_b_statement))
    db.commit()
    return {"id": cur.lastrowid}


@app.get("/api/health")
def health():
    return {"status": "ok"}
