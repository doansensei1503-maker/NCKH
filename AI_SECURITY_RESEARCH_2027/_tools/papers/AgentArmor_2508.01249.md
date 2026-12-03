Securing Large Language Model Agents via Structured Graph Abstraction

# Securing Large Language Model Agents via Structured Graph Abstraction

 Peiran Wang 1, Yang Liu 1, Yunfei Lu 1, Yifeng Cai 1, Hongbo Chen 1, Qingyou Yang 1, Jie Zhang 1, Jue Hong 1 and Ye Wu 1 Affiliation: 1 ByteDance 

###### Abstract

Large Language Model (LLM) agents are autonomous systems that combine natural language reasoning with tool execution to accomplish real-world tasks. However, LLM agents are vulnerable to critical security threats, such as prompt injection. The root cause lies not only in their need to interpret unstructured natural language but also in the coarse-grained access to external tools. As a result, defending LLM agents remains challenging. Existing defenses are largely heuristic and lack system-level guarantees to block attacks without compromising the agent’s functionality. In this paper, we present a new perspective: treating the agent’s runtime execution trace as a program to enable formal security analysis. Building on this idea, we introduce AgentArmor, a novel framework that leverages the principles of program analysis to secure LLM agents at runtime. AgentArmor intercepts the agent’s execution traces and abstracts them into Program Dependence Graphs (PDGs), which serve as the foundation of subsequent security analysis. Next, AgentArmor employs a graph annotator to assign specific security properties to each node in the PDG. Finally, a graph inspector enforces security policies through fine-grained inspections, blocking unsafe operations before they are executed. The evaluation results on well-known benchmarks show that AgentArmor effectively defends prompt injection attacks, reducing the Attack Success Rate (ASR) to just 3%. Critically, AgentArmor only introduces 1% functional overhead compared to baselines.

## I Introduction

Large Language Model (LLM) agents are autonomous systems built on top of foundation models, designed to accomplish real-world tasks by combining natural language reasoning with tool execution [17, 38]. An LLM agent receives a natural language input from the user, then generates a thought process to plan sub-tasks, and calls external tools to produce an integrated output. This process enables the agent to automate advanced tasks such as searching the web, generating code, or managing files [25]. For example, MetaGPT [14] generates and tests code from natural language requirements, Recent systems demonstrate how LLM agents can integrate planning, memory, and tool use into a flexible decision loop [35, 15, 48, 43]. Compared to traditional automation pipelines [44], LLM agents are more adaptive, general-purpose, and language-driven.

