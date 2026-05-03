"""
AI简历分析助手 - 核心应用
功能：简历解析、JD匹配、技能评估、面试建议
技术栈：Flask + SQLAlchemy + Ollama本地LLM
"""

from flask import Flask, render_template, request, jsonify
from sqlalchemy import create_engine, Column, Integer, String, Text, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os
import re
from parser import ResumeParser
from matcher import JDMatcher

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB

# 数据库配置（SQLite，轻量级首选）
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_URL = f"sqlite:///{os.path.join(BASE_DIR, 'resume_analyzer.db')}"
engine = create_engine(DATABASE_URL, echo=False)
Base = declarative_base()
Session = sessionmaker(bind=engine)


class ResumeAnalysis(Base):
    """简历分析记录表"""
    __tablename__ = 'resume_analyses'
    
    id = Column(Integer, primary_key=True)
    candidate_name = Column(String(100))
    resume_text = Column(Text)
    jd_text = Column(Text)
    match_score = Column(Float)
    skill_match = Column(Text)
    suggestions = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'candidate_name': self.candidate_name,
            'match_score': self.match_score,
            'skill_match': self.skill_match,
            'suggestions': self.suggestions,
            'created_at': self.created_at.isoformat()
        }


# 初始化数据库
Base.metadata.create_all(engine)


@app.route('/')
def index():
    """首页"""
    return render_template('index.html')


@app.route('/api/analyze', methods=['POST'])
def analyze_resume():
    """
    简历分析API
    请求体：{
        "resume_text": "简历内容",
        "jd_text": "职位描述",
        "candidate_name": "候选人姓名"
    }
    """
    data = request.get_json()
    
    resume_text = data.get('resume_text', '')
    jd_text = data.get('jd_text', '')
    candidate_name = data.get('candidate_name', 'Anonymous')
    
    if not resume_text or not jd_text:
        return jsonify({'error': '简历和JD内容不能为空'}), 400
    
    # 解析简历
    parser = ResumeParser()
    resume_info = parser.parse(resume_text)
    
    # JD匹配
    matcher = JDMatcher()
    match_result = matcher.analyze(resume_info, jd_text)
    
    # 保存到数据库
    session = Session()
    analysis = ResumeAnalysis(
        candidate_name=candidate_name,
        resume_text=resume_text,
        jd_text=jd_text,
        match_score=match_result['overall_score'],
        skill_match=str(match_result['skill_gaps']),
        suggestions=match_result['suggestions']
    )
    session.add(analysis)
    session.commit()
    result = analysis.to_dict()
    session.close()
    
    return jsonify({
        'status': 'success',
        'data': {
            **result,
            'resume_info': resume_info,
            'match_detail': match_result
        }
    })


@app.route('/api/history', methods=['GET'])
def get_history():
    """获取历史分析记录"""
    session = Session()
    analyses = session.query(ResumeAnalysis).order_by(
        ResumeAnalysis.created_at.desc()
    ).limit(50).all()
    result = [a.to_dict() for a in analyses]
    session.close()
    return jsonify({'status': 'success', 'data': result})


@app.route('/api/health', methods=['GET'])
def health_check():
    """健康检查"""
    return jsonify({
        'status': 'healthy',
        'version': '1.0.0',
        'timestamp': datetime.utcnow().isoformat()
    })


if __name__ == '__main__':
    # 确保上传目录存在
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    
    # 生产环境应使用Gunicorn
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    )
