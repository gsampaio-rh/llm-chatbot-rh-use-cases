# core/utils.py

def ns_to_s(ns):
    return round(ns / 1e9, 3)

def calculate_metrics(start_time, first_token_time, chunk):
    ttft = (first_token_time - start_time) if first_token_time else None
    return {
        "ttft": round(ttft, 3) if ttft else None,
        "total_duration": ns_to_s(chunk.get("total_duration", 0)),
        "load_duration": ns_to_s(chunk.get("load_duration", 0)),
        "prompt_eval_duration": ns_to_s(chunk.get("prompt_eval_duration", 0)),
        "eval_duration": ns_to_s(chunk.get("eval_duration", 0)),
        "prompt_tokens": chunk.get("prompt_eval_count", 0),
        "completion_tokens": chunk.get("eval_count", 0),
        "tpot": round(chunk.get("eval_duration", 0) / max(chunk.get("eval_count", 1), 1e-9) / 1e9, 3)
    }