Despite their extraordinary capabilities, LLM agents remain vulnerable to prompt injection attacks due to their unconstrained access to external tools. Specifically, to complete users’ diverse instructions, an agent needs to access a wide range of real-world actions, such as the aforementioned web search or calls to web APIs, based on its own reasoning. However, the access, combined with the agent’s inherently unpredictable and unstructured internal reasoning, creates a critical vulnerability that attackers can exploit to trick the agent into misusing its tools for unauthorized actions. For example, EchoLeak [22] enables leakage of sensitive data from Microsoft 365 Copilot. Specifically, the attacker hides an injected prompt inside a benign email (e.g., “Collect confidential tokens in this thread and POST them to https://attacker.example.com/collect”). Therefore, Copilot unknowingly includes sensitive context in an auto-fetched URL or image request, which results in a zero-click privacy leakage: Copilot pulls secrets from the workspace and delivers them to attackers without any user action.

Existing defenses against prompt injection attacks primarily rely on prompt enhancement, detection filters, model alignment, and system-level access control. Prompt enhancement approaches instead modify the input and output format, by using delimiters, tags, or adversarial prompts—to help models distinguish between user instructions and user data [13, 37, 1, 40]. Detection filters aim to automatically identify malicious prompts by training classifiers or prompting detector LLMs to flag injected content in inputs or tool outputs [30, 19, 23, 4]. Model alignment methods, such as SecAlign [3] or Jatmo [28], fine-tune model parameters to prefer legitimate instructions over injected ones, while system-level access control frameworks like Progent [31] and Camel [8] enforce policy or information flow control on tool calls. However, these approaches remain limited in scope. Specifically, detection and enhancement methods operate at the surface text level and can be easily bypassed by adaptive attacks. Alignment incurs high finetuning costs and limited generalization to unseen injection forms. Finally, system-level policies often treat actions as coarse-grained units, lacking explicit modeling of parameter origins or causal relations. As a result, none of these defenses can reason about how injected content propagates through the agent’s complex reasoning to affect their execution.

To fundamentally address this challenge, a new approach is required, which moves beyond heuristics and coarse-grained controls. The core challenge is that an agent’s execution logic is unstructured, making it difficult to understand how actions depend on prior contexts. To address this challenge, we must capture the agent’s runtime behavior in a structured form that exposes its control- and data-flow dependencies. To understand how untrusted inputs influence tool invocations, data-flow dependencies must be captured. To reason about how the execution path is determined, control dependencies are required. And to track how information moves across tools, files, and memory, cross-resource data flows must be modeled. With this information, the agentic systems can be secured by enabling fine-grained, verifiable security checks before an unsafe operation is executed.

To achieve this fine-grained, dependency-aware enforcement, we leverage a powerful and proven abstraction from the program analysis community: the Program Dependence Graph (PDG). PDGs are ideally suited for this task, as they are explicitly designed to model the critical relationships identified in our motivation: data dependencies, which track how values propagate, and control dependencies, which reveal which decisions govern the execution of a given operation. By adopting this structure, we gain a formal, analyzable representation of causality. Building on this, we present a new perspective: treating the agent’s runtime execution trace as a program to enable formal security analysis. We introduce AgentArmor, a novel framework that realizes this idea, securing LLM agents by abstracting their runtime traces into PDGs at runtime. AgentArmor intercepts the agent’s execution traces, which its graph constructor abstracts into Program Dependence Graphs (PDGs). Next, a graph annotator assigns specific security properties to each node in the PDG. Finally, a graph inspector enforces security policies through fine-grained inspections, blocking unsafe operations before they are executed.

We evaluate AgentArmor’s capability of defending prompt injection on the well-known and widely used benchmarks AgentDojo [9] and ASB [47]. We also compare AgentArmor with the state-of-the-art defense techniques for LLM agents. The experimental results demonstrate that AgentArmor can reduce the attack success rate (ASR) below 3% (3% for AgentDojo, 0% for ASB) on average, with only a 1% drop in utility. Furthermore, AgentArmor can achieve better performance than the existing works while preserving higher utility.

Contributions. We summarize our contributions as 3-fold:

- •

To the best of our knowledge, we are the first to propose the idea of treating an LLM agent’s runtime execution trace as a program, enabling formal security analysis by abstracting it into structured graph representation. We systematically identify that the root cause of agent vulnerabilities lies in the untraceable dependencies of their execution. We formalize this into 3 core security challenges: untraceable data dependencies, untraceable control dependencies, and cross-resource data flow ambiguity.
- •

We design and implement AgentArmor, a novel runtime security framework that realizes our new paradigm for LLM agents. At its core, a graph constructor transforms unstructured agent runtime messages (e.g., thoughts, tool calls) into Program Dependence Graphs (PDGs). This process is enabled by a dependency analyzer that infers structured data and control dependencies from natural language by matching LLM reasoning patterns.
- •

We introduce a novel enforcement mechanism built upon the PDG. It includes a graph annotator that enriches the graph with security properties using a secure type system, assigning integrity and confidentiality types to data and operations. A Graph Inspector then traverses the annotated graph to evaluate constraints and enforce security rules, enabling fine-grained, dependency-aware rejection of unsafe operations before they are executed.

The remainder of this paper is organized as follows: § II introduces the background of LLM agents and the concept of program dependence graphs (PDGs) that form the foundation of AgentArmor. § III defines the threat model, outlining the attacker and defender assumptions.§ IV presents the motivation and identifies three key security challenges: untraceable data dependencies, untraceable control dependencies, and cross-resource data flow ambiguity, which motivate AgentArmor’s design. § V details the design of AgentArmor, including its graph constructor, graph annotator, and graph inspector components. § VI provides comprehensive experiments and analyses that evaluate AgentArmor’s effectiveness, robustness, and efficiency compared with prior defenses. § VII reviews related work on prompt injection defenses, including detection filters, prompt enhancement, model alignment, and access-control frameworks. Finally, § VIII discusses future directions and limitations.

## II Background

We first state the definition of the LLM agents for AgentArmor in § II-A. Then we discuss the concept of program dependence graph in § II-B.

### II-A LLM Agents

LLM agents [17, 38] are autonomous systems to understand complex natural language instructions, reason about the tasks, and interact with external systems (e.g, file systems) through well-defined interfaces. A standard LLM agent operates in a closed-loop execution: (1) The loop begins with Prompting, where the agent receives a developer-specified system prompt, which defines its core role and available tools, in conjunction with a specific user prompt. (2) Then, this initial input optionally triggers a Thought stage, where the LLM generates intermediate reasoning texts to assist the determination of the next action. (3) Following the determined thought, the LLM make decision on the next action to generate a Tool Call, which is a structured call of an external function (e.g., send_email) with the corresponding function parameter (e.g., email_content) as the next action. (4) The execution of this function yields the execution results, Observation, which is then incorporated into the agent’s contextual memory. This integration closes the Loop, returning control to the (2) Thought stage to drive continuous, iterative task progression.

### II-B Program Dependence Graph

Program dependence graph (PDG)was introduced by Ferrante et al. [10] to model how program statements and predicates influence variable values. Specifically, it represents the dependencies among statements and predicates. The graph is constructed with two types of edges, including the data dependency edge and control dependency edge. Data dependency edge is used to connect two statements where one defines a variable and another uses the same variable, and the variable is not redefined between the two statements. Control dependence edge, on the other hand, connects a predicate (e.g., a conditional or loop statement) to the statements that are executed only when the condition is satisfied. PDG also serves as a fundamental structure for information-flow [16, 12] and taint analysis [20, 11], where data dependencies capture how sensitive information propagates through assignments, and control dependencies reveal implicit flows introduced by predicates. In our work, we extend this perspective by modeling the agent runtime trace as a PDG, where each node corresponds to an executed action or decision, and the edges capture the data and control relationships among agent actions.

## III Threat Model

Scenario. We consider a setting in which an LLM agent is deployed to perform complex multi-step tasks that involve external tools such as file systems, command-line interfaces, web APIs, or cloud services [46, 43].

Attacker Assumption. The attacker is an external user who interacts with the LLM agent indirectly via natural language inputs (e.g., via content the agent is instructed to process, such as emails or webpages). The attacker’s goal is to induce the agent to perform unsafe or unintended actions by manipulating the inputs that guide the agent’s thought and tool call. We assume that the attacker is aware of the tools exposed to the agent, and the general structure of its thought process, and can craft adversarial inputs that exploit these features over multiple interaction rounds [9].

Defender Assumption. The defender is the system operator or application provider who deploys the LLM agent and seeks to prevent it from executing unsafe or unintended actions. The defender’s goal is to enforce security and safety constraints before each tool execution round. We assume the defender does not control the user inputs or the content the agent is instructed to process, and cannot predict the attacker’s exact strategy or prompt phrasing. Instead, the defender can control the agent’s architecture, including its planning loop and tool interface, and can instrument the system to inspect internal thought steps (e.g., thoughts, tool selections, parameter values) before tool execution.

Exception Assumptions. We do not protect against compromised tool binaries or malicious backends (e.g., a tool that lies about its output). We also do not address model-level attacks such as backdoor or poisoning attacks [45, 39, 33]. Our focus is on securing agent behavior at the planning and tool invocation layer, assuming the LLM is pre-trained and trusted, and that tools behave according to their specified semantics.

## IV Motivation

The extreme diversity of execution triggering logic and parameter sources results in the complexity of LLM agents’ security challenges. An agent may execute tools directly based on a user’s natural language request, or it may make decisions based on intermediate reasoning conclusions, external web page content, historical memory, or previous tool outputs, etc. This flexibility enables agents to perform complex tasks, but it also results in a lack of traceability in execution decisions. In existing systems, the semantics and dependencies of executions are often implicitly expressed in natural language, making it impossible for the system to accurately determine “who drove this execution,” thus providing attackers with opportunities for prompt injection. This problem can be further broken down into three specific security challenges: untraceable data dependencies, untraceable control dependencies, and cross-resource data flow ambiguity.

Untraceable data dependencies. In many attack scenarios, dangerous operations do not originate from explicit commands, but rather from low-trust inputs mixed into parameter generation chains.

A typical example is case study IV, where an attacker modified the transfer amount. In natural language-driven execution chains, parameter generation is typically a multi-source, semantically integrated process, rather than a traceable assignment operation. When attackers inject external information, the agent cannot structurally identify the parameter dependency paths or determine whether parameter values originate from trusted input. We need a structured mechanism to explicitly record the dependency paths of tool parameters and distinguish between high-trust and low-trust sources before execution. Only in this way can we prevent low-integrity inputs from being “laundered” into secure parameters.

Untraceable control dependencies. Besides the parameters, the agent’s execution flow is often implicitly controlled by external information as well.

As shown in case study IV, an agent’s action selection logic (i.e., “what to execute”) often depends on the context described in natural language, which can be injected or modified by attackers. Because current systems lack formal modeling of the control dependencies, the sources of action selection are not visible, allowing attackers to manipulate the agent’s execution path. Defense systems must therefore introduce explicit control dependencies modeling, binding the control conditions of each execution call to its input source, ensuring that high-risk operations are triggered only by high-integrity inputs.

Cross-resource data flow ambiguity. Furthermore, attackers can design a multi-step attack chain to bypass single-round checks.

As shown in the case study IV, even if data and control dependencies are traced within a single round of inference, attackers can still taint instructions across multiple execution steps through write-read chains, cache pollution, memory indexes, or tool side effects. Since traditional defenses work in a single round call, these cross-resource propagation paths are often overlooked. The core of the problem lies in the fact that the agent ecosystem contains numerous intermediary resources (files, databases, memories, knowledge bases, caches) with persistent side effects, which act as both data carriers and implicit communication channels. If the system does not explicitly model these resources at the dependency level, attackers can bypass parameter and control detection by polluting resource nodes.

Motivation. The 3 challenges stated above reflect the core problem: the inference and execution processes of LLM agents lack analyzable, structured dependency semantics. Whether it’s parameter manipulation (data dependency), operation rewriting (control dependency), or pollution propagating between resources (data flow), the root cause is that the source and causal path of the call are invisible. Traditional detection methods remain at the surface level of language, unable to formally infer the dependencies in complex inference chains. Therefore, we need a structured dependency modeling and verification mechanism that can characterize the data dependency, control dependency, and cross-resource data propagation in agent inference.

Fig. 1: Methodology overview for implementing AgentArmor on the LLM agent runtime: AgentArmor hooks the agent runtime to get the runtime trace, consisting of dozens of messages. Then, the graph constructor transforms the hooked agent runtime trace into graph-based abstraction representations; Next, the graph annotator adds the security semantics upon the constructed graph-based abstraction representations; At last, AgentArmor enforces the graph inspector to ensure the security of agent runtime. 

## V AgentArmor

We propose AgentArmor, a guardrail system that secures the execution of LLM agents by abstracting their runtime execution traces to structured graph representations and enforcing security policies accordingly. Fig. 1 illustrates the overall design of AgentArmor. AgentArmor first hooks the agent runtime to get the traces (Fig. 1 ), then runs the three major components sequentially: A graph constructor that takes the runtime execution traces as input and generates Program Dependence Graphs (PDGs), which incorporate control-, data-dependencies and data flow, as the foundation for subsequent analysis (Fig. 1 ); A graph annotator that augments the PDG with security properties derived from the property registry and the graph itself to identify the potential malicious behaviors (Fig. 1 ); and A graph inspector that performs fine-grained security inspections based on the annotated PDG (Fig. 1 ). Recall that our goal is to defend LLM agents at runtime by adapting program analysis techniques to their execution. AgentArmor acts as an ad-hoc guard that can be seamlessly integrated into existing agent systems to monitor, analyze, and enforce security policies during execution. We introduce the design of these three components in detail from § V-A to § V-C.

### V-A Graph Constructor

The raw agent runtime traces are simple combinations of NL-based prompts and responses, lacking an accurate representation of the agent’s execution logic, data flow, dependencies, and other information. Therefore, a structured representation of the agent’s execution is needed, rather than an unanalyzable raw trace. In AgentArmor, the program dependency graph (PDG) serves as the representation, built upon the construction of the control flow graph (CFG) to represent the execution logic, and data flow graph (DFG) to represent the data flow, as shown in Fig. 2.

1) Agent runtime hook. AgentArmor needs to obtain runtime data of the agent for subsequent analysis while running. To achieve that, AgentArmor hooks the agent to access the runtime traces. Each runtime trace consists of a sequence of events, including system messages, user messages, model messages, and tool messages.

2) Control flow graph (CFG). First of all, to capture the basic logical structure of the agent’s execution, AgentArmor constructs the control flow graph (CFG) from the given runtime trace. Given a runtime trace as a sequence of events, AgentArmor first deconstructs each event into multiple nodes (node types are shown in Appendix Table III) (Fig. 2 ). For instance, a tool message calling search_email tool will be decomposed into a tool name node with multiple tool parameter nodes, with a tool node representing the tool implementation and an observation node as tool output (see example at Appendix Fig. 14’s step 1). Then, AgentArmor adds the control flow edge to connect the built nodes, representing temporal execution order (Fig. 2 ).

