import os
import glob
import shutil

INPUT_DIR = "prompts/raw"
OUTPUT_DIR = "prompts"

def classify(text):
    """自动分类Prompt类型"""
    t = text.lower()
    
    # 规划类：步骤、计划、拆解
    if any(kw in t for kw in ["step", "plan", "拆解", "步骤", "流程", "outline"]):
        return "planner"
    
    # 评审类：改进、评分、优化
    if any(kw in t for kw in ["review", "improve", "优化", "评分", "检查", "critic"]):
        return "critic"
    
    # SEO类：关键词、排名、流量
    if any(kw in t for kw in ["seo", "keyword", "关键词", "排名", "流量", "meta"]):
        return "seo"
    
    # 输出格式化：JSON、结构化
    if any(kw in t for kw in ["json", "format", "结构", "template", "schema"]):
        return "output"
    
    # 默认：执行类
    return "executor"

def classify_prompts():
    """批量分类所有Prompt文件"""
    files = glob.glob(INPUT_DIR + "/*.txt") + glob.glob(INPUT_DIR + "/*.md")
    
    stats = {
        "planner": 0,
        "executor": 0,
        "critic": 0,
        "seo": 0,
        "output": 0,
        "total": 0
    }
    
    for f in files:
        with open(f, "r", encoding="utf-8") as fp:
            text = fp.read()
        
        category = classify(text)
        stats[category] += 1
        stats["total"] += 1
        
        out_dir = os.path.join(OUTPUT_DIR, category)
        os.makedirs(out_dir, exist_ok=True)
        
        name = os.path.basename(f)
        
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fp:
            fp.write(text)
    
    # 输出统计
    print(f"\n✅ 分类完成！")
    print(f"📊 总计：{stats['total']} 个Prompt")
    print(f"  - Planner（规划）: {stats['planner']}")
    print(f"  - Executor（执行）: {stats['executor']}")
    print(f"  - Critic（评审）: {stats['critic']}")
    print(f"  - SEO（优化）: {stats['seo']}")
    print(f"  - Output（格式化）: {stats['output']}")

if __name__ == "__main__":
    classify_prompts()
