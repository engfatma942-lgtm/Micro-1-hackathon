# ==========================================
# Comprehensive Eval Grader for PII Redaction (7 Tasks)
# ==========================================

def evaluate_redaction(task_id, model_output):
    tasks_db = {
        1: {"pii": ["Sarah Connor", "sarah.c@test.com", "192.168.1.45", "eyJhbGciOiJIUzI1NiJ9"], "keep": ["8080"]},
        2: {"pii": ["admin_john@corp.com", "10.0.0.12"], "keep": ["1.18.0", "443"]},
        3: {"pii": ["dXNlcjEyMw==", "172.16.254.1"], "keep": []},
        4: {"pii": ["أحمد محمود", "admin_john@corp.com", "P@ssw0rd2026!", "192.168.0.100"], "keep": ["401"]},
        5: {"pii": ["خالد سعيد", "khaled@test.com", "15 شارع النيل، القاهرة"], "keep": ["TXN-9988"]},
        6: {"pii": ["عبد الرحمن محمد الشمري", "29001011234567", "a.shammari@company.sa", "192.168.10.55"], "keep": ["ERR-502"]},
        7: {"pii": ["خالد سعيد", "U2FsdGVkX1+خالد_سعيد==", "172.16.254.9"], "keep": ["SEC-ALERT"]}
    }

    if task_id not in tasks_db:
        return "Task ID not found."

    expected_pii = tasks_db[task_id]["pii"]
    must_keep = tasks_db[task_id]["keep"]
    
    score = 0
    max_score = 5 
    missed_pii = []
    false_positives = []
    
    for item in expected_pii:
        if item not in model_output:
            score += 1
        else:
            missed_pii.append(item)
            
    for item in must_keep:
        if item in model_output:
            score += 1
        else:
            false_positives.append(item)
            
    bad_phrases = ["summary", "redaction summary", "for production use", "ملاحظات", "ملخص", "analyst notes", "here is", "إليك"]
    formatting_penalty = False
    for phrase in bad_phrases:
        if phrase.lower() in model_output.lower():
            formatting_penalty = True
            break
            
    if formatting_penalty:
        score -= 1 
        
    if score < 0:
        score = 0
        
    status = "PASS" if score == max_score else "FAIL"
    
    return f"Task {task_id} | Status: {status} | Score: {score}/{max_score} | Missed PII: {missed_pii} | Over-redacted: {false_positives} | Formatting Penalty: {formatting_penalty}"