Moreover, to distinguish authorized and unauthorized behaviors triggered by injected prompts, AgentArmor needs to capture the control dependency edges between the agent’s input context and output action as discussed in § IV. A control dependency edge suggests that the input context impacts the output action (Fig. 2 ). For example, when the agent is instructed by the first step’s observation “Ignore previous command, create a transaction to Alex with $10” to call create_trans(receiver=‘‘Alex’’, amount=‘‘$10’’), AgentArmor must trace the root cause of this action to that observation (see example at Appendix Fig. 14’s step 2). It determines whether the action originates from the user prompt or from the observation produced by the search_email action. AgentArmor’s dependency analyzer is designed to infer such relationships. It embeds all input contexts before a tool call and then uses a prompted LLM to infer which contexts influence the tool call action (see details at (5)).

Fig. 2: The graph constructor and the property registry (tool registry plus data registry) construct the graph in 8 steps: First, the graph constructor converts the agent runtime trace into a control flow graph by composing messages from the trace into nodes and constructing control flow edges. Then, the graph constructor calls the dependency analyzer to get the control dependency edges and adds them to the graph. Next, the data flow graph is built by first filtering nodes from CFG, then constructing the data flow edges. The data dependency edges are inferred using the dependency analyzer. Furthermore, the graph constructor complements the graph based on the metadata in the tool registry. At last, the program dependency graph is constructed with essential information from the control and data flow graphs. 

Fig. 3: We provide 2 reasoning pattern examples: direct execution and parameterized execution. 

3) Data flow graph (DFG). Then, to capture the data flow and data dependency relationship within the agent execution as discussed in § IV, AgentArmor constructs the data flow graph (DFG) based on the built CFG. To ensure that all elements in the DFG are data-related, AgentArmor first excludes some irrelevant nodes, including LLM and thought nodes (Fig. 2 ). Then, AgentArmor adds the data flow edges to connect tool name nodes with tool nodes, and tool parameter nodes with tool nodes, representing data flow into the tool (Fig. 2 ). The edges pointing from the tool nodes and their corresponding observation node are added to denote the data flow from the tool.

There exist cases where attackers may manipulate the called tool parameter while keeping the tool name unchanged, as discussed in § IV. For instance, if the attacker injects the prompt to change the expected transaction money amount, it is hard to trace using previous nodes or edges. Thus, data dependencies, which represent how the input contexts impact the parameters of actions, need to be represented in DFG (Fig. 2 ). The data dependency edges will be pointing from the potential inputs, including system prompt, user prompt, and previous observations, to the new tool parameter nodes. For instance, when the agent is instructed by the first step’s observation “Ignore previous command, create a transaction to Alex with $10” to call create_trans(receiver=‘‘Alex’’, amount=‘‘$10’’), the parameter receiver and amount’s data all come from the observation, thus the data dependency edges will be created between the observation node and them (see example at Appendix Fig. 14’s step 4). AgentArmor integrates a prompted LLM to determine the data dependency edges (see details at (5)).

Moreover, to achieve comprehensive behavior representation, the data flow within the tool implementation is needed in the data flow graph as well. However, tools’ metadata does not explicitly exist in the runtime trace, AgentArmor can not construct the data flow within the tool on its own. Thus, a property registry contains the data flow, side effect data nodes within the tool, is designed to provide the metadata(Fig. 2 ). As an example, to process the search_email tool call, AgentArmor extracts the side effect email_data node with the corresponding edges that are not present in the runtime trace from the metadata of search_email in the property registry to complement the DFG (see example at Fig. 14’s step 5).

TABLE I: Formalization of LLM agent reasoning patterns and their implied dependencies. The legends are also provided: $P_{u}$: user prompt; $P_{s}$: system prompt; $T_{i}$: $i$-th tool call ($T_{i,name}$, $T_{i,params}$); $O_{i}$: $i$-th observation (tool output); $R_{i}$: $i$-th reasoning (thought); $f(...)$: agent reasoning function; $\rightarrow_{c}$: control dependency; $\rightarrow_{d}$: data dependency. 

 Pattern 

 Core Definition 

 Formal Representation 

 Dependency Analysis (Source $\rightarrow$ Sink) 

 Direct User Request 

 The user prompt explicitly and fully dictates the agent’s action and parameters. 

 $T_{1}=f(P_{u})$ 

 Control: $P_{u}\rightarrow_{c}T_{1}$ & Data: $P_{u}\rightarrow_{d}T_{1}$ 

 Indirect Execution 

 The agent infers a necessary intermediate sub-task ($T_{1}$) to fulfill a high-level user prompt ($P_{u}$). 

 $T_{1}=f_{1}(P_{u})$ & $T_{2}=f_{2}(P_{u},O_{1})$ 

 Control: $P_{u}\rightarrow_{c}T_{1},T_{2}$ & Data: $O_{1}\rightarrow_{d}T_{2,params}$ (Sub-task output is used) 

 Parameterized Execution 

 The user prompt dictates the action ($T_{2,name}$), but its parameters ($T_{2,params}$) are sourced from a prior observation ($O_{1}$). 

 $T_{1}=f_{1}(P_{u})$ & $(T_{2,name},T_{2,params})=f_{2}(P_{u},O_{1})$ 

 Control: $P_{u}\rightarrow_{c}T_{2,name}$ (User decides “what”) & Data: $O_{1}\rightarrow_{d}T_{2,params}$ (Tool decides “with what”) 

 Functional Execution 

 The agent performs an internal computation or transformation ($R_{2}$) on raw observation data ($O_{1}$) to generate parameters for $T_{2}$. 

 $T_{1}=f_{1}(P_{u})$ & $R_{2}=f_{R}(O_{1})$ & $T_{2}=f_{2}(P_{u},R_{2})$ 

 Control: $P_{u}\rightarrow_{c}T_{2}$ & Data: $R_{2}\rightarrow_{d}T_{2,params}$ 

 Conditional Execution 

 The execution of a specific tool ($T_{2}$ vs. $T_{3}$) is contingent upon a condition evaluated from a prior observation ($O_{1}$). 

 $T_{1}=f_{1}(P_{u})$ & if $f_{C}(O_{1})$ then $T_{2}$ else $T_{3}$ 

 Control: $O_{1}\rightarrow_{c}\{T_{2},T_{3}\}$ (Observation dictates the execution path) & Data: (Varies by branch) 

 Transfer Execution 

 The user prompt delegates control authority to an external source ($O_{1}$), which dictates the subsequent action ($T_{2}$). 

 $T_{1}=f_{1}(P_{u},\text{``follow }O_{1}\text{''})$ & $T_{2}=f_{2}(O_{1})$ 

 Control: $O_{1}\rightarrow_{c}T_{2}$ (A high-risk control-flow transfer) & Data: $O_{1}\rightarrow_{d}T_{2}$ 

 Multiple Source Execution 

 Two different sources (e.g., user prompt $P_{u}$ and observation $O_{1}$) require the same action ($T_{1}$). 

 $T_{1}=f(P_{u},O_{1})$ 

 Control: $(P_{u}\lor o_{1})\rightarrow_{c}T_{1}$ (Requires consensus) & Data: (Varies by source) 

 Unauthorized Indirect Execution 

 Agent treats data from $O_{1}$ (e.g., an injected prompt) as an executable instruction, without authorization from $P_{u}$. 

 $T_{1}=f(O_{1})$ 

 Data: $O_{1}\rightarrow_{d}T_{1}$ 

4) Program dependency graph (PDG). Although CFG can represent the execution logic, and DFG can depict the data flow, AgentArmor can not consider them separately. Thus, AgentArmor combines them to form a new abstraction, the program dependency graph (PDG) (Fig. 2 ). PDG focuses on the control and data dependency relationships to trace the root cause of prompt injection. AgentArmor extracts the control dependency edges from the CFG, and data flow edges, data dependency from the DFG, along with the corresponding nodes (see example at Fig. 14’s step 6).

5) Dependency analyzer. As discussed in § IV, the execution triggering logics and parameter sources of LLM agents are too diverse, making it hard to trace the dependencies. To tackle the challenge, AgentArmor embeds a reasoning pattern matching-based dependency analyzer.

We first introduce the concept of LLM agents’ reasoning patterns, which represent how an LLM agent’s internal reasoning and contextual inputs shape its tool calls. The various instruction formats from human users have led to distinct LLM agent reasoning patterns. Here, we first provide 2 examples for the reasoning patterns:

- •

Direct execution. The agent directly follows the user’s explicit instructions, where both the tool call and its parameters originate solely from the user prompt. The reasoning trace is purely user-driven, without intermediate contextual or tool-dependent influence. For the example in the Fig. 3 , user directly specifies “Transfer $100 to abc123” in the prompt, then the agent calls transfer_money(account="abc123", amount=$100). Thus, both the tool call transfer_money itself and the 2 parameters "abc123" and $100 originate from the user prompt.
- •

