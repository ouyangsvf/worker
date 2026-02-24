import re

def score_output(text: str, task_type: str = "general") -> dict:
    """
    自动评分系统
    返回多个维度的评分
    """
    scores = {}
    
    # 1. 长度评分 (0-1)
    length = len(text)
    if task_type == "article":
        scores["length"] = min(length / 2000, 1.0)  # 文章2000字满分
    elif task_type == "code":
        scores["length"] = min(length / 500, 1.0)   # 代码500字符满分
    else:
        scores["length"] = min(length / 1000, 1.0)  # 通用1000字符满分
    
    # 2. 结构评分 (0-1)
    structure_score = 0.0
    if "##" in text or "###" in text:  # 有层级标题
        structure_score += 0.4
    if re.search(r'\d+\.', text):  # 有编号列表
        structure_score += 0.3
    if "```" in text:  # 有代码块
        structure_score += 0.3
    scores["structure"] = min(structure_score, 1.0)
    
    # 3. 完整性评分 (0-1)
    completeness = 1.0
    if "..." in text[-100:]:  # 结尾有省略号，可能不完整
        completeness -= 0.3
    if len(text.split()) < 10:  # 太短
        completeness -= 0.3
    scores["completeness"] = max(completeness, 0.0)
    
    # 4. 可读性评分 (0-1)
    readability = 1.0
    lines = text.split('\n')
    avg_line_length = sum(len(l) for l in lines) / max(len(lines), 1)
    if avg_line_length > 100:  # 行太长
        readability -= 0.2
    if text.count('.') + text.count('。') < 3:  # 句子太少
        readability -= 0.2
    scores["readability"] = max(readability, 0.0)
    
    # 5. SEO评分（如果是SEO任务）
    if task_type == "seo":
        seo_score = 0.0
        if re.search(r'#{1,3} .+', text):  # 有H1-H3标题
            seo_score += 0.3
        if len(text) > 1500:  # 内容长度
            seo_score += 0.3
        if re.search(r'\[.+\]\(.+\)', text):  # 有内链
            seo_score += 0.2
        if re.search(r'!\[.+\]\(.+\)', text):  # 有图片
            seo_score += 0.2
        scores["seo"] = min(seo_score, 1.0)
    
    # 计算总分 (加权平均)
    weights = {
        "length": 0.2,
        "structure": 0.3,
        "completeness": 0.2,
        "readability": 0.2,
        "seo": 0.1
    }
    
    total_score = sum(scores.get(k, 0) * weights.get(k, 0.1) for k in scores)
    scores["total"] = round(total_score, 2)
    
    return scores

def evaluate_task_result(task: str, output: str) -> dict:
    """评估任务结果质量"""
    
    # 判断任务类型
    task_lower = task.lower()
    if any(kw in task_lower for kw in ["seo", "文章", "blog", "content"]):
        task_type = "seo"
    elif any(kw in task_lower for kw in ["code", "代码", "programming"]):
        task_type = "code"
    elif any(kw in task_lower for kw in ["article", "写作", "write"]):
        task_type = "article"
    else:
        task_type = "general"
    
    scores = score_output(output, task_type)
    
    # 质量评级
    total = scores["total"]
    if total >= 0.9:
        level = "优秀"
    elif total >= 0.7:
        level = "良好"
    elif total >= 0.5:
        level = "一般"
    else:
        level = "需改进"
    
    scores["level"] = level
    scores["task_type"] = task_type
    
    return scores

if __name__ == "__main__":
    # 测试
    test_output = """
## 如何学习Python

### 1. 安装Python
下载并安装最新版本。

### 2. 学习基础
- 变量和数据类型
- 控制流程
- 函数和模块

### 3. 实战项目
做一些小项目巩固知识。
    """
    
    result = evaluate_task_result("写一篇Python教程", test_output)
    print(f"评分结果：{result}")
