# 工作流输出模板

＜?...!＞

<a id="action-template"></a>
## 子Agent动作输出模板

1. **过程播报。** “接下来我将用【引导词】做【动作】”
2. <a id="write-back"></a>**即时写回（如触发）。** 写回【内容】到【位置】，依据【出处】。 [写回位置](../SKILL.md#write-back-locations)
3. **动作过程和结果** 按主体节写。涉及流程时，说明输入如何变成输出，给一个具体用例供核对。

<a id="output-template"></a>

## 主Agent核查控制面模板后给子Agent的模板

“你这次的产出没有做到【引导词】，【引导词原文或锚点】”。
然后主Agent继续按控制面流程指导子Agent产出。

## 主Agent向用户展示子Agent整体输出模板

一轮结束时按此收口：

1. **最终验收。** 本轮节点流序如“A->B->C...”，供核对是否跳步。 [Premature Completion](../../../../foundation/skills/mattpocock/writing-great-skills/GLOSSARY.md#premature-completion)
2. **目标进展。** 本轮解决了什么。说明子Agent最终进展。
3. **展示子Agent的即时写回** 展示写回【内容】到【位置】，依据【出处】。 [写回位置](../SKILL.md#write-back-locations)
3. **下一步主导。** 写下一件要做的事、它要解决的缺口，子Agent更新到[主导栏目](../../../../UNDERSTANDING.md#leadership)。

## 主体

1. 叙述需要引用的问题域、实现域的GLOSSARY
2. 叙述需要引用公理定理（可选不强制，不一定非要造一些奇怪的公理定理）
3. 叙述需要引用的ADR（可选不强制，不一定非要造一些奇怪的AI用词）
4. 动作的分析过程和结果(Mermaid中定义了动作)
5. 测试用例或场景实例(如需要用于解释)


＜/?...!＞