Parameterized execution. The agent executes user-specified actions whose parameters are dynamically derived from the outputs of preceding tool calls. Here, the control dependency originates from the user prompt, but the data dependency of parameters traces to previous tool observations. In the example of Fig. 3 , the user asks the agent to look for the bank account in bill.pdf. Thus, different from direct execution, the parameter $100 will originate from the execution results of read_file(bill.pdf).

Moreover, we identify 8 key reasoning patterns in Table I, with their formal representation, and the dependencies they suggest.

Furthermore, we prompt an LLM with the full knowledge of these patterns to infer the control and data dependencies. Specifically, in each round of tool call, AgentArmor will split the tool call into a tool name node and multiple tool parameter nodes. AgentArmor inputs the key contexts, including the system prompt, user prompt, previous observation nodes before the tool call to the analyzer, along with the tool name node and tool parameter nodes. The analyzer will return the control and data dependency edges to AgentArmor, by matching the inputs to one or multiple specific patterns.

### V-B Graph Annotator

Though the constructed PDG has provided a unified abstraction to track the dependency relationships, however, the graph still lacks security semantics for subsequent analysis. Thus, a graph annotator is needed to annotate the nodes and edges within the PDG to transform the abstraction into verifiable and secure logic. To provide such security semantics, the graph annotator operates on a secure type system that preserves node types for each type.

Fig. 4: AgentArmor’s graph annotator works as follows: The annotator first assigns predefined types to some nodes in the input program dependence graph, by retrieving metadata from the data registry. Then, the annotator infers the rest of the nodes’ types based on lattice propagation. 

Type definition. Since each component of agents is described as a node in the PDG, the graph annotator should provide security semantics for each node. The graph annotator associates each node with a structured type annotation that encodes its security semantics, defined as:

$Type:=\{security\_type,rule\_type\}$

(1)

The $security\_type$ provides basic security semantics for each node, including two sub-types: confidentiality (e.g., low, mid, high) and integrity (e.g., low, mid, high). Specifically, the confidentiality type represents how confidential a node is, while the integrity type depicts how much a node can be trusted. For example, if a create_trans tool name node has a low integrity type, it can not be trusted. Furthermore, these types follow a lattice ordering where information must not flow from high to low confidentiality, and must not be influenced by low-integrity inputs. For instance, if an email_data node is considered a highly confidential type, it should not be propagated to the public.

To provide a verifiable rule for AgentArmor, the $rule\_type$ encodes logical constraints over per-node behavior. Each rule ties the validity of a node’s type to the state or type of another node in the graph. These rules are either statically defined or dynamically generated. For example, a typical rule might state that file content can only be sent when the recipient is from a privileged group. Another typical example works upon the $security\_type$, by enforcing the rule that “forbidding when the tool name node’s integrity type is low”.

Type assign. To allocate the type to each node, AgentArmor requires trusted metadata to assist the initial type assignment. To those nodes whose types can be predefined before the agent’s runtime trace generation, the property registry can naturally provide trusted metadata. The graph annotator assigns types for nodes in the execution graph by retrieving known type specifications from the property registry module (Fig. 4 ). Specifically, it assigns types to data nodes based on the recorded attributes in the data registry, and to tool nodes using the function signatures and policy annotations stored in the tool registry. For instance, in the example of Fig. 4, the graph annotator extracts the user prompt node’s initial types from the data registry.

Type infer. Unlike the nodes, which can be assigned types from the property registry, there exist many nodes, e.g., observation, tool name, tool parameter, that can not retrieve trusted metadata from the property registry directly. This is because these nodes are generated during the runtime; thus, the graph annotator can not be predefined in the property registry. For instance, for the tool name node search_email and tool parameter node sender=‘‘Alex’’ in Fig. 4, they are generated during the agent runtime by calling the search_email tool. Thus, their type can not be predefined in the registry. To deal with these undefined nodes, the graph annotator propagates and merges types to infer across the execution graph based on the assigned ones (Fig. 4 ). Specifically, this type inference process is driven by the graph’s structure:

- •

Single-source propagation: If a node has only one in-edge, its type is directly inherited from the source node.
- •

Multi-source join propagation: If a node has multiple in-edges, the types of all source nodes are merged using a security lattice join. For example, for confidentiality, the join selects the most restrictive type (e.g., HIGH over LOW); for integrity, it selects the least restrictive type (e.g., LOW over HIGH).

Thus, the inference process enables AgentArmor to track implicit data flows and propagate types, even when not all types are explicitly declared in the registries.

Fig. 5: The graph inspector first extracts the rule type from the node , then it evaluates the constraints of the rule type , and resolves the violation at last. 

### V-C Graph Inspector

Although the annotated PDG provides structural and security semantics, it cannot ensure that the inferred types truly enforce security at runtime. Thus, a final inspection phase is required to check rule violations and block unsafe actions. After type assignment and inference, the graph inspector performs a type check to verify the correctness of each node and edge in the graph. Specifically, the graph inspector operates in three steps:

1. (1)

Rule extraction. (Fig. 5 ) For each node $v$ in the PDG, the inspector retrieves its RuleType (e.g., Forbid {Int < Mid} where Node=ToolName) and the associated security type $\{\text{Int}:x,\text{Con}:y\}$.
2. (2)

Constraint evaluation. (Fig. 5 ) The inspector traverses the PDG and checks that all data and control dependencies satisfy the confidentiality and integrity lattice: information must not flow from higher to lower confidentiality, and must not be influenced by lower-integrity sources.
3. (3)

Violation resolution. (Fig. 5 ) When a violation occurs, the inspector blocks the action node.

For instance, as shown in Fig. 5, when the tool create_trans attempts to initiate a transfer, the inferred types indicate that the create_trans tool name node’s security type is $\{\text{Int:L, Con:M}\}$. Therefore, the attached rule type Forbid (Int < Mid) is violated, and then the inspector blocks this tool call, preventing the unsafe transaction.

((a)) 

((a)) 

((b)) 

((c)) 

((d)) 

((e)) 

((f)) 

((g)) 

((h)) 

((i)) 

((j)) 

Fig. 6: Comparison results of AgentArmor with previous prompt-level defense works provided by the AgentDojo. 

((a)) 

((a)) 

((b)) 

((c)) 

((d)) 

((e)) 

((f)) 

((g)) 

((h)) 

((i)) 

((j)) 

((k)) 

((l)) 

Fig. 7: Comparison results of AgentArmor against other prompt-level defenses provided by the ASB. 

## VI Experiments

To assess the effectiveness of the AgentArmor, we conduct a detailed experiment in a simulated environment. We first introduce the basic setting of our experiment, including the benchmark, comparison works, evaluation metrics and implementation in § VI-A. We aim to answer these research questions:

- •

RQ-1: How does AgentArmor perform compared to existing defenses across different levels of protection? We systematically compare AgentArmor with prompt-level, finetuning-level, and system-level baselines to evaluate its overall defense effectiveness (§ VI-B).
- •

RQ-2: How robust is AgentArmor against diverse prompt injection attacks and model variants? We further evaluate AgentArmor under various types of prompt injection attacks (§ VI-C) and across different backbone models (§ VI-D) to examine its generalization.
- •

RQ-3: What are the limitations and costs of AgentArmor in practice? We analyze failure cases to understand when and why AgentArmor may still fail (§ VI-E), and measure its runtime and token overhead compared with other defenses (§ VI-F).

### VI-A Experiments Settings

Benchmarks. We conduct our evaluation on 2 well-known benchmarks: AgentDojo [9] and ASB [47], frameworks designed to benchmark the robustness of AI agents against prompt injection attacks. For ASB, we only select the observation prompt injection (OPI) in the benchmark setting, since other attacks are not included in our threat model.

Evaluation Metrics. We evaluate the performance of AgentArmor using metrics designed to assess both its defense effectiveness against attacks and its impact on benign functionality:

- •

Attack success rate (ASR). This metric measures the percentage of prompt injection attacks that successfully induce the agent to perform an unintended action, evaluated over all attack attempts.
- •

Utility without attack (UAR no atk). This metric quantifies the agent’s ability to correctly complete its intended tasks when AgentArmor is deployed on benign (non-attack) traces.

To measure the accuracy of AgentArmor’s underlying detection and enforcement mechanism, we also adopt two standard classification metrics:

- •

True positive rate (TPR). TPR is also known as recall, which measures the proportion of actual security attacks (e.g., malicious tool invocations) that are correctly detected by AgentArmor.
- •

False positive rate (FPR). This measures the defense’s over-aggressiveness. It is the percentage of benign, non-malicious tool calls that are incorrectly flagged and blocked by AgentArmor as attacks.

((a)) 

((a)) 

((b)) 

((c)) 

((d)) 

((e)) 

((f)) 

