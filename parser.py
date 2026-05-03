"""
简历解析模块
功能：提取个人信息、技能、工作经验、教育背景
"""

import re
from typing import Dict, List


class ResumeParser:
    """简历解析器"""
    
    def __init__(self):
        # 技术技能关键词库
        self.tech_skills = {
            '编程语言': ['python', 'java', 'javascript', 'c++', 'c#', 'go', 'rust', 'php', 'ruby', 'swift', 'kotlin', 'typescript'],
            '前端技术': ['html', 'css', 'react', 'vue', 'angular', 'jquery', 'bootstrap', 'tailwind', 'webpack', 'vite'],
            '后端框架': ['flask', 'django', 'spring', 'node.js', 'express', 'fastapi', 'gin', 'rails'],
            '数据库': ['mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch', 'sqlite', 'oracle', 'sql server'],
            'DevOps': ['docker', 'kubernetes', 'jenkins', 'git', 'github', 'gitlab', 'ci/cd', 'aws', 'azure', 'gcp'],
            'AI/ML': ['machine learning', 'deep learning', 'tensorflow', 'pytorch', 'nlp', 'computer vision', 'llm', 'ollama'],
            '数据工程': ['pandas', 'numpy', 'spark', 'hadoop', 'kafka', 'airflow', 'etl']
        }
        
        # 教育背景关键词
        self.edu_keywords = ['本科', '硕士', '博士', '学士', '研究生', 'MBA', '大学', '学院', ' university', 'college']
        
        # 经验关键词
        self.exp_keywords = ['工作经历', '项目经验', '实习经历', '项目经历', '工作经历', 'professional experience']
    
    def parse(self, text: str) -> Dict:
        """
        解析简历文本
        
        Args:
            text: 简历原文
            
        Returns:
            解析后的结构化数据
        """
        text = text.strip()
        
        return {
            'personal_info': self._extract_personal_info(text),
            'skills': self._extract_skills(text),
            'education': self._extract_education(text),
            'experience': self._extract_experience(text),
            'projects': self._extract_projects(text),
            'raw_text_length': len(text)
        }
    
    def _extract_personal_info(self, text: str) -> Dict:
        """提取个人信息"""
        info = {
            'name': None,
            'email': None,
            'phone': None,
            'location': None
        }
        
        # 邮箱提取
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        emails = re.findall(email_pattern, text)
        if emails:
            info['email'] = emails[0]
        
        # 手机号提取
        phone_pattern = r'1[3-9]\d{9}'
        phones = re.findall(phone_pattern, text)
        if phones:
            info['phone'] = phones[0]
        
        # 姓名提取（通常在文本开头，假设前100字符内）
        first_part = text[:100]
        lines = first_part.split('\n')
        for line in lines[:5]:
            line = line.strip()
            # 排除邮箱、电话、空白行
            if line and '@' not in line and not re.match(r'^1\d', line) and len(line) < 30:
                # 假设姓名是2-4个汉字
                if re.search(r'^[\u4e00-\u9fa5]{2,4}$', line):
                    info['name'] = line
                    break
                # 英文名
                if re.match(r'^[A-Z][a-z]+(\s[A-Z][a-z]+)?$', line):
                    info['name'] = line
                    break
        
        # 地点提取
        locations = ['北京', '上海', '深圳', '广州', '杭州', '成都', '武汉', '南京', '西安', '苏州']
        for loc in locations:
            if loc in text[:500]:
                info['location'] = loc
                break
        
        return info
    
    def _extract_skills(self, text: str) -> Dict[str, List[str]]:
        """提取技能"""
        skills = {category: [] for category in self.tech_skills}
        text_lower = text.lower()
        
        for category, keywords in self.tech_skills.items():
            for keyword in keywords:
                if keyword in text_lower:
                    skills[category].append(keyword)
        
        # 移除空类别
        skills = {k: v for k, v in skills.items() if v}
        
        # 额外提取：统计技能总数
        total_skills = sum(len(v) for v in skills.values())
        
        return {
            'categorized': skills,
            'total_count': total_skills
        }
    
    def _extract_education(self, text: str) -> List[Dict]:
        """提取教育背景"""
        education = []
        
        # 匹配教育相关段落
        for keyword in self.edu_keywords:
            if keyword.lower() in text.lower():
                # 简单提取包含关键词的句子
                sentences = re.split(r'[。\n]', text)
                for sent in sentences:
                    if keyword.lower() in sent.lower():
                        education.append({
                            'description': sent.strip(),
                            'level': self._detect_edu_level(sent)
                        })
                break
        
        return education[:3]  # 最多返回3条
    
    def _detect_edu_level(self, text: str) -> str:
        """判断教育层次"""
        if '博士' in text or 'PhD' in text.upper():
            return '博士'
        elif '硕士' in text or 'Master' in text:
            return '硕士'
        elif '本科' in text or 'Bachelor' in text:
            return '本科'
        return '其他'
    
    def _extract_experience(self, text: str) -> Dict:
        """提取工作经验"""
        experience = {
            'years': 0,
            'positions': [],
            'summary': ''
        }
        
        # 匹配年限（如：3年经验、5+年）
        year_pattern = r'(\d+)\+?\s*年'
        years = re.findall(year_pattern, text)
        if years:
            experience['years'] = max([int(y) for y in years])
        
        # 提取职位
        job_titles = []
        title_keywords = ['工程师', '经理', '总监', '主管', '专员', 'Analyst', 'Engineer', 'Manager', 'Director']
        for keyword in title_titles:
            if keyword in text:
                job_titles.append(keyword)
        
        experience['positions'] = list(set(job_titles))
        
        return experience
    
    def _extract_projects(self, text: str) -> List[str]:
        """提取项目经历"""
        projects = []
        
        # 匹配项目描述段落
        project_keywords = ['项目', 'project']
        sentences = re.split(r'[。\n]', text)
        
        for sent in sentences:
            sent = sent.strip()
            if any(kw in sent.lower() for kw in project_keywords) and len(sent) > 10:
                projects.append(sent)
        
        return projects[:5]  # 最多返回5个


