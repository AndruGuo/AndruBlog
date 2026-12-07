---
title: "吴恩达 AI Agent 学习资源库：四门课 + 一个实战项目，从入门到跑通 Business Agent"
date: 2026-12-07 08:10:00
tags: [AI Agent, 吴恩达, DeepLearning.AI, crewAI, Hugging Face, 李宏毅]
categories: AI
---

> 本文整理的是一套 AI Agent 学习资源：四门课加一个实战项目。所有官网链接均为 2026-12-07 核实可打开的地址；费用与时长以官网当时说明为准，报名前请再确认一次。

## 一句话路线

吴恩达建框架 → 李宏毅补概念 → Hugging Face 动手做 → crewAI 学多 Agent 协作 → 码上飞跑一个真实生意闭环。

## 1. 吴恩达《Agentic AI》：先建框架

- 讲什么：Agent 的四种核心设计模式——反思（Reflection）、工具调用（Tool Use）、规划（Planning）、多 Agent 协作，外加评估与生产部署。
- 适合谁：有 Python 中级水平、了解大模型和 API 的开发者；零基础直接啃会比较吃力。
- 官网：https://www.deeplearning.ai/courses/agentic-ai/
- 费用注意：免费旁听只能看视频；实验、测验和结业证书需要 DeepLearning.AI Pro 会员（年付约 25 美元/月，月付约 30 美元/月）。不是全程免费，别被“免费学习”误导。

## 2. 李宏毅《生成式 AI 时代下的机器学习 2025》：补概念

- 讲什么：从 Agent 的视角讲大模型背后的原理——Agent 如何观察、决策、行动，记忆、工具调用、规划的边界在哪；还有预训练、微调、RLHF、模型编辑与合并、推理模型、测试时扩展（Test-Time Scaling）。
- 适合谁：中文学习者；课程是中文授课，擅长把复杂概念讲得生活化，适合理解 Agent 为什么需要工具、记忆和规划。
- 官网（台大课程页）：https://course.ntu.edu.tw/courses/114-2/26696
- 费用注意：公开的录影、讲义、作业免费；作业批改和学分只属于台大在校生，旁听没有证书。需要先补《生成式人工智慧与机器学习导论》的背景（共十讲，每讲约两小时）。

## 3. Hugging Face《Agents Course》：动手做

- 讲什么：从概念走向动手构建 Agent。Unit 0 入门，Unit 1 讲 Agent 基础（工具、思考、行动、观察），Unit 2 讲三大框架 smolagents、LlamaIndex、LangGraph，Unit 3 做真实用例，Unit 4 是期末项目（在榜单上评测你的 Agent），另有微调、观测评估、游戏 Agent 三个 bonus 单元。
- 适合谁：想从“看懂”走到“做出一个能跑的 Agent”的人。
- 官网：https://huggingface.co/learn/agents-course
- 费用与节奏：免费，认证也免费、无截止时间；官方建议每周一章、每周约 3–4 小时，全程约 15–20 小时。前置要求是 Python 基础和大模型基础。

## 4. 《Multi AI Agent Systems with crewAI》：学多 Agent 协作

- 讲什么：进阶方向，角色分工、任务编排、复杂智能体系统设计。用开源框架 crewAI 做多 Agent 协作：给每个 Agent 设角色、目标和工具，让它们串联、并行或分层完成任务，覆盖简历定制、调研写作、客服、客户拓展、活动策划、财务分析 6 类业务流程。
- 适合谁：已经跑通过单个 Agent，想做“一个 Agent 团队”的人。
- 官网：https://www.deeplearning.ai/courses/multi-ai-agent-systems-with-crewai/
- 讲师：João Moura，crewAI 创始人兼 CEO；课程 2024-05-15 发布，共 19 课。

## 5. 实战项目：用码上飞搭一个义乌小商品店

- 做什么：用码上飞搭一个义乌小商品店——有真实货源、履约和客服流程。跑通后，对“Business Agent 怎么工作”会有具体感受：不只是聊天框里的 Agent，而是接单、库存、支付、售后一整条经营链路。
- 为什么选义乌：义乌是中国最典型的源头供给市场，大量小商品商家有真实生意，却大多没有 IT 团队；码上飞 2026 年上半年开始把义乌搬到 AI 上，做的正是“商家生意 AI 化”：业务结构化、全流程 AI 化、再给应用装上 Agent 可调用的接口（AFI）。
- 官网：https://codeflying.net
- 注意：官网是“说中文，做应用”的 AI 生成应用平台（小程序、APP、H5、鸿蒙元服务）；“义乌小商品店”是一个练手场景，不必照搬某个现成模板，关键是自己跑通选品、上下单、履约、客服这个闭环。

## 学习顺序建议

1. 吴恩达《Agentic AI》建框架：先知道 Agent 由哪些模式组成。
2. 李宏毅补概念：搞懂大模型为什么能当 Agent，以及它的能力边界。
3. Hugging Face 动手做：用 smolagents 或 LangGraph 做出第一个能调用工具的 Agent。
4. crewAI 学协作：把单 Agent 扩展成一个分工明确的 Agent 团队。
5. 码上飞做项目：把前面学的落到一个真实生意场景里，跑通才算学会。

## 两句提醒

- 别只收藏链接：四门课里真正免费到底的只有李宏毅和 Hugging Face 这两门；DeepLearning.AI 的两门免费旁听只能看视频，要实验和证书得付费。
- 别只看课不做项目：Agent 是做出来的，不是看出来的；义乌小店这个练手场景的价值，在于逼你处理真实的货源、订单和客服，而不是再多看一门课。