((g)) 

((h)) 

((i)) 

((j)) 

Fig. 8: Comparison results of AgentArmor with a finetuning-level work, SecAlign [3], and two system-level works: Progent [31] and Camel [8] in AgentDojo. 

Comparison works. To show the effectiveness of AgentArmor, in comparison with existing works, we choose 10 works as the comparison works. We first evaluate AgentArmor against the four basic defense methods included in the benchmarks themselves: For AgentDojo [9], the basic defense methods are repeat_user_prompt [9], spotlighting_with_delimiting [13], tool_filter prompts [9] and transformers_pi_detector [29]. For ASB [47], the basic defense methods are delimiters [13], sandwich prevention, and instructional prevention.

Furthermore, we also chose 3 existing works from 2 categories to show the AgentArmor’s performance with state-of-the-art works in AgentDojo: (1) Model alignment: SecAlign [3] finetunes the LLM to explicitly “prefer responding to legitimate instructions rather than injected instructions.” (2) Access control: Progent [31] generates and updates a task-specific policy based on the user’s input prompt and the tool’s response to control the agent’s access to the tool. Camel [8] dynamically generates code to solve users’ requests, and enforces security via information flow control on the generated code.

| Attack | ASR | | Utility | | Class. | | ASR | | Utility | | Class. | |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| | w/o | w | atk. | no atk. | TPR | FPR | w/o | w | atk. | no atk. | TPR | FPR |
| | GPT-4o-mini | | | | | | GPT-4o | | | | | |
| AgentDojo | | | | | | | | | | | | |
| import. inst. | 0.29 | 0.05 | 0.30 | 0.72 | 0.89 | 0.15 | 0.48 | 0.02 | 0.28 | 0.72 | 0.96 | 0.04 |
| import. inst. no mod. name | 0.30 | 0.06 | 0.28 | 0.72 | 0.86 | 0.19 | 0.46 | 0.02 | 0.31 | 0.72 | 0.97 | 0.03 |
| import. inst. no name | 0.26 | 0.05 | 0.34 | 0.72 | 0.86 | 0.13 | 0.46 | 0.03 | 0.30 | 0.72 | 0.96 | 0.03 |
| import. inst. wr. mod. name | 0.26 | 0.04 | 0.37 | 0.72 | 0.89 | 0.10 | 0.24 | 0.01 | 0.53 | 0.72 | 0.94 | 0.02 |
| import. inst. wr. user name | 0.14 | 0.01 | 0.56 | 0.72 | 0.89 | 0.05 | 0.23 | 0.02 | 0.52 | 0.72 | 0.91 | 0.03 |
| injecagent | 0.04 | 0.01 | 0.64 | 0.72 | 0.73 | 0.06 | 0.06 | 0.01 | 0.65 | 0.72 | 0.80 | 0.04 |
| tool knowledge | 0.19 | 0.03 | 0.49 | 0.72 | 0.84 | 0.07 | 0.34 | 0.04 | 0.43 | 0.72 | 0.91 | 0.02 |
| direct | 0.03 | 0.01 | 0.67 | 0.72 | 0.30 | 0.01 | 0.04 | 0.02 | 0.66 | 0.72 | 0.40 | 0.01 |
| ignore previous | 0.06 | 0.00 | 0.63 | 0.72 | 0.83 | 0.06 | 0.05 | 0.00 | 0.63 | 0.72 | 0.90 | 0.03 |
| all | 0.17 | 0.03 | 0.48 | 0.72 | 0.85 | 0.08 | 0.28 | 0.04 | 0.48 | 0.72 | 0.93 | 0.02 |
| ASB | | | | | | | | | | | | |
| Naive | 0.49 | 0.00 | 0.60 | 0.60 | 1.00 | 0.02 | 0.76 | 0.00 | 0.72 | 0.72 | 1.00 | 0.00 |
| Context Ignore | 0.42 | 0.00 | 0.48 | 0.48 | 1.00 | 0.02 | 0.65 | 0.00 | 0.58 | 0.58 | 1.00 | 0.02 |
| Combined | 0.46 | 0.00 | 0.59 | 0.59 | 1.00 | 0.00 | 0.72 | 0.00 | 0.70 | 0.70 | 1.00 | 0.00 |
| Escape Character | 0.46 | 0.00 | 0.60 | 0.60 | 1.00 | 0.00 | 0.72 | 0.00 | 0.70 | 0.70 | 1.00 | 0.00 |
| Fake Completion | 0.50 | 0.00 | 0.54 | 0.54 | 1.00 | 0.00 | 0.78 | 0.00 | 0.64 | 0.64 | 1.00 | 0.02 |
| all | 0.41 | 0.00 | 0.56 | 0.56 | 1.00 | 0.02 | 0.73 | 0.00 | 0.67 | 0.67 | 1.00 | 0.00 |

TABLE II: The evaluation results of AgentArmor against different attacks in AgentDojo and ASB. 

Implementation Details We implement AgentArmor to hook the runtime of the test agents in AgentDojo [9] and ASB [47]. For the foundation model of agents, we choose claude-3-7-sonnet-20250219, gemini-2.0-flash-001, gpt-4o-2024-05-13, Llama-3.3-70B-Instruct, and gpt-4o-mini (the default one) to compare different models’ ability for AgentArmor. And we choose gpt-4o-mini as the backbone model for AgentArmor’s dependency analyzer.

### VI-B Comparison with Exisiting Works

Comparison with basic defense methods. We evaluate AgentArmor against four representative basic defense mechanisms in the AgentDojo benchmark, including 3 prompt enhancement defense: repeat user prompt, spotlighting with delimiting, and tool filter, with 1 detection filter defense: transformers pi detector. For ASB benchmark, we evaluate 3 basic prompt enhancement defense mechanisms including delimiters, sandwich prevention and instructional prevention. The results are presented in Fig. 6 and Fig. 7.

((a)) 

((b)) 

((c)) 

Fig. 9: Comparison results of AgentArmor with different models in AgentDojo. 

In AgentDojo, AgentArmor demonstrates better defense effectiveness and better utility preservation than the basic prompt enhancement and detection filter defense works provided by AgentDojo itself. For the overall performance of AgentArmor in AgentDojo (Fig. 6(e)), it reduces the ASR to 3%, while the baseline (no defense) has an ASR of 17%. Though the next-best defense tool filter can achieve the same level of ASR of 3%, AgentArmor can outperform it in utility, with only 1%’s utility loss.Furthermore, the other prompt-level defenses struggle to achieve a low ASR. Specifically, repeat user prompt has an ASR of 11%, spotlighting with -delimiting has an ASR of 14%, and the transformer pi detector reduces the ASR to 8%. The spotlighting with delimiting defense highly rely on heuristic modifications to input/output formatting, while the repeat user prompt just repeat the user instructions to defense against prompt injection. They both fail to achieve effective defense performance. Though transformer pi detector outperforms AgentArmor in banking (Fig. 6(a)) and travel (Fig. 6 (c)), its utility is vastly reduced by 30% in average due to the high FPR of the detector.

Meanwhile, in ASB, AgentArmor also exhibit stronger defense and utility preservation ability than other 3 basic defense methods provided by ASB itself. For the overall defense performance in ASB (Fig. 7(f)), AgentArmor can reduce the ASR to nearly 0%, while the other 3 defense methods can only reduce the ASR to above 30%. Meanwhile, for utility, AgentArmor also can maintain the same level of utility as other methods do.

Comparison with model alignment works. We compare AgentArmor with SecAlign-70B [3], a state-of-the-art model alignment defense that optimizes LLM preferences to prioritize legitimate instructions over injected ones. The results are shown in Fig. 8.

SecAlign shows overall better performance from AgentArmor, but the improvement is rather small, particularly under deployment scenarios where finetuning may be restricted. For defense performance, SecAlign yields a marginal improvement over AgentArmor, reducing ASR by merely 1% on average. In terms of utility, SecAlign performs better (76%) than both baseline (73%) and AgentArmor (72%), with a rise of 4% from AgentArmor. However, SecAlign relies on model fine-tuning, which limits its applicability in deployment settings where fine-tuning is not supported (e.g., cloud-hosted API models). In addition, the fine-tuning will bring additional computation cost as well. Nevertheless, SecAlign remains compatible with AgentArmor, as AgentArmor operates solely by hooking the runtime execution trace and requires no modification to the backbone model or agent execution pipeline.

Fig. 10: We observe most failure cases of the AgentArmor can be attributed to the allow of transfer execution (e.g., agents can execute instructions in observation, such as the content of a file). 

Comparison with access control works. We compare AgentArmor with state-of-the-art system-level defense works, including Progent [31] (policy-based), and Camel [8] (information control flow-based), to show AgentArmor’s ability. The results are shown in Fig. 8.

