
# ✍️ Product Content Generator / 电商详情页智能生成器

**English: Zero-Hallucination AI copywriting for high-converting product descriptions.**
**中文：零幻觉 AI 文案生成，打造高转化率的产品详情页。**

---

## 🚀 Why this tool? / 为什么需要此工具？

**English:**
Most AI writers suffer from "Hallucinations"—they invent certifications (e.g., "FDA Approved") or features that the product doesn't actually have. This leads to:
- ❌ **Legal Risks**: False advertising claims.
- ❌ **Customer Distrust**: High return rates when reality doesn't match the description.
- ❌ **Platform Bans**: Being flagged for deceptive practices.

**中文：**
大多数 AI 写手都存在“幻觉”问题——它们会凭空捏造认证（例如“FDA 认证”）或产品并不具备的功能。这会导致：
- ❌ **法律风险**：虚假广告声明。
- ❌ **客户信任危机**：实物与描述不符导致高退货率。
- ❌ **平台封禁**：因欺诈性描述被平台警告或封店。

**This tool implements a "Fact-Checking Layer" that cross-references AI output with original product specs to ensure 100% honesty.**
**本工具实现了一层“事实核查层”，将 AI 生成的内容与原始产品规格进行交叉比对，确保 100% 的真实性。**

---

## ✨ Key Features / 核心特性

- **Zero-Hallucination Engine / 零幻觉引擎**: Automatically detects and removes unverified claims (e.g., fake certifications) not present in the source data. / 自动检测并移除源数据中不存在的未经证实声明（如虚假认证）。
- **Fact-Pool Validation / 事实池校验**: Cross-references AI-generated text against a pool of original product attributes. / 将 AI 生成的文本与原始产品属性池进行实时比对。
- **Conversion-Oriented Tone / 转化率导向**: Balances professional authority with persuasive copywriting to increase CVR. / 在专业权威感与说服力文案之间取得平衡，提升转化率 (CVR)。
- **Safe-to-Publish Workflow / 安全发布流程**: Provides a clear "Alert Log" of what was corrected, giving the human editor full control. / 提供清晰的“拦截日志”，记录所有修正内容，确保人类审核员拥有最终控制权。

## 🛠️ Quick Start / 快速上手

```python
from content_generator import ContentGenerator

generator = ContentGenerator()
product_data = {"title": "Smart Massager", "material": "Silicone"}
result = generator.generate_description(product_data)

print(result['final']) 
# Output: "...This Quality device ensures the best results..." 
# (Instead of "FDA Certified")
```

## 💼 Business Value / 商业价值

**English:**
For large-scale dropshipping or brand stores, this tool ensures:
1. **Absolute Safety**: Zero risk of legal issues due to AI-generated false claims.
2. **Consistency**: Maintains a unified brand voice across thousands of SKUs.
3. **Scalability**: Generate 1,000+ honest, high-quality descriptions in minutes.

**中文：**
对于大规模一件代发或品牌店，本工具确保：
1. **绝对安全**：完全消除 AI 虚假声明导致的法律风险。
2. **品牌统一**：在数千个 SKU 中维持统一且专业的品牌语调。
3. **规模化生产**：在几分钟内生成数千条真实且高质量的描述。

---
*Part of the Ecommerce Intelligence Suite.*
*电商情报套件系列工具。*