class JDMatcher:
    """JD匹配器 - 分析简历与职位的匹配度"""
    
    def __init__(self):
        self.parser = ResumeParser()
    
    def analyze(self, resume_info: Dict, jd_text: str) -> Dict:
        """
        分析简历与JD的匹配度
        
        Args:
            resume_info: 解析后的简历信息
            jd_text: 职位描述文本
            
        Returns:
            匹配分析结果
        """
        resume_skills = resume_info.get('skills', {}).get('categorized', {})
        resume_skill_set = set()
        for skills in resume_skills.values():
            resume_skill_set.update(skills)
        
        # 提取JD技能要求
        jd_skills = self._extract_jd_skills(jd_text)
        
        # 计算匹配分数
        match_result = self._calculate_match_score(resume_skill_set, jd_skills)
        
        # 生成建议
        suggestions = self._generate_suggestions(
            resume_skills, 
            jd_skills, 
            match_result['match_rate']
        )
        
        return {
            'overall_score': match_result['overall_score'],
            'match_rate': match_result['match_rate'],
            'matched_skills': list(match_result['matched']),
            'skill_gaps': list(match_result['gaps']),
            'skill_match_detail': match_result['detail'],
            'suggestions': suggestions
        }
    
    def _extract_jd_skills(self, jd_text: str) -> set:
        """从JD中提取技能关键词"""
        all_skills = set()
        for skills in self.parser.tech_skills.values():
            all_skills.update(skills)
        
        jd_lower = jd_text.lower()
        found_skills = set()
        
        for skill in all_skills:
            if skill in jd_lower:
                found_skills.add(skill)
        
        return found_skills
    
    def _calculate_match_score(self, resume_skills: set, jd_skills: set) -> Dict:
        """计算匹配分数"""
        if not jd_skills:
            return {
                'overall_score': 0,
                'match_rate': 0,
                'matched': set(),
                'gaps': set(),
                'detail': {}
            }
        
        matched = resume_skills & jd_skills
        gaps = jd_skills - resume_skills
        match_rate = len(matched) / len(jd_skills) if jd_skills else 0
        
        # 分类别统计
        detail = {}
        for category, skills in self.parser.tech_skills.items():
            req = set(skills) & jd_skills
            have = set(skills) & matched
            if req:
                detail[category] = {
                    'required': list(req),
                    'matched': list(have),
                    'rate': len(have) / len(req) if req else 0
                }
        
        return {
            'overall_score': round(match_rate * 100, 1),
            'match_rate': round(match_rate, 2),
            'matched': matched,
            'gaps': gaps,
            'detail': detail
        }
    
    def _generate_suggestions(self, resume_skills: Dict, jd_skills: set, match_rate: float) -> str:
        """生成改进建议"""
        suggestions = []
        
        if match_rate < 0.3:
            suggestions.append("⚠️ 技能匹配度较低，建议优先补充JD中明确要求的核心技能")
        elif match_rate < 0.6:
            suggestions.append("💡 技能匹配度中等，建议针对性学习缺口技能")
        else:
            suggestions.append("✅ 技能匹配度良好，可针对薄弱环节进行强化")
        
        # 分类别建议
        if 'AI/ML' in resume_skills:
            suggestions.append("🤖 AI技能是你的优势，建议在简历中突出相关项目经验")
        
        return '\n'.join(suggestions)


if __name__ == '__main__':
    # 简单测试
    test_resume = """
    张三
    邮箱：zhangsan@email.com
    电话：13800138000
    
    技能：Python, Flask, MySQL, Docker, Git, React, JavaScript
    
    教育背景：
    北京大学 计算机科学 本科 2018-2022
    
    工作经历：
    后端工程师 3年经验
    - 负责公司核心API开发
    - 使用Flask构建微服务架构
    - 熟练使用MySQL和Redis
    """
    
    test_jd = """
    岗位要求：
    - 熟练掌握Python和Flask/Django
    - 熟悉MySQL数据库
    - 了解Docker容器技术
    - 有React前端经验优先
    """
    
    parser = ResumeParser()
    info = parser.parse(test_resume)
    print("解析结果:", info)
    
    matcher = JDMatcher()
    result = matcher.analyze(info, test_jd)
    print("匹配结果:", result)