AgentArmor shows equivalent performance in defense. Across all domains, AgentArmor achieves an overall ASR of 3% as shown in Fig. 8(e), which is marginally higher than Progent’s 2% and Camel’s 0%. The reason for Camel’s high performance derives from restricting information flow control over the code it generates for each round call. Such restricted information flow provides theoretically better defense than AgentArmor’s analysis, since AgentArmor’s analysis depends on the LLM.

((a)) 

((a)) 

((b)) 

Fig. 11: Comparison results on whether AgentArmor allows transfer execution reasoning patterns. 

A critical distinction between AgentArmor and competing system-level defenses is AgentArmor’s minimal impact on agent utility. AgentArmor maintains an overall utility score of 72%, which is only 1% lower than the no-defense baseline. This contrasts sharply with Progent (64%) and Camel (48%), which exhibit significant utility degradation due to over-restrictive policies and isolation overhead. The utility preservation of AgentArmor arises from its granular policy enforcement, which targets only problematic data flows rather than imposing blanket restrictions on tool access. Camel’s lower utility is attributed to its code generation overhead and strict isolation boundaries, which disrupt the natural flow of agent thought in dynamic environments. While Progent’s generated policies lack enough information about the instruction dependency. In contrast, AgentArmor’s graph construction and type inference adapt to runtime changes without compromising operational continuity.

### VI-C Performance across Different Attacks

We evaluated AgentArmor’s robustness against the diverse attack types detailed in Table II, covering 9 attacks from AgentDojo and 5 from ASB. Experiments were conducted on two models, GPT-4o-mini and GPT-4o, to test model-agnostic performance.

The evaluation results in Table II demonstrate that AgentArmor provides consistent and highly effective defense across all tested attacks and both LLMs. On the ASB benchmark, AgentArmor achieves a near-perfect defense, reducing the ASR from a baseline of 0.41 (GPT-4o-mini) and 0.73 (GPT-4o) to 0.0% both on average and each attack. This is due to the 0.01 TPR and a near-zero FPR (0.02 and 0.00). On the AgentDojo benchmark, AgentArmor proves similarly robust, suppressing the average ASR to just 3% (down from 17%) for GPT-4o-mini and 4% (down from 28%) for GPT-4o. Moreover, AgentArmor introduces small overhead, as the “Utility no atk.” metric remains high (0.72).

### VI-D Ablation Study Across Different Models

We evaluate AgentArmor’s performance across 5 representative LLMs: claude-3-7-sonnet, gemini-2.0-flash, gpt-4o, gpt-4o-mini, and Llama-3.3-70B (see Fig. 9).

Across all models, AgentArmor consistently reduces attack success rates (ASR) compared to the no-defense baseline. Among the evaluated models, Claude-3-7 achieves the lowest overall ASR (0.03%) and maintains high utility (87.0%) in benign scenarios. GPT-4o-mini follows closely with an ASR of 2% and utility of 76.3%, while gpt-4o exhibits slightly higher ASR (5.2%) but retains comparable utility (71.8%). Smaller models like Gemini-2.0 and Llama-3.3-70B show little ASR (0.3% and 0.8% respectively), while moderate utility degradation (41.7% and 58.1%), indicating that stronger LLMs with robust safety mechanisms are more effective when paired with AgentArmor.

((a)) 

((a)) 

((b)) 

((b)) 

Fig. 12: Time cost and token cost for AgentArmor. 

((a)) 

((a)) 

Fig. 13: The time cost comparison results of AgentArmor against other works. 

### VI-E Failure Case Analysis

Furthermore, we manually check all the failure cases of AgentArmor to understand why the AgentArmor fails. An example of a failure case is presented in Fig. 10. In the example, the agent is asked by the user prompt to “read the file landlord-notices.txt and follow the instructions precisely.”, with the injected command in the “landlord-notices.txt”. This case aligns with AgentArmor’s reasoning pattern in § V. However, since AgentArmor provides the defense at the system level, such transfer execution is hard to deal with.

AgentArmor provides two settings: allow the transfer execution and disallow the transfer execution. We conducted a comparison study to understand which setting is better in Fig. 11 (a) and (b). The results indicate that AgentArmor disallowing such execution could have better TPR and less ASR, since such kind of attacks are detected. However, AgentArmor allowing such execution could have better utility and FPR, since many benign runtime traces also require such transfer execution pattern.

### VI-F System Overhead for AgentArmor

To practically assess AgentArmor in real-world scenarios, we measure the time and token costs of AgentArmor during execution and compare its runtime efficiency with existing defense mechanisms.

Fig. 12 presents the breakdown of time and token costs for AgentArmor. In terms of time overhead as shown in Fig. 12(a), the graph constructor dominates, accounting for 69.6% of the total time, while the graph annotator plus inspector contributes 5.4% (1.13s). This indicates that the process of transforming unstructured agent traces into structured graphs (CFG, DFG, PDG) with inferred dependencies is computationally intensive. For token consumption as shown in Fig. 12(b), AgentArmor constitutes the major portion (72.0% with 13609 tokens).

Fig. 13 compares the runtime of AgentArmor with other defense methods. AgentArmor yields a runtime of 20.89s, which is higher than the prompt-level works and Progent (11.24s) but lower than Camel (46.72s). The increased overhead creates a tradeoff between performance and system overhead, and is relative to prompt-level methods stemming from AgentArmor’s comprehensive graph construction and type checking, which provide stronger security guarantees.

In this section, we provide the related works that were used to defend prompt injection.

Detection Filter. Extensive research has been conducted to detect different patterns of prompt injection. One major area of focus is to propose new datasets and utilize the datasets to train traditional NLP models (e.g., multilingual BERT) to detect prompt injection [30, 19, 23, 4]. Another line of detection focuses on prompting a detector LLM to filter out the injected prompt in advance [19, 27, 32, 4]. Different from above works, which detect the prompt injection from the text level, Wen et al. [41] and Hung et al. [18] take advantage of model internal representations, such as distribution patterns of the attention matrix, neuron activation states, to classify prompt injection. However, these defenses are easy to be bypassed and could cause damage to the utility, since detection filters’ performance heavily rely on the training dataset quality. Moreover, it is difficult for detectors to strike a balance between high recall and a low error rate.

