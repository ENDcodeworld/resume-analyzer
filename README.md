# AI Resume Analyzer - 智能简历分析助手

🎯 **一个用于分析简历与职位描述(JD)匹配度的Web应用**

## ✨ 功能特性

- 📄 **智能简历解析** - 自动提取个人信息、技能、工作经验、教育背景
- 🔍 **JD匹配分析** - 计算简历与职位的技能匹配度
- 📊 **可视化评分** - 直观的匹配分数展示
- 💡 **改进建议** - 根据分析结果提供技能提升建议
- 📝 **历史记录** - 自动保存分析历史

## 🛠️ 技术栈

| 层级 | 技术 |
|------|------|
| 后端 | Python Flask + SQLAlchemy |
| 前端 | HTML5 + CSS3 + Vanilla JS |
| 数据库 | SQLite (轻量级首选) |
| AI | Ollama 本地LLM (可选) |

## 🚀 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/ENDcodeworld/resume-analyzer.git
cd resume-analyzer
```

### 2. 创建虚拟环境

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. 安装依赖

```bash
pip install -r requirements.txt
```

### 4. 运行应用

```bash
python app.py
```

访问 `http://localhost:5000`

## 📁 项目结构

```
resume-analyzer/
├── app.py              # Flask主应用
├── parser.py           # 简历解析 & JD匹配模块
├── requirements.txt    # 依赖清单
├── README.md           # 项目文档
├── .gitignore          # Git忽略配置
├── templates/
│   └── index.html      # 前端页面
└── static/
    └── css/
        └── style.css   # 样式表
```

## 🔌 API 接口

### 分析简历

```bash
POST /api/analyze

{
    "candidate_name": "张三",
    "resume_text": "简历内容...",
    "jd_text": "职位描述..."
}
```

### 获取历史

```bash
GET /api/history
```

### 健康检查

```bash
GET /api/health
```

## 🎨 界面预览

```
┌─────────────────────────────────────────┐
│      🤖 AI简历分析助手                   │
├─────────────────────────────────────────┤
│  [姓名输入]                              │
│  ┌──────────────┐ ┌──────────────┐       │
│  │  简历内容    │ │  职位描述    │       │
│  │              │ │              │       │
│  │              │ │              │       │
│  └──────────────┘ └──────────────┘       │
│  [         开始分析         ]            │
├─────────────────────────────────────────┤
│  📊 分析结果                             │
│  ┌────┐                                 │
│  │ 85 │  张三 - 🌟 高度匹配              │
│  └────┘                                 │
│  ✅ 已匹配: Python, Flask, MySQL...     │
│  ❌ 缺失: Docker, React...              │
│  💡 建议: 建议补充Docker相关经验         │
└─────────────────────────────────────────┘
```

## 💡 扩展方向

- [ ] **Ollama集成** - 使用本地LLM生成更智能的改进建议
- [ ] **PDF解析** - 支持上传PDF简历文件
- [ ] **简历模板** - 提供标准化简历格式
- [ ] **多语言支持** - 中英文简历分析
- [ ] **批量分析** - 一次分析多份简历

## 📚 学习价值

本项目展示了以下技术能力：

1. **Flask Web开发** - RESTful API设计
2. **SQLAlchemy ORM** - 数据库设计与操作
3. **前端工程化** - HTML/CSS/JS完整前端实现
4. **正则表达式** - 文本解析与提取
5. **API设计** - 前后端分离架构

## 👤 作者

**ENDcodeworld**

- GitHub: [@ENDcodeworld](https://github.com/ENDcodeworld)
- 项目地址: [resume-analyzer](https://github.com/ENDcodeworld/resume-analyzer)

## 📄 License

MIT License

---

⭐ 如果这个项目对你有帮助，请给我一个Star！
