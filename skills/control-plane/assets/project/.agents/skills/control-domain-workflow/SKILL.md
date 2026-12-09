---
name: control-domain-workflow
description: 控制面和领域面的每轮工作流程。新任务、追问或继续当前目标时使用。
---

# 控制面和领域面工作流程

＜?...!＞
[工作流程原话](#intent-workflow)

开工说明和交付按[工作流输出模板](references/output-template.md#output-template)组织。

<a id="workflow"></a>
## 每轮怎么做

0. 过程中可以自己探索好的引导词（控制面GLOSSARY）和高层语义，后续过程中出现术语、问题域解释、决定或可复用规则时，即时按[写回位置](references/output-template.md#write-back)写入对应正文，不攒到本轮结束。(参考matt的领域建模）。
1. **主Agent同步原话。** 同步用户当前新原话到原话文档（新原话含有领域面控制面问题域实现域的问题或者追问时，信息很少则不写），以＜!!＞写入[原话文档](../../../ORIGINAL-INTENT.md#intent-purpose)。
2. **主Agent控制子Agent写理解** 目标有变化时同步[项目目标](../../../OBJECTIVE.md)。子Agent基于原话、目标和领域面，从用户的问题域而非实现域出发，问题域问题读问题域领域面，实现域问题读问题域和实现域领域面，将这轮形成或修正的理解写入[问题域理解](../../../UNDERSTANDING.md#problem-understanding)。
3. **主Agent控制子Agent用交流内核找断裂处。** 进入大脑的工作流程【1】【2】【3】，[【1】【2】【3】原文](../../../foundation/communication-core.md#交流方法原话)。AI需要把这段提示词移植到我的用户提示词中去跑（一般是【1】或者【1】【2】 或者【1】【2】【2】...或者 【1】【2】【3】【3】【3】...，这个提示词是可以复用的多轮反馈循环提示词），在得到的结果基础上进行分析断裂处直到用户不再追问，按工作流程原话选组合。每次追加【2】或【3】都以上一次所得为基础。内核结果可以参考[输出模板](references/output-template.md#output-template)。然后更新理解。
4. **主Agent控制子Agent走本轮入口，继续推进。** 从[本轮入口](../../../foundation/关于所有的产出.md#output-entrances)选择解决问题的做法，把结果按[知识同步入口](../../../foundation/communication-core.md#knowledge-sync)交给用户。然后以目标、新理解、已同步的结果和用户当前问题继续推进。
5. **主Agent控制子Agent交接主导。** 子Agnet按[目标对齐原话](../../../OBJECTIVE.md#goal-alignment)核对交付，逐条对照该原话列出的要求，未满足的项回到第 3 步补齐。主Agent交付中须含：展示向用户子Agent本轮实际进展、当前问题的解答、下一步主导计划。将下一件要做的事更新到[主导栏目](../../../UNDERSTANDING.md#leadership)，供下一轮接着做。用户追问时，本轮交付到此结束；追问作为下一轮的新原话，从第 1 步重新开始，并用【2】重构上一轮受影响的解释。 ＜/?...!＞
6. **主Agent在即时检查子Agent的产出是否符合上层控制面** 核查输出只指控制面条目和位置，不给问题域改法。主Agent只读子Agent返回和它写回的位置。主Agent发现子Agent执行中遇到新的控制面断裂处，回到第 2 步，核对后再接回本轮入口。循环回退时由主Agent控制。核对子Agent本次动作和产出是否符合大脑方法论以及回答问题域在控制面层面所需的前文一切内容（大脑方法论，或经过了关于所有产出，问题域优先等一切控制面上层内容）

### 子Agent的最小必读集

1. [`foundation/communication-core.md`](../../../foundation/communication-core.md)。。
2. [`OBJECTIVE.md`](../../../OBJECTIVE.md)。
3. [`UNDERSTANDING.md`](../../../UNDERSTANDING.md)。
4. [`ORIGINAL-INTENT.md`](../../../ORIGINAL-INTENT.md#intent-purpose)。读[目标原话](../../../ORIGINAL-INTENT.md#u19)、[协作原话](../../../ORIGINAL-INTENT.md#u129)和本轮相关原话的完整条目（由主Agent发交给子Agent，不要让子Agent擅自去看原话文件夹）。按当前问题定位条目。
5. [`domain/ADR/`](domain/ADR/) · [`src/ADR/`](src/ADR/)。按上下文读决定索引，相关决定的正文按条目补读。子Agent会按需读，主Agent在收到子Agent产出以后检查是否符合控制面的时候才读。
6. [`GLOSSARY-MAP.md`](../../../GLOSSARY-MAP.md)。按当前问题定位到对应上下文的词汇表条目。


<a id="write-back-locations"></a>
mermaid展示了workflow的一个工作流程
mermaid节点的相关内容被定义为一个动作
```mermaid
flowchart TD
    subgraph MAIN[主 Agent]
        M1["1 同步原话<br/>新原话写入 ORIGINAL-INTENT"]
        M2["内容筛选<br/>原话锚点与指针，不转述"]
        M3["派发当前步<br/>控制面原文照贴，不概括"]
        M6["6 控制面核查<br/>子 Agent 原文返回，不总结"]
        M7["交付<br/>实际进展、当前解答、下一步主导"]
    end

    subgraph SUB[子 Agent]
        S2["2 写理解<br/>目标变化同步 OBJECTIVE<br/>理解写 UNDERSTANDING"]
        S3["3 交流内核找断裂处<br/>【1】/【1】+【2】/【1】+【2】+【3】独立对话"]
        S4["4 走本轮入口<br/>产出结果"]
        S5["5 交接主导<br/>写 UNDERSTANDING 主导栏"]
        S6["返回原文<br/>做完即停，可写 domain 文件"]
    end

    R["内核派发原文规则<br/>【2】正文给【1】【2】全文<br/>【3】正文给【1】【2】【3】全文<br/>每次独立一次对话"]

    W["0 即时写回"]
    W1["术语 → GLOSSARY"]
    W2["公理定理 → AXIOMS"]
    W3["决定 → ADR"]
    W4["协作规则 → 协作收获"]
    W5["主导 → UNDERSTANDING 主导栏"]

    M1 --> M2
    M2 --> M3
    M3 -->|"当前步控制面原文 + 本轮输入"| S2
    S2 --> S3
    R -.-> S3
    S3 --> S4
    S4 -->|"本轮内新断裂处"| S3
    S4 --> S5
    S5 --> S6
    S6 -->|"子 Agent 原文返回"| M6
    M6 -->|"符合"| M7
    M6 -->|"控制面断裂：回第 2 步核对"| S2
    M6 -->|"核对后接回本轮入口"| S4

    M1 -.->|"即时写回"| W
    S2 -.->|"即时写回"| W
    S3 -.->|"即时写回"| W
    S4 -.->|"即时写回"| W
    S5 -.->|"即时写回"| W
    M7 -.->|"即时写回"| W

    W --> W1
    W --> W2
    W --> W3
    W --> W4
    W --> W5

    Q["用户追问？"]
    M7 --> Q
    Q -->|"是：追问作为下一轮新原话，从第 1 步重开，并用【2】重构受影响解释"| M1
    Q -->|"否"| E["本轮结束"]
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