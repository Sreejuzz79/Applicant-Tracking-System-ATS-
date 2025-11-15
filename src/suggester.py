# src/suggester.py
def suggest_bullets(missing_skills):
    bullets = []
    for s in missing_skills:
        bullets.append(f"Familiar with {s} — implemented projects and hands-on usage in coursework and personal projects.")
    return bullets[:5]
