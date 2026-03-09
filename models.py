from database import get_db

def get_all_tasks():
    conn = get_db()
    tasks = conn.execute("SELECT * FROM tasks ORDER BY created_at DESC").fetchall()
    conn.close()
    return [dict(row) for row in tasks]

def get_task_by_id(task_id):
    conn = get_db()
    task = conn.execute("SELECT * FROM tasks WHERE id = ?", (task_id,)).fetchone()
    conn.close()
    return dict(task) if task else None

def create_task(title, status="pending"):
    conn = get_db()
    cursor = conn.execute(
        "INSERT INTO tasks (title, status) VALUES (?, ?)", (title, status)
    )
    conn.commit()
    task_id = cursor.lastrowid
    conn.close()
    return task_id

def update_task(task_id, title=None, status=None):
    fields = []
    values = []
    if title is not None:
        fields.append("title = ?")
        values.append(title)
    if status is not None:
        fields.append("status = ?")
        values.append(status)
    if not fields:
        return 0
    values.append(task_id)
    query = f"UPDATE tasks SET {', '.join(fields)} WHERE id = ?"
    conn = get_db()
    cursor = conn.execute(query, values)
    conn.commit()
    conn.close()
    return cursor.rowcount

def delete_task(task_id):
    conn = get_db()
    cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return cursor.rowcount