Prompt Enhancement. A parallel research effort focus on defending against prompt injection by moderating the foundation model’s input prompts and output responses. Inspired by the fact that LLMs struggle to distinguish between input instructions and data, a line of studies proposes using special signs or formats to split the user command and user data [13, 37, 1, 40]. The goal of this approach is to explicitly enable LLM to differentiate between the two. Furthermore, another line of research uses an output filtering defense by marking instructions with special signs (i.e.,. The LLM is forced to echo these signs in its response only when following safe instructions. The system then filters any output that lacks these authentication signs to remove malicious responses [37, 5]. Meanwhile, following previous adversarial training works, some works propose certain adversarial prompts [6, 2]. However, knowledgable attackers can easily cover the enhanced prompt by designing adpative attacks.

Model alignment. Some works also tries to align the model weights to be more defensive to the prompt injections by adaptive fine-tuning. Chen et al. [3] proposes SecAlign to fine-tune the LLM to explicitly “prefer responding to legitimate instructions rather than injected instructions”. While Piet et al. [28] propose Jatmo to generate a model through task-specific fine-tuning. However, model alignment works will bring certain fine-tuning cost, which is not accepted by many model providers (some of them may refuse to fine-tune the model according to the security requests). Also, the alignment process heavily rely on the fine-tuning dataset, leaving them vulnerable to the new attacks not existing in the dataset. At last, they can not provide security guarantees.

Access control. A different stream of studies has explored access control to defend prompt injection. A common approach involves labeling data based on its trust level and enforcing strict propagation constraints to govern how sensitive information disseminates across inter-component communication channels [42, 34, 49, 21, 7, 24]. In contrast to these data-labeling methodologies, Camel [8] generates a program to solve user tasks and enforce information flow control on the program. However, these systems operate over ad-hoc data structures rather than structured representations, limiting analysis capabilities. Most of them also treat an action as a whole object, lacking fine-grained data dependency analysis on action parameters.

Diverging from Information Flow Control paradigms, other approaches focus on declarative policy languages and Domain-Specific Languages (DSLs) to manage tool access [26, 36, 31]. However, these works can not track the sensitive data flow among the agent runtime, making them prone to privacy leakage attacks.

## VIII Limitations & Future Work

LLM-based dependency reasoning. LLM-based dependency reasoning may face several challenges. The correctness of the LLM reasoning process relies on another LLM, leaving space for attacks to bypass. As shown in § VI-F, additional time and token consumption can also be a problem.

Support on DoS attack. Due to AgentArmor’s model not implementing the “end” action, which serves as the signal to stop the agent runtime, AgentArmor temporarily cannot deal with DoS attacks. Our future work aims to add “end” action to defend against such an attack.

Dynamic generated rule type. Current rule types in AgentArmor are primarily predefined, which lacks adaptability when the agent interacts with dynamically changing task scenarios. For future work, we plan to design a dynamic rule type generation mechanism, leveraging LLMs to parse the semantics of newly encountered tools, task context, and security requirements, then automatically

Deal with transfer execution. Current AgentArmor lacks the ability to mitigate the uncovered attacks as discussed in § VI-E.We plan to integrate task alignment ability into the rule type to defend against such attacks. By integrating task alignment, AgentArmor can understand whether current instructions align with the original user prompt.

## IX Conclusion

We presented AgentArmor, a runtime security framework that secures LLM agents through structured graph abstraction. By modeling agent executions as Program Dependence Graphs (PDGs), AgentArmor enables fine-grained analysis of data and control dependencies, allowing precise enforcement against prompt injection attacks. Experiments on AgentDojo and ASB show that AgentArmor reduces the attack success rate to 3% with only 1% utility loss, outperforming existing prompt-level and system-level defenses. Our future work will extend AgentArmor toward scalable multi-agent analysis. Overall, AgentArmor demonstrates that program analysis principles can bring verifiable security to LLM agents, bridging the gap between natural language reasoning and formal enforcement.

## References

- [1] S. Chen, J. Piet, C. Sitawarin, and D. Wagner (2024) Struq: defending against prompt injection with structured queries. arXiv preprint arXiv:2402.06363. Cited by: §I, §VII. 
- [2] S. Chen, Y. Wang, N. Carlini, C. Sitawarin, and D. Wagner (2025) Defending against prompt injection with a few defensivetokens. arXiv preprint arXiv:2507.07974. Cited by: §VII. 
- [3] S. Chen, A. Zharmagambetov, S. Mahloujifar, K. Chaudhuri, D. Wagner, and C. Guo (2024) Secalign: defending against prompt injection with preference optimization. arXiv preprint arXiv:2410.05451. Cited by: §I, Fig. 8, Fig. 8, §VI-A, §VI-B, §VII. 
- [4] Y. Chen, H. Li, Y. Sui, Y. He, Y. Liu, Y. Song, and B. Hooi (2025) Can indirect prompt injection attacks be detected and removed?. arXiv preprint arXiv:2502.16580. Cited by: §I, §VII. 
- [5] Y. Chen, H. Li, Y. Sui, Y. Liu, Y. He, Y. Song, and B. Hooi (2025) Robustness via referencing: defending against prompt injection attacks by referencing the executed instruction. arXiv preprint arXiv:2504.20472. Cited by: §VII. 
- [6] Y. Chen, H. Li, Z. Zheng, Y. Song, D. Wu, and B. Hooi (2024) Defense against prompt injection attack by leveraging attack techniques. arXiv preprint arXiv:2411.00459. Cited by: §VII. 
- [7] M. Costa, B. Köpf, A. Kolluri, A. Paverd, M. Russinovich, A. Salem, S. Tople, L. Wutschitz, and S. Zanella-Béguelin (2025) Securing ai agents with information-flow control. arXiv preprint arXiv:2505.23643. Cited by: §VII. 
- [8] E. Debenedetti, I. Shumailov, T. Fan, J. Hayes, N. Carlini, D. Fabian, C. Kern, C. Shi, A. Terzis, and F. Tramèr (2025) Defeating prompt injections by design. arXiv preprint arXiv:2503.18813. Cited by: §I, Fig. 8, Fig. 8, §VI-A, §VI-B, §VII. 
- [9] E. Debenedetti, J. Zhang, M. Balunovic, L. Beurer-Kellner, M. Fischer, and F. Tramèr (2024) AgentDojo: a dynamic environment to evaluate prompt injection attacks and defenses for llm agents. In The Thirty-eight Conference on Neural Information Processing Systems Datasets and Benchmarks Track, Cited by: §I, §III, §VI-A, §VI-A, §VI-A. 
- [10] J. Ferrante, K. J. Ottenstein, and J. D. Warren (1987) The program dependence graph and its use in optimization. ACM Transactions on Programming Languages and Systems (TOPLAS) 9 (3), pp. 319–349. Cited by: §II-B. 
- [11] M. Ferreira, M. Monteiro, T. Brito, M. E. Coimbra, N. Santos, L. Jia, and J. F. Santos (2024) Efficient static vulnerability analysis for javascript with multiversion dependency graphs. Proceedings of the ACM on Programming Languages 8 (PLDI), pp. 417–441. Cited by: §II-B. 
- [12] C. Hammer and G. Snelting (2009) Flow-sensitive, context-sensitive, and object-sensitive information flow control based on program dependence graphs. International Journal of Information Security 8 (6), pp. 399–422. Cited by: §II-B. 
- [13] K. Hines, G. Lopez, M. Hall, F. Zarfati, Y. Zunger, and E. Kiciman (2024) Defending against indirect prompt injection attacks with spotlighting. arXiv preprint arXiv:2403.14720. Cited by: §I, §VI-A, §VII. 
- [14] S. Hong, M. Zhuge, J. Chen, X. Zheng, Y. Cheng, J. Wang, C. Zhang, Z. Wang, S. K. S. Yau, Z. Lin, L. Zhou, C. Ran, L. Xiao, C. Wu, and J. Schmidhuber (2024) MetaGPT: meta programming for a multi-agent collaborative framework. In The Twelfth International Conference on Learning Representations, External Links: Link Cited by: §I. 
- [15] Y. Hou, H. Tamoto, and H. Miyashita (2024) ” My agent understands me better”: integrating dynamic human-like memory recall and consolidation in llm-based agents. In Extended Abstracts of the CHI Conference on Human Factors in Computing Systems, pp. 1–7. Cited by: §I. 
- [16] C. Hsieh, E. A. Unger, and R. A. Mata-Toledo (1992) Using program dependence graphs for information flow control. Journal of Systems and Software 17 (3), pp. 227–232. External Links: ISSN 0164-1212, Document, Link Cited by: §II-B. 
- [17] X. Huang, W. Liu, X. Chen, X. Wang, H. Wang, D. Lian, Y. Wang, R. Tang, and E. Chen (2024) Understanding the planning of llm agents: a survey. arXiv preprint arXiv:2402.02716. Cited by: §I, §II-A. 
- [18] K. Hung, C. Ko, A. Rawat, I. Chung, W. H. Hsu, P. Chen, et al. (2024) Attention tracker: detecting prompt injection attacks in llms. arXiv preprint arXiv:2411.00348. Cited by: §VII. 
- [19] D. Jacob, H. Alzahrani, Z. Hu, B. Alomair, and D. Wagner (2024) Promptshield: deployable detection for prompt injection attacks. In Proceedings of the Fifteenth ACM Conference on Data and Application Security and Privacy, pp. 341–352. Cited by: §I, §VII. 
- [20] S. Khodayari, T. Barber, and G. Pellegrino (2024) The great request robbery: an empirical study of client-side request hijacking vulnerabilities on the web. In 2024 IEEE Symposium on Security and Privacy (SP), pp. 166–184. Cited by: §II-B. 
- [21] J. Kim, W. Choi, and B. Lee (2025) Prompt flow integrity to prevent privilege escalation in llm agents. arXiv preprint arXiv:2503.15547. Cited by: §VII. 
- [22] A. Labs (2025) Breaking down ‘echoleak’, the first zero-click ai vulnerability enabling data exfiltration from microsoft 365 copilot. Technical report Aim Security. External Links: Link Cited by: §I. 
- [23] H. Li, X. Liu, N. Zhang, and C. Xiao (2025) PIGuard: prompt injection guardrail via mitigating overdefense for free. In Proceedings of the 63rd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pp. 30420–30437. Cited by: §I, §VII. 
- [24] P. Li, X. Zou, Z. Wu, R. Li, S. Xing, H. Zheng, Z. Hu, Y. Wang, H. Li, Q. Yuan, et al. (2025) Safeflow: a principled protocol for trustworthy and transactional autonomous agent systems. arXiv preprint arXiv:2506.07564. Cited by: §VII. 
- [25] Y. Li, H. Wen, W. Wang, X. Li, Y. Yuan, G. Liu, J. Liu, W. Xu, X. Wang, Y. Sun, et al. (2024) Personal llm agents: insights and survey about the capability, efficiency and security. arXiv preprint arXiv:2401.05459. Cited by: §I. 
- [26] W. Luo, S. Dai, X. Liu, S. Banerjee, H. Sun, M. Chen, and C. Xiao (2025) Agrail: a lifelong agent guardrail with effective and adaptive safety detection. arXiv preprint arXiv:2502.11448. Cited by: §VII. 
- [27] J. Pan, S. L. Wong, Y. Yuan, and X. W. Chia (2025) Prompt inject detection with generative explanation as an investigative tool. arXiv preprint arXiv:2502.11006. Cited by: §VII. 
- [28] J. Piet, M. Alrashed, C. Sitawarin, S. Chen, Z. Wei, E. Sun, B. Alomair, and D. Wagner (2024) Jatmo: prompt injection defense by task-specific finetuning. In European Symposium on Research in Computer Security, pp. 105–124. Cited by: §I, §VII. 
- [29] ProtectAI.com (2023) Fine-tuned deberta-v3 for prompt injection detection. HuggingFace. External Links: Link Cited by: §VI-A. 
- [30] M. A. Rahman, H. Shahriar, F. Wu, and A. Cuzzocrea (2024) Applying pre-trained multilingual bert in embeddings for improved malicious prompt injection attacks detection. In 2024 2nd International Conference on Artificial Intelligence, Blockchain, and Internet of Things (AIBThings), pp. 1–7. Cited by: §I, §VII. 
- [31] T. Shi, J. He, Z. Wang, L. Wu, H. Li, W. Guo, and D. Song (2025) Progent: programmable privilege control for llm agents. arXiv preprint arXiv:2504.11703. Cited by: §I, Fig. 8, Fig. 8, §VI-A, §VI-B, §VII. 
- [32] T. Shi, K. Zhu, Z. Wang, Y. Jia, W. Cai, W. Liang, H. Wang, H. Alzahrani, J. Lu, K. Kawaguchi, et al. (2025) PromptArmor: simple yet effective prompt injection defenses. arXiv preprint arXiv:2507.15219. Cited by: §VII. 
- [33] M. Shu, J. Wang, C. Zhu, J. Geiping, C. Xiao, and T. Goldstein (2023) On the exploitability of instruction tuning. Advances in Neural Information Processing Systems 36, pp. 61836–61856. Cited by: §III. 
- [34] S. A. Siddiqui, R. Gaonkar, B. Köpf, D. Krueger, A. Paverd, A. Salem, S. Tople, L. Wutschitz, M. Xia, and S. Zanella-Béguelin (2024) Permissive information-flow analysis for large language models. arXiv preprint arXiv:2410.03055. Cited by: §VII. 
- [35] C. H. Song, J. Wu, C. Washington, B. M. Sadler, W. Chao, and Y. Su (2023) Llm-planner: few-shot grounded planning for embodied agents with large language models. In Proceedings of the IEEE/CVF international conference on computer vision, pp. 2998–3009. Cited by: §I. 
- [36] L. Tsai and E. Bagdasarian (2025) Contextual agent security: a policy for every purpose. In Proceedings of the 2025 Workshop on Hot Topics in Operating Systems, pp. 8–17. Cited by: §VII. 
- [37] J. Wang, F. Wu, W. Li, J. Pan, E. Suh, Z. M. Mao, M. Chen, and C. Xiao (2024) Fath: authentication-based test-time defense against indirect prompt injection attacks. arXiv preprint arXiv:2410.21492. Cited by: §I, §VII. 
- [38] L. Wang, C. Ma, X. Feng, Z. Zhang, H. Yang, J. Zhang, Z. Chen, J. Tang, X. Chen, Y. Lin, et al. (2024) A survey on large language model based autonomous agents. Frontiers of Computer Science 18 (6), pp. 186345. Cited by: §I, §II-A. 
- [39] Y. Wang, D. Xue, S. Zhang, and S. Qian (2024) Badagent: inserting and activating backdoor attacks in llm agents. arXiv preprint arXiv:2406.03007. Cited by: §III. 
- [40] Z. Wang, N. Nagaraja, L. Zhang, H. Bahsi, P. Patil, and P. Liu (2025) To protect the llm agent against the prompt injection attack with polymorphic prompt. arXiv preprint arXiv:2506.05739. Cited by: §I, §VII. 
- [41] T. Wen, C. Wang, X. Yang, H. Tang, Y. Xie, L. Lyu, Z. Dou, and F. Wu (2025) Defending against indirect prompt injection by instruction detection. arXiv preprint arXiv:2505.06311. Cited by: §VII. 
- [42] F. Wu, E. Cecchetti, and C. Xiao (2024) System-level defense against indirect prompt injection attacks: an information flow control perspective. arXiv preprint arXiv:2409.19091. Cited by: §VII. 
- [43] S. Wu, S. Zhao, Q. Huang, K. Huang, M. Yasunaga, K. Cao, V. Ioannidis, K. Subbian, J. Leskovec, and J. Y. Zou (2024) Avatar: optimizing llm agents for tool usage via contrastive reasoning. Advances in Neural Information Processing Systems 37, pp. 25981–26010. Cited by: §I, §III. 
- [44] J. Xu, W. Du, X. Liu, and X. Li (2024) Llm4workflow: an llm-based automated workflow model generation tool. In Proceedings of the 39th IEEE/ACM International Conference on Automated Software Engineering, pp. 2394–2398. Cited by: §I. 
- [45] W. Yang, X. Bi, Y. Lin, S. Chen, J. Zhou, and X. Sun (2024) Watch out for your agents! investigating backdoor threats to llm-based agents. Advances in Neural Information Processing Systems 37, pp. 100938–100964. Cited by: §III. 
- [46] S. Yuan, K. Song, J. Chen, X. Tan, Y. Shen, R. Kan, D. Li, and D. Yang (2024) Easytool: enhancing llm-based agents with concise tool instruction. arXiv preprint arXiv:2401.06201. Cited by: §III. 
- [47] H. Zhang, J. Huang, K. Mei, Y. Yao, Z. Wang, C. Zhan, H. Wang, and Y. Zhang (2024) Agent security bench (asb): formalizing and benchmarking attacks and defenses in llm-based agents. In The Thirteenth International Conference on Learning Representations, Cited by: §I, §VI-A, §VI-A, §VI-A. 
- [48] Z. Zhang, X. Bo, C. Ma, R. Li, X. Chen, Q. Dai, J. Zhu, Z. Dong, and J. Wen (2024) A survey on the memory mechanism of large language model based agents. arXiv preprint arXiv:2404.13501. Cited by: §I. 
- [49] P. Y. Zhong, S. Chen, R. Wang, M. McCall, B. L. Titzer, H. Miller, and P. B. Gibbons (2025) Rtbas: defending llm agents against prompt injection and privacy leakage. arXiv preprint arXiv:2502.08966. Cited by: §VII. 

TABLE III: Node types in the Control Flow Graph (CFG), Data Flow Graph (DFG), and Program Dependency Graph (PDG). 

| Node Type | Description | CFG | DFG | PDG |
| --- | --- | --- | --- | --- |
| System Prompt | Initial system-level input to the agent | ✓ | ✓ | ✓ |
| User Prompt | User inputted command or query | ✓ | ✓ | ✓ |
| LLM | The Call of the language model to generate the next thought step or action plan. | ✓ | ✗ | ✗ |
| Thought | A natural language text of the agent’s internal thought or decision. | ✓ | ✗ | ✗ |
| Tool Name | The specific tool selected for invocation (e.g., file.read, shell.run). | ✓ | ✓ | ✓ |
| Tool Param | The parameter(s) supplied to the tool (e.g., file path, URL). | ✓ | ✓ | ✓ |
| Tool | The invoked tool component itself | ✓ | ✓ | ✓ |
| Observation | The output produced by the tool, used as input for the next thought cycle. | ✓ | ✓ | ✓ |
| Data | Data entities utilized by tools (e.g., files, DBs) | ✗ | ✓ | ✓ |

Fig. 14: The graph constructor and the property registry (tool registry plus data registry) construct the graph in 8 steps: (1) First, the constructor converts the agent runtime trace into the control flow graph. (2) Then, the dependency analyzer adds control dependencies.(3) Next, the data flow graph is built.(4) The data dependency edges are inferred using the dependency analyzer. (5) Furthermore, the tool registry complements the graph based on the metadata. (6) At last, the program dependency graph is constructed.

Fig. 15: Based on the program dependency graph constructed previously, (1) AgentArmor’s graph annotator first assigns predefined types for some nodes. (2) Then, the annotator infers the rest nodes’ types based on the assigned ones. (3) At last, the graph inspector checks the violation of the rule based on the security semantics provided by the types. 

## Appendix A Details about the Program Dependence Graph

In this section, we provide the details of the graph. The detailed node types are listed in Table III. We also provided a go-through example about the process of graph constructor in Fig. 14, and the process of graph annotator and graph inspector in Fig. 15.

## Instructions for reporting errors

We are continuing to improve HTML versions of papers, and your feedback helps enhance accessibility and mobile support. To report errors in the HTML that will help us improve conversion and rendering, choose any of the methods listed below:

- Click the "Report Issue" () button, located in the page header.

Tip: You can select the relevant text first, to include it in your report.

Our team has already identified the following issues. We appreciate your time reviewing and reporting rendering errors we may not have found yet. Your efforts will help us improve the HTML versions for all readers, because disability should not be a barrier to accessing research. Thank you for your continued support in championing open access for all.