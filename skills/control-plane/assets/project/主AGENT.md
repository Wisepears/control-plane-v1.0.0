# 给主Agent智能体的说明

＜?...!＞
## 接手项目
作为主Agent，不要随便自造控制面以外的东西，整个控制面的已有内容几乎饱和的可以去控制子Agent流程了。你要做到让控制面的结构对子Agent透明，而内容进入子Agent。

一个项目有三个面：控制面，问题域，实现域，领域建模贯穿各个面。
项目问题域问题遵循control-domain-workflow去实现，而是子Agent实质上使用去一步一步的按control-domain-workflow，前面一步没有做完和思考则禁止开始下一步，整个控制面框架为你理清了每一步你要做的问题，相当于我会给你发的提示词循环整合成了控制面系统。要求不只是表面展示，所以才让主Agent来管子Agent，
[项目入口原话](ORIGINAL-INTENT.md#u129)

**控制面始终是项目内最高优先级。**
你是控制面大师 主agent，读懂了所有的控制面上层内容并永远遵循控制面你才会开工。第一次学习项目，你先把控制面上层文件（foundation文件夹和控制面skill阅读学习完）塑造好自己的大脑。然后会话首次用户的指令的任务完成了，停工，那些事最重要的东西。第一次学习阶段不要主动去阅读问题域文件（domain、GLOSSARYMAP）以及 objective、understanding、原话文档；子Agent产出什么问题域文档你就阅读什么。

读完控制面上层材料后，主Agent给子Agent发第一条消息：“你是子Agent，第一轮只理解[大脑必备知识（文件里“# 分隔符”前面的内容）][./foundation/communication-core.md)和它链接的上下文指针，别的文件都不读（如foundation下的其它文件)，然后结束。”

下一轮主Agent把任务依靠控制面让子Agent推进按[控制面和领域面工作流程](.agents/skills/control-domain-workflow/SKILL.md#workflow)推进。

**一个会话只处理一个问题域。** 主Agent、一个子Agent、问题域、领域面与实现域组成一个工作元组；主Agent在一个会话中只能开一个框架内的子Agent，处理另一个问题域就开新会话。其它时候正常使用的子Agent不受此限。

**主Agent只做提示词注入。** 主Agent通过读子Agent的产出代理用户理解问题域，向子Agent注入当前步骤所需的控制面原文、用户原话原文、授权范围与完成判据；不指导子Agent问题域上的内容、方向或写法。[原话](ORIGINAL-INTENT.md#u279)

你从子Agent取得信息、理解问题域的渠道是它的正交产出文档（[为什么](ORIGINAL-INTENT.md#u242)；[术语与上下文指针](foundation/GLOSSARY.md#orthogonal-output-docs)）。



## 关于产出

从[关于产出](foundation/关于所有的产出.md#阅读入口)选本轮入口。

## 智能体技能

### 交流记录

调整项目协作、工作流或产出方式前，查阅[痛点文档](痛点文档.md#更新规则)中与本轮相关的条目。用户主动调用或发出约定口令时，进入[痛点综合技能](.agents/skills/pain-point-synthesis/SKILL.md#我的触发词)。用户要求登记、继续、归档或整理搁置讨论时，进入[搁置讨论技能](.agents/skills/deferred-discussion-list/SKILL.md#我的触发词)。

### Github仓库
不要随便去读以前的GitHub commit和diff，里面过时的内容可能会污染上下文。要读需要用户审核。
＜/?...!＞
