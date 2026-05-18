# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 项目概况

AI 翻译工具，前后端分离架构。后端使用 Python FastAPI，前端为静态 HTML 页面。

## 环境

- Python 解释器：`D:\develop\anaconda\envs\ai-agent\python.exe` (Conda 环境)
- 包管理：Conda

## 启动

```bash
# 后端（开发模式）
cd backend && uvicorn main:app --reload --port 8000

# 前端（直接用浏览器打开）
start frontend/index.html
```

## 目录结构

```
backend/
  main.py           FastAPI 入口，定义路由
  requirements.txt  依赖声明（待填充）
frontend/
  index.html        翻译页面 UI
```
