
import re
import logging
from typing import List, Dict, Any, Tuple

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ContentGenerator")

class ContentGenerator:
    """
    Product Content Generator (Commercial Grade)
    专门用于生成高转化率且【零幻觉】的电商产品描述。
    """
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key
        # 事实核查白名单关键词 (基于原 V43 逻辑)
        self.SUSPICIOUS_CLAIMS = ['FDA', 'Certified', 'Medical', 'Doctor', 'Clinically Proven', 'Cure']

    def _validate_content(self, generated_text: str, product_data: Dict[str, Any]) -> Tuple[str, List[str]]:
        """
        事实核查机制 (Fact-Checking)
        防止 AI 幻觉出不存在的认证或功能
        """
        cleaned_text = generated_text
        alerts = []
        
        # 将产品所有原始数据转化为一个大的文本池，用于核对事实
        fact_pool = str(product_data).lower()
        
        for claim in self.SUSPICIOUS_CLAIMS:
            if claim.lower() in generated_text.lower():
                if claim.lower() not in fact_pool:
                    # 如果 AI 生成了声明，但原始数据里没有，则强制拦截/替换
                    alerts.append(f"Hallucination detected: '{claim}' not found in source data.")
                    cleaned_text = re.sub(re.escape(claim), "Quality", cleaned_text, flags=re.IGNORECASE)
        
        return cleaned_text, alerts

    def generate_description(self, product_data: Dict[str, Any], tone: str = "professional") -> Dict[str, Any]:
        """
        模拟 AI 生成流程 (实际环境下会调用 DeepSeek/GPT)
        """
        # 模拟 AI 生成的原始文案 (包含一个幻觉: FDA Certified)
        raw_ai_text = (
            f"Experience the ultimate {product_data.get('title', 'product')}. "
            f"This FDA Certified device ensures the best results for your daily routine. "
            f"Made with {product_data.get('material', 'premium materials')}, it is a must-have."
        )
        
        # 执行事实核查
        final_text, alerts = self._validate_content(raw_ai_text, product_data)
        
        return {
            "original": raw_ai_text,
            "final": final_text,
            "alerts": alerts,
            "status": "Safe" if not alerts else "Corrected"
        }

if __name__ == "__main__":
    generator = ContentGenerator()
    
    # 测试案例：产品数据中并没有提到 FDA
    test_product = {
        "title": "Smart Neck Massager",
        "material": "Medical-grade Silicone",
        "features": ["Heating", "Wireless"]
    }
    
    print(f"Processing: {test_product['title']}")
    result = generator.generate_description(test_product)
    
    print(f"\n[AI Raw Output]: {result['original']}")
    print(f"[Validated Output]: {result['final']}")
    print(f"Status: {result['status']}")
    if result['alerts']:
        print(f"Alerts: {result['alerts']}")
