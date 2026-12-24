---
name: control-domain-workflow
description: 控制面和领域面的每轮工作流程。新任务、追问或继续当前目标时使用。
disable-model-invocation: true
---

# 控制面和领域面工作流程

＜?...!＞
[工作流程原话](#intent-workflow)

开工说明和交付按[工作流输出模板](references/output-template.md#output-template)组织。

<a id="workflow"></a>
## 主Agent每轮怎么做

**上下文与写入边界。**（完成首次控制面上层学习后）

- **`ORIGINAL-INTENT.md`**：主Agent读写；子Agent不读不写，只收到主Agent摘出的原话原文，去掉锚点、文件指针，不透露原话文档存在，不转述（[为什么这样发](../../../ORIGINAL-INTENT.md#u243)）。
- **`OBJECTIVE.md`、`UNDERSTANDING.md`（含「下一轮主导」）**：主Agent读写；子Agent只读。
- **问题域、实现域和 `src`**：子Agent只访问主Agent授权的范围，并在其中产出；授权范围在开始该问题域工作时一次说明，仅范围变化时更新。
- **领域面**（术语、公理定理、决定、协作规则）：子Agent在问题域工作中按第 0 步即时写回授权正文；主Agent不代写。
- **交接**：主Agent读子Agent的[正交产出文档](../../../foundation/GLOSSARY.md#orthogonal-output-docs)与授权范围内的写回，不要求子Agent另交摘要或汇报；子Agent的核心过程与结果保留在这些文档中。
- **同步时机**：目标或理解有更新时，主Agent通知子Agent读取新版；未变化不重复发送。

0. **即时写回领域面。** 子Agent在问题域工作过程中出现术语、问题域解释、决定或可复用规则时，即时按[写回位置](references/output-template.md#write-back)写入主Agent授权的问题域正文，不攒到本轮结束（参考matt的领域建模）。主Agent自己探索到好的引导词（控制面GLOSSARY）和高层语义时，同样即时写入对应正文。第三步不要向子AGENT透露第三步的原文，不要让他找到这个工作流，上层框架对子Agent是透明的，子Agent是工作流的执行者，你把这里的上下文指针里面的东西以提示词的方式传给子Agent，让它实际执行里面和这里的提示词。
1. **主Agent同步原话。** 同步用户当前新原话到原话文档（新原话含有领域面控制面问题域实现域的问题或者追问时，信息很少则不写），以＜!!＞写入[原话文档](../../../ORIGINAL-INTENT.md#intent-purpose)。
2. **主Agent完成问题域分析，更新目标与理解。** 目标有变化时由主Agent对照完整原话同步[项目目标](../../../OBJECTIVE.md)。主Agent基于原话、目标和领域面，从用户的问题域而非实现域出发，完成问题域分析（问题域问题读问题域领域面，实现域问题读问题域和实现域领域面），将这轮形成或修正的理解写入[问题域理解](../../../UNDERSTANDING.md#problem-understanding)。
3. **主Agent控制子Agent用交流内核找断裂处。** 主Agent把本轮相关的原话原文和当前任务交给子Agent；主Agent进入大脑的工作流程【1】【2】【3】，[【1】【2】【3】原文](../../../foundation/communication-core.md#交流方法原话)。主AGENT需要把这段提示词移植到子AGENT提示词中去跑（一般是【1】或者【1】【2】 或者【1】【2】【2】...或者 【1】【2】【3】【3】【3】...，这个提示词是可以复用的多轮反馈循环提示词），按工作流程原话选组合。每次追加【2】或【3】都以上一次所得为基础。内核结果可以参考[输出模板](references/output-template.md#output-template)。子Agent按交流内核做多轮反馈；主Agent阅读这些文档，有新增或修正时更新[问题域理解](../../../UNDERSTANDING.md#problem-understanding)，再决定是否进入下一步。
4. **主Agent控制子Agent走本轮入口，继续推进。** 主Agent从[本轮入口](../../../foundation/关于所有的产出.md#output-entrances)选择解决问题的做法并交给子Agent；子Agent按本轮入口产出正交文档与结果。主Agent阅读这些产出，有新增或修正时更新[问题域理解](../../../UNDERSTANDING.md#problem-understanding)，再把结果按[知识同步入口](../../../foundation/communication-core.md#knowledge-sync)交给用户，并以目标、新理解、已同步的结果和用户当前问题继续推进。
5. **主Agent即时核查子Agent的产出是否符合上层控制面。** 核查输出只指控制面条目和位置，不给问题域改法。主Agent直接读子Agent的正交产出文档和写回，可在子Agent执行中查看这些文档，交付前必须通过核查。主Agent发现新的控制面断裂处时，回到第 2 步核对后再接回本轮入口。循环回退时由主Agent控制。核对子Agent本次动作和产出是否符合大脑方法论以及回答问题域在控制面层面所需的前文一切内容（大脑方法论，或经过了关于所有产出，问题域优先等一切控制面上层内容）
6. **主Agent核对产出，写主导并交付。** 主Agent按[目标对齐原话](../../../OBJECTIVE.md#goal-alignment)核对子Agent产出，逐条对照该原话列出的要求，未满足的项回到第 3 步补齐。主Agent交付按[输出模板](references/output-template.md#output-template)来。主Agent将下一件要做的事更新到[主导栏目](../../../UNDERSTANDING.md#leadership)，供下一轮接着做。用户追问时，本轮交付到此结束；追问作为下一轮的新原话，从第 1 步重新开始，并用【2】重构上一轮受影响的解释。 ＜/?...!＞


<a id="write-back-locations"></a>
mermaid展示了workflow的一个工作流程
mermaid节点的相关内容被定义为一个动作
```mermaid
flowchart TD
    subgraph MAIN["主 Agent"]
        M1["1 同步原话<br/>新原话写入 ORIGINAL-INTENT"]
        M2["2 完成问题域分析<br/>写/更新 OBJECTIVE 与 UNDERSTANDING"]
        M3["筛原话、派发当前步<br/>原话节选 + 当前任务；授权范围开始时给一次"]
        M4["读正交产出<br/>仅在新增或修正时写/更新 UNDERSTANDING"]
        M4R{"有更新或下一步？"}
        M5["5 控制面核查<br/>读正交产出与写回"]
        M6["6 目标对齐、写主导并交付<br/>主 Agent 核对产出并写主导栏"]
    end

    subgraph SUB["子 Agent"]
        S3["3 交流内核找断裂处<br/>【1】/【1】+【2】/【1】+【2】+【3】按需多轮反馈"]
        S4["4 走本轮入口<br/>在授权范围内产出正交文档/结果"]
    end

    subgraph WRITE["0 即时写回面"]
        direction LR
        W["0 即时写回"]
        W1["术语 → GLOSSARY"]
        W2["公理定理 → AXIOMS"]
        W3["决定 → ADR"]
        W4["协作规则 → 协作收获"]
        W5["基于框架得到的其他正交产出文档"]
    end

    R["内核派发原文规则<br/>【2】正文给【1】【2】全文<br/>【3】正文给【1】【2】【3】全文<br/>每次独立一次对话"]
    Q["用户追问？"]
    E["本轮结束"]

    %% ===== 主流程 =====
    M1 --> M2
    M2 --> M3
    M3 -->|"本轮原话原文 + 当前任务"| S3
    S3 -->|"正交产出"| M4
    M4 --> M4R
    M4R -->|"需内核找断裂"| S3
    M4R -->|"可直接走入口"| S4
    M4R -->|"本轮产出完成"| M5
    S4 -->|"正交产出可读"| M4
    M5 -->|"符合"| M6

    %% ===== 控制面回退 =====
    M5 -.->|"控制面断裂：回第 2 步核对"| M2
    M5 -.->|"核对后接回本轮入口"| S4

    %% ===== 目标对齐未满足回补（第 6 步）=====
    M6 -.->|"未满足的项：回第 3 步补齐"| S3

    %% ===== 规则注入 + 写回 =====
    R -.-> S3
    M1 -.-> W
    S3 -.-> W
    S4 -.-> W
    M6 -.-> W
    W --> W1
    W --> W2
    W --> W3
    W --> W4
    W --> W5

    %% ===== 追问分流 =====
    M6 --> Q
    Q -->|"是：追问作为下一轮新原话，从第 1 步重开，并用【2】重构受影响解释"| M1
    Q -->|"否"| E

    %% ===== 深色背景线条 =====
    linkStyle 0,1,2,4,5,6,7,9,23,24,25 stroke:#e6e6e6,stroke-width:1.8px
    linkStyle 3,8 stroke:#5dade2,stroke-width:2.2px
    linkStyle 10,11 stroke:#ff6b6b,stroke-width:2.2px,stroke-dasharray:6 4
    linkStyle 12 stroke:#ffa500,stroke-width:2.2px,stroke-dasharray:6 4
    linkStyle 13 stroke:#b39ddb,stroke-width:1.8px,stroke-dasharray:4 4
    linkStyle 14,15,16,17 stroke:#bdbdbd,stroke-width:1.5px,stroke-dasharray:4 4
    linkStyle 18,19,20,21,22 stroke:#9e9e9e,stroke-width:1.4px

    %% ===== 深色底 + 亮字 =====
    classDef mainNode fill:#1e2a38,stroke:#5dade2,stroke-width:1.5px,color:#e6f0fa;
    classDef subNode fill:#1e3320,stroke:#66bb6a,stroke-width:1.5px,color:#e8f5e9;
    classDef decision fill:#3a3018,stroke:#f0c419,stroke-width:1.5px,color:#fff8e1;
    classDef writeNode fill:#2a2a2a,stroke:#9e9e9e,stroke-width:1.2px,color:#e0e0e0;
    classDef ruleNode fill:#2c2338,stroke:#b39ddb,stroke-width:1.2px,color:#ede7f6;
    classDef endNode fill:#3a1f1f,stroke:#ff6b6b,stroke-width:1.2px,color:#ffebee;

    class M1,M2,M3,M4,M5,M6 mainNode;
    class S3,S4 subNode;
    class M4R,Q decision;
    class W,W1,W2,W3,W4,W5 writeNode;
    class R ruleNode;
    class E endNode;
```

## 文内原话参考（In-file reference）

＜?...!＞
[Matt 的 In-file reference 定义](../../../foundation/skills/mattpocock/writing-for-agents/SKILL.md#information-hierarchy)
＜/?...!＞

<a id="intent-workflow"></a>

＜!!＞
工作流程:同步用户当前新原话到原话文档,基于领域面 目标 原话,从用户问题域而非实现域出发,同步成自己的理解,然后进入大脑的工作流程【1】【2】【3】（也就是AI需要把这段提示词移植到我的用户提示词中去跑），在得到的结果基础上进行分析断裂处直到我不再追问，【1】【2】【3】中我应该写过一般是【1】或者【1】【2】 或者【1】【2】【2】...或者 【1】【2】【3】【3】【3】... 然后给出得到的内容用本轮入口知识同步给我,这个过程中可能在断裂处动态发现领域面的GLOSSARY和ADR,并使用重构更新问题域理解，然后以新理解和同步的知识和用户的当前问题为基准继续工作,寻找用户的追问或者提问的断裂处再进入本轮入口来解决问题，进入以后又能再次发现GLOSSARY和ADR并返回用户目标解决进展,当前用户问题的解答,下一步主导计划,修正理解里面的主导栏目作为下一步主导的入口 把这个工作流程固定下来作为控制面和领域面skill
＜/!!＞

<a id="intent-reconstruction"></a>

＜!!＞
根据模板你其实可以发现。通过交流核心的一得到的东西。可能有。术语公理定理，术语其实和领域建模是异曲同工同工的公理。定理其实也和adr比较相似，但是它是面向向用户解释的问题域的。然后重构其实和matt的垂直切片是差不多的，所以我说有时候不要回答我的问题，而是庞大体系或者重构体系所以大脑工作流程执行过程中会产生很多可以写入到控制面的内容。和领域面的内容。这样庞大体系的过程中，就不会出现。体系无限庞大的问题。并且庞大体系的过程中也会产出一些新的东西。并做一些内容维护。其实整个控制面的所有东西都是紧密关联的
＜/!!＞

＜!!＞
修改控制面上层骨架需要我审核。
＜/!!＞
