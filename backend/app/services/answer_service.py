"""
答案生成服务（模拟实现）
"""
import random
from typing import Tuple, Optional
from app.utils.logger import logger, log_to_database


class AnswerService:
    """答案生成服务类"""
    
    def __init__(self, max_score: float, language: str = "简体中文"):
        self.max_score = max_score
        self.language = language
        
        # 模拟答案库
        self.answer_pool_zh = [
            "根据相关标准和规范，该设计要求符合安全性能指标。",
            "经过分析，建议采用更优化的设计方案以提高效率。",
            "该方案在成本控制和性能平衡方面表现良好。",
            "需要进一步验证该设计在实际应用中的稳定性。",
            "建议参考国际先进标准进行优化改进。",
        ]
        
        self.answer_pool_en = [
            "According to relevant standards and specifications, this design meets safety performance indicators.",
            "After analysis, it is recommended to adopt a more optimized design to improve efficiency.",
            "This solution performs well in terms of cost control and performance balance.",
            "Further verification is needed for the stability of this design in practical applications.",
            "It is recommended to optimize improvements with reference to international advanced standards.",
        ]
    
    def generate_answer(self, question: str, task_id: str) -> Tuple[Optional[str], Optional[float]]:
        """
        生成答案和分数
        返回: (答案, 分数)
        """
        try:
            # 模拟：80%的概率有答案，20%没有答案
            has_answer = random.random() > 0.2
            
            if not has_answer:
                log_to_database(
                    task_id, "INFO", "AnswerService",
                    f"未找到答案",
                    f"问题: {question[:100]}"
                )
                return None, None
            
            # 从答案库随机选择
            answer_pool = self.answer_pool_zh if self.language == "简体中文" else self.answer_pool_en
            answer = random.choice(answer_pool)
            
            # 生成随机分数（0到最高分之间）
            score = round(random.uniform(0.5 * self.max_score, self.max_score), 2)
            
            log_to_database(
                task_id, "INFO", "AnswerService",
                f"生成答案成功",
                f"问题: {question[:100]}, 分数: {score}"
            )
            
            return answer, score
        
        except Exception as e:
            logger.error(f"生成答案失败: {str(e)}")
            log_to_database(task_id, "ERROR", "AnswerService", "生成答案失败", str(e))
            return None, None

