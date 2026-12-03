# 词汇表索引

＜?...!＞
[领域面引入 domain modeling 指针原话](ORIGINAL-INTENT.md#u129) · [三个 context 各有 GLOSSARY 的原话](ORIGINAL-INTENT.md#u125)

本仓库有三个限界上下文（bounded context），各有独立的 `GLOSSARY.md`；每个项目文件夹另放自己的 `GLOSSARY.md` 和 `AXIOMS.md`。术语属于哪个上下文，写入哪个词汇表，不混放。

| 上下文 | 词汇表 | 管什么 |
|---|---|---|
| 控制面 | [foundation/GLOSSARY.md](foundation/GLOSSARY.md) | 协作、产出、工作流、原话标记、大脑方法论相关的术语 |
| 问题域 | [domain/GLOSSARY.md](domain/GLOSSARY.md) · [公理与定理](domain/AXIOMS.md) | 问题域术语，以及解释问题所需的公理与定理。 |
| 特定正交域 | 各自正交域里的 `GLOSSARY.md`| 域术语，以及解释问题所需的公理与定理。 |
| 实现域 | [src/GLOSSARY.md](src/GLOSSARY.md) 或实现文档所在处的 GLOSSARY · [公理与定理](src/AXIOMS.md) | 代码、模型、数据集、预测技能相关的术语、公理、定理。 |

术语的含义、适用范围或对象关系影响判断时，按 [domain modeling 原文](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md#discuss-concrete-scenarios) 澄清，再按[术语入表原话](foundation/关于内容维护.md#maintenance-principles)写入对应上下文。

术语解决时即时写入，不批量处理。 [domain modeling 原文](https://github.com/mattpocock/skills/blob/main/skills/engineering/domain-modeling/SKILL.md#during-the-session)

＜/?...!＞