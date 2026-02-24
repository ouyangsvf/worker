# AI-Agent-System

Multi-Agent AI内容生成系统
> 3万行Prompt → 自动拆分 → Multi-Agent → 自动运行 → 自动优化

## 🚀 快速开始

### 1. 安装依赖
```bash
pip install pyyaml sentence-transformers faiss-cpu
```

### 2. 准备Prompt数据
```bash
# 将你的Prompt文件放入 prompts/raw/
# 支持 .txt 和 .md 格式
```

### 3. 自动分类Prompt
```bash
python scripts/classify_prompts.py
```

### 4. 运行Multi-Agent工作流
```bash
python run.py "写一篇关于AI的SEO文章"
```

## 📁 项目结构

```
ai-agent-system/
├── prompts/              # Prompt库
│   ├── raw/             # 原始Prompt
│   ├── planner/         # 规划类Prompt
│   ├── executor/        # 执行类Prompt
│   ├── critic/          # 评审类Prompt
│   ├── seo/             # SEO类Prompt
│   └── output/          # 格式化类Prompt
├── agents/              # Agent配置
│   ├── planner.yaml
│   ├── executor.yaml
│   ├── critic.yaml
│   └── seo.yaml
├── workflows/           # 工作流定义
│   └── content_flow.yaml
├── scripts/             # 工具脚本
│   ├── classify_prompts.py    # Prompt分类
│   ├── score_output.py        # 自动评分
│   └── build_dataset.py       # 数据收集
├── dataset/             # 训练数据集
├── vector_db/           # 向量数据库
├── config/              # 配置文件
│   └── model.yaml
├── run.py               # 主运行脚本
└── README.md
```

## 🤖 Multi-Agent工作流

```
用户任务
    ↓
[Planner] 规划拆解
    ↓
[Executor] 内容生成
    ↓
[SEO] 优化处理
    ↓
[Critic] 质量评审
    ↓
 评分 >= 0.8 ?
    ↓ 否
[Executor] 改进优化
    ↓ 是
[Output] 格式化输出
    ↓
保存训练数据
```

## 🎯 核心功能

### 1. 自动Prompt分类
```bash
python scripts/classify_prompts.py
```
- 自动识别Prompt类型
- 分类为：planner/executor/critic/seo/output

### 2. 智能评分系统
```python
from scripts.score_output import evaluate_task_result

scores = evaluate_task_result("写一篇SEO文章", content)
# 返回：总分、各维度评分、质量等级
```

### 3. 数据闭环
```python
from scripts.build_dataset import save_record

save_record(task, agent, prompt, output, score)
# 自动保存到 dataset/prompt_training.jsonl
```

### 4. 批量处理
```python
from run import MultiAgentSystem

system = MultiAgentSystem()
tasks = ["任务1", "任务2", "任务3"]
results = system.batch_process(tasks)
```

## 📊 评分维度

| 维度 | 权重 | 说明 |
|------|------|------|
| 长度 | 20% | 内容完整性 |
| 结构 | 30% | 层级清晰度 |
| 完整性 | 20% | 要点覆盖度 |
| 可读性 | 20% | 表达流畅度 |
| SEO | 10% | 搜索优化度 |

## 🔧 配置说明

### Agent配置 (agents/*.yaml)
```yaml
name: planner
model: gpt-4o-mini
temperature: 0.3
system_prompt: |
  你是一个规划专家...
```

### 工作流配置 (workflows/content_flow.yaml)
```yaml
workflow:
  steps:
    - id: step1
      agent: planner
      action: analyze_requirement
    - id: step2
      agent: executor
      action: generate_content
```

### 系统配置 (config/model.yaml)
```yaml
models:
  default: gpt-4o-mini
  
workflow_defaults:
  max_iterations: 3
  quality_threshold: 0.8
```

## 🚀 升级路线

### Phase 1: MVP（当前）
- ✅ 基础Multi-Agent框架
- ✅ 自动Prompt分类
- ✅ 评分系统
- ✅ 数据闭环

### Phase 2: 智能优化（本周）
- [ ] 向量数据库匹配最优Prompt
- [ ] 基于历史数据的自动优化
- [ ] A/B测试框架

### Phase 3: 自动赚钱（本月）
- [ ] Idea Agent（选题）
- [ ] Publish Agent（发布）
- [ ] Traffic Agent（流量）
- [ ] 完整自动变现链路

## 💡 使用示例

### 单任务处理
```bash
python run.py "写一篇关于Python的教程"
```

### 批量处理
```python
# 创建 batch_tasks.py
from run import MultiAgentSystem

system = MultiAgentSystem()
tasks = [
    "写一篇AI文章",
    "写一份Python教程",
    "优化一篇SEO内容"
]

results = system.batch_process(tasks)
```

### 自定义工作流
```python
from run import MultiAgentSystem

system = MultiAgentSystem()

# 只运行特定Agent
plan = system.run_planner("任务描述")
content = system.run_executor(plan)
review = system.run_critic(content, "任务描述")
```

## 📈 数据收集

所有运行数据自动保存到 `dataset/prompt_training.jsonl`

格式：
```json
{
  "timestamp": "2026-02-25T00:30:00",
  "task": "写一篇SEO文章",
  "agent": "multi-agent-system",
  "prompt": "{...}",
  "output": "文章内容...",
  "score": 0.85
}
```

## 🔗 与Prompt优化器集成

将本系统生成的优质Prompt导入Prompt优化器：

```python
# 导出高分Prompt
from scripts.build_dataset import get_high_score_prompts

prompts = get_high_score_prompts(min_score=0.8, limit=10)
# 导入到 prompts-mpv 项目
```

## 📞 联系方式

- 邮箱：wphj666@gmail.com
- 项目：https://github.com/ouyangsvf/ai-agent-system

---

**24小时自动运行中...** 🤖
