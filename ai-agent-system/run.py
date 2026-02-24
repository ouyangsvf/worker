#!/usr/bin/env python3
"""
Multi-Agent AI System - 主运行脚本
完整自动化工作流：规划 → 执行 → 评审 → 优化 → 输出
"""

import os
import sys
import yaml
import json
from datetime import datetime
from typing import Dict, Any, List

# 添加scripts到路径
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'scripts'))

from classify_prompts import classify_prompts
from build_dataset import save_record
from score_output import evaluate_task_result

class MultiAgentSystem:
    """Multi-Agent系统主类"""
    
    def __init__(self):
        self.agents = self._load_agents()
        self.workflow = self._load_workflow()
        self.config = self._load_config()
        
    def _load_agents(self) -> Dict:
        """加载所有Agent配置"""
        agents = {}
        agents_dir = "agents"
        
        for filename in os.listdir(agents_dir):
            if filename.endswith('.yaml'):
                agent_name = filename.replace('.yaml', '')
                with open(os.path.join(agents_dir, filename), 'r') as f:
                    agents[agent_name] = yaml.safe_load(f)
        
        return agents
    
    def _load_workflow(self) -> Dict:
        """加载工作流配置"""
        with open("workflows/content_flow.yaml", 'r') as f:
            return yaml.safe_load(f)
    
    def _load_config(self) -> Dict:
        """加载系统配置"""
        with open("config/model.yaml", 'r') as f:
            return yaml.safe_load(f)
    
    def run_planner(self, task: str) -> Dict:
        """运行规划Agent"""
        agent_config = self.agents.get('planner', {})
        
        print(f"\n🎯 [Planner] 分析任务：{task[:50]}...")
        
        # 构建提示词
        system_prompt = agent_config.get('system_prompt', '')
        
        # 模拟规划输出（实际应调用LLM）
        plan = {
            "task": task,
            "steps": [
                {"step": 1, "action": "分析需求", "estimated_time": "5min"},
                {"step": 2, "action": "收集资料", "estimated_time": "10min"},
                {"step": 3, "action": "生成内容", "estimated_time": "20min"},
                {"step": 4, "action": "优化评审", "estimated_time": "10min"}
            ],
            "output_format": "markdown",
            "requirements": ["内容完整", "逻辑清晰", "SEO友好"]
        }
        
        print(f"✅ [Planner] 规划完成：{len(plan['steps'])} 个步骤")
        return plan
    
    def run_executor(self, plan: Dict) -> str:
        """运行执行Agent"""
        agent_config = self.agents.get('executor', {})
        
        print(f"\n⚙️  [Executor] 执行任务：{plan['task'][:50]}...")
        
        # 模拟执行输出
        output = f"""# {plan['task']}

## 概述
这是一个关于{plan['task']}的详细内容。

## 主要内容
1. 第一点内容
2. 第二点内容
3. 第三点内容

## 结论
总结性陈述。
        """
        
        print(f"✅ [Executor] 执行完成：{len(output)} 字符")
        return output
    
    def run_critic(self, content: str, task: str) -> Dict:
        """运行评审Agent"""
        agent_config = self.agents.get('critic', {})
        
        print(f"\n🔍 [Critic] 评审内容...")
        
        # 使用自动评分系统
        scores = evaluate_task_result(task, content)
        
        review = {
            "total_score": scores.get('total', 0),
            "level": scores.get('level', '一般'),
            "dimensions": scores,
            "passed": scores.get('total', 0) >= 0.8
        }
        
        print(f"✅ [Critic] 评审完成：{review['total_score']}分 - {review['level']}")
        return review
    
    def run_seo(self, content: str) -> str:
        """运行SEO优化Agent"""
        agent_config = self.agents.get('seo', {})
        
        print(f"\n📈 [SEO] 优化内容...")
        
        # 简单SEO优化（实际应使用LLM）
        optimized = content.replace("# ", "# 【优化】")
        
        print(f"✅ [SEO] 优化完成")
        return optimized
    
    def run_workflow(self, task: str) -> Dict:
        """运行完整工作流"""
        print(f"\n{'='*60}")
        print(f"🚀 启动Multi-Agent工作流")
        print(f"{'='*60}")
        print(f"📋 任务：{task}")
        print(f"⏰ 开始时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        # Step 1: 规划
        plan = self.run_planner(task)
        
        # Step 2: 执行
        content = self.run_executor(plan)
        
        # Step 3: SEO优化
        optimized_content = self.run_seo(content)
        
        # Step 4: 评审
        review = self.run_critic(optimized_content, task)
        
        # Step 5: 保存数据
        save_record(
            task=task,
            agent="multi-agent-system",
            prompt=json.dumps(plan),
            output=optimized_content,
            score=review['total_score']
        )
        
        result = {
            "task": task,
            "plan": plan,
            "content": optimized_content,
            "review": review,
            "timestamp": datetime.now().isoformat()
        }
        
        print(f"\n{'='*60}")
        print(f"✅ 工作流完成")
        print(f"📊 最终评分：{review['total_score']}/1.0")
        print(f"🏆 质量等级：{review['level']}")
        print(f"{'='*60}\n")
        
        return result
    
    def batch_process(self, tasks: List[str]) -> List[Dict]:
        """批量处理多个任务"""
        results = []
        
        print(f"\n🔄 批量处理 {len(tasks)} 个任务\n")
        
        for i, task in enumerate(tasks, 1):
            print(f"\n📌 任务 {i}/{len(tasks)}")
            result = self.run_workflow(task)
            results.append(result)
        
        return results

def main():
    """主函数"""
    # 初始化系统
    system = MultiAgentSystem()
    
    # 示例任务
    if len(sys.argv) > 1:
        # 从命令行参数读取任务
        task = sys.argv[1]
        result = system.run_workflow(task)
    else:
        # 运行示例
        print("\n💡 使用方式：python run.py '你的任务描述'")
        print("\n运行示例任务...\n")
        
        task = "写一篇关于AI发展趋势的SEO文章"
        result = system.run_workflow(task)
        
        # 保存结果
        output_file = f"output/result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        os.makedirs("output", exist_ok=True)
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        
        print(f"\n💾 结果已保存：{output_file}")

if __name__ == "__main__":
    main()
