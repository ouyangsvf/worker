import json
import os
from datetime import datetime

def save_record(task: str, agent: str, prompt: str, output: str, score: float = None):
    """保存训练数据记录"""
    
    data = {
        "timestamp": datetime.now().isoformat(),
        "task": task,
        "agent": agent,
        "prompt": prompt[:500],  # 截断保存
        "output": output[:2000],  # 截断保存
        "score": score,
        "version": "v1.0"
    }
    
    # 追加写入JSONL
    dataset_file = "dataset/prompt_training.jsonl"
    os.makedirs(os.path.dirname(dataset_file), exist_ok=True)
    
    with open(dataset_file, "a", encoding="utf-8") as f:
        f.write(json.dumps(data, ensure_ascii=False) + "\n")
    
    print(f"✅ 数据已保存：{task[:50]}...")

def load_dataset(limit=100):
    """加载训练数据"""
    dataset_file = "dataset/prompt_training.jsonl"
    
    if not os.path.exists(dataset_file):
        return []
    
    records = []
    with open(dataset_file, "r", encoding="utf-8") as f:
        for line in f:
            if line.strip():
                records.append(json.loads(line))
            if len(records) >= limit:
                break
    
    return records

def get_high_score_prompts(min_score=0.8, limit=10):
    """获取高分Prompt用于训练"""
    dataset = load_dataset(limit=1000)
    
    # 按分数排序
    high_scores = [
        r for r in dataset 
        if r.get("score") and r["score"] >= min_score
    ]
    
    # 取前N个
    return sorted(high_scores, key=lambda x: x["score"], reverse=True)[:limit]

if __name__ == "__main__":
    # 测试
    save_record(
        task="写一篇SEO文章",
        agent="seo",
        prompt="优化这篇文章的关键词密度",
        output="优化后的文章内容...",
        score=0.85
    )
