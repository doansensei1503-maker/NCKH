# k-submodular interdiction problems under distributional risk-receptiveness and robustness: application to machine learning

Computational Management Science. Published: 2025-08-26. 0 citations.

## Authors

- Seonghun Park (Virginia Tech): corresponding author
- Manish Bansal (Virginia Tech): h-index 10; 313 citations; corresponding author

## Topics

- Risk and Portfolio Optimization
- Military Defense Systems Analysis
- Complexity and Algorithms in Graphs

## Funding

- National Science Foundation
  - Novel Modeling and Analytical Approaches for Two-stage Assembly and Related Lot Streaming Problems
  - Modeling and Solution of Planar Facility Location Problems with Uncertainty
- Division of Civil, Mechanical and Manufacturing Innovation

---

# k-submodular interdiction problems under distributional risk-receptiveness and robustness: application to machine learning

## Abstract

We study submodular optimization in adversarial context, applicable to machine learning problems such as feature selection using data susceptible to uncertainties and attacks. We focus on Stackelberg zero-sum games (also referred to as interdiction games) between an attacker (or interdictor) and a defender where the attacker aims to minimize the defender's objective of maximizing a k-submodular function. We allow uncertainties arising from the success of attacks and inherent data noise, and address challenges due to incomplete knowledge of the probability distribution of random parameters. Specifically, we introduce Distributionally Robust k-Submodular Interdiction Problem (DRO k-SIP) and Distributionally Risk-Receptive k-Submodular Interdiction Problem (DRR k-SIP) along with finitely convergent exact algorithms for solving them. When solving the DRO k-SIP, the attacker optimizes their expected payoff with respect to the worst-case probability distribution within the ambiguity set, and thereby have robust attack strategies despite distributional ambiguity. In contrast, the DRR k-SIP identifies attacker strategies with the best-case probability distribution, and identifies critical vulnerabilities for the defender. The optimal values derived from both DRO k-SIP and DRR k-SIP offer a confidence interval-like range for the expected value of the defender's objective function, capturing distributional ambiguity. We conduct computational experiments on instances of feature selection and sensor placement problems, using Wisconsin breast cancer data and synthetic data, respectively.

## Introduction

Submodularity is an important concept in the domain of combinatorial optimization as submodular functions encompass various classes of functions, including weighted coverage, entropy, and mutual information functions (Krause and Golovin 2014) . Consequently, the submodular functions have found extensive use in machine learning with applications such as feature selection (Liu et al. 2013; Wei et al. 2015) , image segmentation (Boykov and Jolly 2001) , data summarization (Lin and Bilmes 2010) , influence maximization (Kempe et al. 2003) , and sensor placement (Krause et al. 2008a, b, c) . Recently, it has been observed that machine learning models are susceptible to unexpected noise associated with the training or testing data, and to the adversarial attacks where an adversary can inject deteriorated training data, thereby leading to inaccuracies in the output results (Goodfellow et al. 2014) . For an example, the feature selection process becomes significantly more complex in adversarial scenarios due to the actions of attackers aiming to degrade model performance through feature removal or label manipulation (Li et al. 2017) .

In this paper, we consider min-max interdiction problem with k-submodular functions that involve two non-cooperating players: an interdictor (or attacker) and a follower (or defender). The attacker with limited budget aims to minimize the defender's objective of maximizing a submodular function by interdicting a subset of the ground set. The attacker's optimal solution identifies the subset of ground set whose disruption would most significantly undermine defender's possible objective and this approach enables the attacker to prioritize the resources effectively, by targeting the most vulnerable components for maximum disruption. We explore this framework across two distinct problems: the Feature Selection Interdiction Problem (FSIP) and the Weighted Coverage Interdiction Problem (WCIP), both characterized by the defender's objective function being submodular. In FSIP, the attacker targets specific data features to degrade the model performance and, as a response, a defender selects an optimal subset from the remaining features that maximizes performance of machine learning predictive models. Similarly, in WCIP, the attacker interdicts certain locations to prevent sensor installation, and the defender then places sensors at the remaining sites to maximize coverage. The objective function of the defender's problem in FSIP and WCIP are defined using submodular functions; refer to Sect. 3.2 for details.

In this paper, we introduce stochastic submodular interdiction problems to handle uncertainties both success of attacks and the data associated with the ground set (e.g., uncertain data corresponding to each feature in a feature selection problem). Specifically, the attacker/interdictor aims to remove components (i.e., features or potential sensor locations) of the ground set to minimize the expected value of the defender's objective function. However, in many applications, the evaluation of expectation is constrained by the limited availability of historical data, which complicates the estimation of true probability distributions associated with uncertain data parameters. To address this additional challenge, we employ distributionally robust optimization (DRO) framework that optimizes objective function for the worst-case probability distribution within a predefined set, known as the ambiguity set (Dupačová 1987; Scarf 2005; Bansal and Zhang 2021; Bansal et al. 2018; Bansal and Mehrotra 2019; Gangammanavar and Bansal 2022) . This framework yields a distributionally robust solution for a risk-averse attacker, thereby offering a robust attacking strategy when the attacker is the main protagonist. From the defender's perspective, the assumption that the attacker's strategy is solely risk-averse could lead to a misjudgment of the attacker's desire for aggressive actions (receptiveness to take risk), potentially leaving the defender unprepared for more risky and impacting tactics. To this end, we introduce distributionally robust submodular interdiction problem (DRO SIP) and a distributionally risk-receptive submodular interdiction problem (DRR SIP). An optimal solution for the DRR SIP emphasizes key vulnerabilities, identifying which elements, if compromised, would most severely degrade their objectives, thereby guiding the development of targeted defensive strategies.

Furthermore, in many practical applications, the challenge often involves selecting multiple disjoint subsets instead of a single subset. For instance, consider the problem where defender aims to maximize area coverage by deploying k ∈ ℤ + dis- tinct types of sensors, each with a unique range, and are constrained to install at most one sensor for each location. This situation underscores the need for a mathematical model that can address the selection of multiple, distinct subsets to optimize a given objective. To incorporate this feature, we employ k-submodular function (Huber and Kolmogorov 2012) , which reduces to standard submodular function when k = 1 , as a defender's objective function in stochastic SIP, DRO SIP and DRR SIP. We denote these generalized problems as stochastic k-SIP, DRO k-SIP and DRR k-SIP, and present exact solution approaches to solve them. This incorporation not only addresses the problem of placing k-types of sensors for maximizing the coverage but also extends applicability of our research to any situation where k-submodular function can be employed (Ohsaka and Yoshida 2015; Singh et al. 2012) .

## Contributions and organization of the paper

As per our knowledge, stochastic k-SIP, DRO k-SIP and DRR k-SIP have not been addressed in current literature for any k ≥ 1 and moreover, deterministic k-SIP has not been studied for k ≥ 2 . We review the literature related to these problems in Sect. 2. In Sect. 3, we present necessary background for submodular and k-submodular functions and introduce the formulations of deterministic k-SIP, stochastic k-SIP, DRO k-SIP and DRR k-SIP. Next, in Sect. 4, we describe exact solution methodologies for solving DRO k-SIP and DRR k-SIP (that subsume both deterministic and stochastic k-SIPs), by introducing families of valid inequalities and embedding them within decomposition-based approaches. In Sects. 5 and 6, we present results of our computational experiments and concluding remarks, respectively.

To evaluate the impact of this paper, we use the Wisconsin breast cancer data (Wolberg et al. 1995) for FSIP and obtain optimal solutions for both attacker (interdicted features) and defender (selected features) by solving deterministic, DRO, stochastic, and DRR k-SIPs for k = 1 . Four Support Vector Classifiers (SVCs) were trained using only the defender-selected features from each problem types and tested against 100 noise-injected scenarios, to estimate the robustness of attacking strategies. Figure 1 illustrates the performance of SVCs, where each dot represents the test accuracy of the SVCs for noise-injected data sets, and the enveloping colored curves represent the frequency of occurrence of these accuracy dots out of the 100 scenarios and two flat lines in the curvature represent the mean (along with mean values) and the median (without mean values). Observe that the test accuracy range for the SVC trained with DRO-SIP solution aligns closely with those trained using solutions from both deterministic and stochastic (risk-neutral) SIPs, i.e., from 89% to 95% . However, the test accuracy range for the SVC trained with the solution from DRR SIP spans from 82% to 96% , presenting a broader distribution compared to other attacking strategies. This suggests that attacking strategy derived from DRR-SIP has the potential to degrade prediction model more significantly compared to other attacking strategies. In a nutshell, this analysis provides not only bounds on the accuracy for varying levels of risk-appetite (ranging from risk-aversion to risk-receptiveness) of decision makers but also returns most vulnerable features of the data set. (Refer to Sect. 5.2 for results of computational experiments conducted on randomly generated instances of weighted coverage problem.)

## Literature review

In this section, we review the literature related to submodular function, k-submodular function, Stackelberg zero-sum games (also referred as interdiction games), and adversarial machine learning including feature selection problems.

Fig. 1 Performance of Support Vector Classifiers (SVCs) on Wisconsin breast cancer data (Wolberg et al. 1995 ) using defender-selected features provided by different modeling framework

## k-submodular functions and their applications

Submodular functions have a wide range of applications. Krause and Golovin (2014) provided a comprehensive survey of the applications of submodularity in machine learning. Vohra and Hall (1993) solved maximal covering problem by leveraging submodular objective function. Likewise, Nemhauser et al. (1978) showed that the objective function of the incapacitated facility location problem can be formulated as a monotone submodular function and provided a greedy algorithm with (1 -1∕e) approximation ratio for solving it. In another direction, Wei et al. (2015) introduced framework for unsupervised data subset selection problem by formulating maximum likelihood estimator function of Naïve Bayes classifier and Nearest Neighbor classifiers as submodular function and selecting the data subset which maximizes this submodular function using the greedy approach. Recently, Kothawade et al. (2022) introduced various submodular information measures for data subset selection with the aim of selecting subsets with desired characteristics.

A generalization of the submodular function, referred to as a k-submodular function, was introduced by Huber and Kolmogorov (2012) . As mentioned earlier, it has been widely applied to the applications such as multi-topic influence maximization problem (Rafiey and Yoshida 2020; Ohsaka and Yoshida 2015) , multi-type sensor placement problem (Ohsaka and Yoshida 2015; Qian et al. 2017 ) and information coverage problem (Qian et al. 2017) . Acknowledging its practicability, most of the research focus on the methodology to maximize k-submodular functions. Ohsaka and Yoshida (2015) introduced a greedy algorithm for monotone k-submodular function maximization under two types of size constraints: an overall cardinality constraint and individual cardinality constraints for each of the k subsets. Their greedy approach achieved approximation ratios of 1/2 and 1/3 for these respective constraints. Expanding upon this, Sakaue (2017) addressed matroid constraints, yielding a 1/2-approximation algorithm, while Tang et al. (2022) focused on nonnegative monotone k-submodular function maximization under knapsack constraints, attaining an approximation ratio of 1 2 -1 2e . While the majority of research has been focused on approximation methods, Yu and Küçükyavuz (2021) offered an exact solution approach. They first introduced valid inequality which is the tight upper approximation of the hypograph of any k-submodular function and incorporate them in the delayed constraint generation method for repeatedly refining hypograph of k-submodular function to solve the problem exactly.

## Stackelberg zero-sum games

The attacker-defender dynamics is commonly modeled through Stackelberg zerosum games. A representative problem of this domain is the Network Interdiction Problem (NIP) (Fulkerson and Harding 1977; Israeli and Wood 2002) , where an attacker aims to disrupt a network of nodes and arcs, thereby hindering a defender's (also known as an evader or follower) ability to transport illegal drugs or nuclear materials. The goal of the defender is to either maximize the flow (Wollmer 1964) or minimize the shortest path (Israeli and Wood 2002) from source node to destination node, and the attacker's aim is to minimize or maximize, respectively, the defender's objective. Israeli and Wood (1999) introduced stochastic network interdiction problem by incorporating uncertain data parameters defined by random variables with known probability distribution. Readers can refer to Smith and Song (2020) for a comprehensive survey on other variants of NIP. Building on the literature, Kang and Bansal (2023) considered incomplete information of probability distribution associated with uncertain parameters in stochastic NIP, and offered adjustments based on varying level of risk-appetite of decision makers in NIP. In another direction, Park and Bansal (2025) extended beyond the conventional formulations of the defender's problem as linear or integer programs. They considered a computational geometry problem of placing multiple rectangular camera view-frames to capture areas with maximum threat as defender's problem. Similarly, Tanınmış and Sinnl (2022) explored a deterministic interdiction game with a monotone 1-submodular function as the defender's objective and presented a branch-and-cut based exact solution approach for solving this problem.

## Machine learning in the presence of adversarial attacks

For the sake of completeness of literature review, we briefly review some advances in adversarial machine learning that are relevant for this paper. Kurakin et al. (2016) pointed that machine learning models are susceptible to the adversarial attacks such as intentionally injected malicious input samples or noise. They emphasized the importance of constructing robust models that perform well in various adversarial scenarios. For feature selection problem, Globerson and Roweis (2006) introduced a problem where a subset of features of test instances is interdicted and thereby the support vector machine model trained using labeled train data with all features, can only rely on the subset of features associated with test data for the classification. This led to a game-theoretic min-max problem allowing defender (i.e., data user) to build a model that is resilient to feature interdiction executed by the attacker. Dekel and Shamir (2008) presented a more efficient algorithm for solving the foregoing problem by taking into account the level of importance of each feature. Both studies optimized the objective function based on the labeled training data, thereby relying provided label information. They developed robust models for test samples, where only a subset of the training data features is available, and different features may be interdicted for different test data points. However, they did not account for uncertainty and incomplete information regarding the probability distribution. Additionally, their approaches depend on the label information, which can be vulnerable to attacks.

In the domain of Graph Neural Networks, addressing adversarial attack on graph structures has become a critical area of research. Dai et al. (2018) proposed reinforcement learning-based effective attacking strategy by modifying or deleting edges of the graph structure where the model learns to attack the graph from the classifier's prediction. Xu et al. (2019) also introduced a gradient-based attack method to obstruct the processing of graph structured data by data users, and adversarial learning techniques for graph neural network to build more robust models against such attacks. As per our knowledge, the aforementioned studies do not incorporate the following features: uncertainty in the data, incomplete information of probability distribution, and adjustments based on risk-appetite of a decision maker.

## k-submodular interdiction problems without and with uncertainty: formulations and applications

In this section, we provide some definitions necessary to introduce formulations of four problems: Deterministic, Stochastic (Risk-Neutral), Distributionally Robust (DRO), and Risk-Receptive (DRR) k-SIPs. We also present two applications of these formulations, i.e., feature selection interdiction problem and weighted coverage interdiction problem, that we employ for our computational experiments as well.

Definition 1 (Submodular Function) Let N = {1, … , n} be a non-empty finite ground set, and let 2 N denote the power set of N, i.e., the set of all subsets of N.

A function f ∶ 2 N → ℝ is a monotone submodular if for every A ⊆ B ⊆ N and i ∈ N ⧵ B , the following diminishing returns property holds:

where i (A) and i (B) denotes the marginal gain of adding element i to set A and B, respectively.

Definition 2 (Set of k Disjoint Sets) For k ≥ 1 and N = {1, … , n} , we denote a set of all k disjoint subsets of N by

Definition 3 (k-Submodular Function) A function f ∶ 𝕏(N, k) → ℝ is a k-submod- ular function if for any X = (X 1 , … , X k ) and Y = (Y 1 , … , Y k ) ∈ (N, k) , the follow- ing holds:

X ⊓ Y = X 1 ∩ Y 1 , … , X k ∩ Y k and Definition 4 (Marginal Gains for k-Submodular Functions) Given X ∈ (N, k) , for any q ∈ {1, … , k} , i ∈ N ⧵ ⋃ k r=1 X r

, the marginal gain of adding i to X q is defined as

(1) i (A) = f (A ∪ {i}) -f (A) ≥ f (B ∪ {i}) -f (B) = i (B), (N, k) = (Z 1 , … , Z k ) ∶ Z q ⊆ N for all q ∈ {1, … , k} and Z q ∩ Z q � = � for q ≠ q � . (2) f (X) + f (Y) ≥ f (X ⊓ Y) + f (X ⊔ Y) X ⊔ Y = ⎧ ⎪ ⎪ ⎨ ⎪ ⎪ ⎩ (X i ∪ Y i ) ⧵ k � q = 1 q ≠ i (X q ∪ Y q ), ⎫ ⎪ ⎪ ⎬ ⎪ ⎪ ⎭ k i=1 If function f is k-submodular, then for every X, Y ∈ (N, k) such that X r ⊆ Y r for all r ∈ {1, … , k},

Definition 5 (k-Submodular Maximization) Given a set of problem dependent feasible solutions S ⊆ (N, k) , the k-submodular maximization problem is defined as:

For any S ∈ (N, k) , we can write f (S) = f (s) where s = (s 1 , … , s k ) ∈ {0, 1} kn and s q,i = 1 when i ∈ S q , and s q,i = 0 otherwise for all q ∈ {1, … , k} and i ∈ N.

## Formulations for k-SIPs without and with uncertainty

To illustrate the formulation of the deterministic k-submodular interdiction problem, we consider an example of the weighted coverage interdiction problem. In this problem, an interdictor intends to prevent a defender from installing sensor of type q ∈ {1, … , k} at location i ∈ N by minimizing the defender's objective of maximiz- ing coverage. The interdictor's decision variable x q,i = 1 if he decides to block the installation of a type q sensor at sites i and 0 otherwise. In contrast, we denote the defender's decisions by S = (S 1 , … , S k ) ∈ (N, k) where S q represents a set of loca- tions where the defender choose to place type q ∈ {1, … , k} sensors. We assume that both players are subject to budget limitations for each sensor type q ∈ {1, … , k} , denoted as A q and D q for the interdictor and defender, respectively. We formulate the deterministic k-submodular interdiction problem as:

Deterministic k-SIP q,i (X) = f (X 1 , … , X q ∪ {i}, … , X k ) -f (X). q,i (X) ≥ q,i (Y) for all i ∈ N ⧵ k ⋃ r=1

Y r and q ∈ {1, … , k}.

(3) max{f (S) ∶ S ∈ S}.

(4a) min x∈X Φ D (x) (4b) where X ∶= x ∈ {0, 1} kn ∶ n ∑ i=1 x q,i ≤ A q , ∀q ∈ {1, … , k}, k ∑ q=1 x q,i ≤ B i , ∀i ∈ N , (4c) Φ D (x) ∶= max f (S) ∶ S ∈ (N, k), s q,i ≤ 1 -x q,i , ∀q ∈ {1, … , k}, ∀i ∈ N, (4d) n ∑ i=1 s q,i ≤ D q , ∀q ∈ {1, … , k} .

In the (4b), first constraint enforces the budget limits for the interdictor for each q ∈ {1, … , k} , and the second constraint imposes a per-site limit, i.e., at most B i sen- sor types can be blocked at each location i ∈ N . The constraint in (4c) indicates that the defender cannot place sensor type q ∈ {1, … , k} at location i ∈ N if it has been blocked by the interdictor's solution x . Constraint (4d) enforces defender's budget limits for each q ∈ {1, … , k}.

To incorporate uncertainty into problem (4), we introduce two random variables: a parameter D that affects the defender's k-submodular objective function, and a binary vector ∈ {0, 1} n representing the success of attacks on elements of the ground set N. Let Ω ∶= { 1 , … , |Ω| } be a finite set of possible realizations of ( , D) , and each scenario ∈ Ω corresponds to a realization ( , D ) with associ- ated probability p .

The realization D governs the marginal contributions of elements in the objec- tive, while determines which elements are successfully interdicted and thus modifies the defender's feasible set. Specifically, we denote the scenario-dependent submodular function as f (⋅) ∶= f (⋅;D , ) , where the functional form is fixed (as a k-submodular function in our case), but its evaluation varies across scenarios due to the realization of the random parameters. Moreover, contrary to the assumption in problem ( 4 ) that all attacks are successful, we now assume that an attack on location i ∈ N for sensor type q ∈ {1, … , k} is successful in scenario ∈ Ω if and only if i ⋅ x q,i = 1 , where = ( 1 , … , n ) . After observing the attacker's solution x ∈ X and a realization of uncertainties ∈ Ω , the defender selects subset of avail- able items, denoted by S , to maximize its k-submodular function. For ∈ Ω , the defender's problem is defined as If probability distribution P associated with random parameters is known, we get Stochastic (Risk-Neutral) k-SIP where P [⋅] is an expectation operator.

When complete information of the probability distribution P is not known and it belongs to a predefined ambiguity set , we formulate Distributionally Risk-Receptive k-Submodular Interdiction Problem (DRR k-SIP) and Distributionally Robust k-Submodular Interdiction Problem (DRO k-SIP) with the predefined ambiguity set as follows.

DRR k-SIP (5a) Q (x, ) ∶= max f (S ) ∶ S ∈ (N, k), (5b) s q,i ≤ 1 -x q,i i , ∀q ∈ {1, … , k} and i ∈ N, (5c) n ∑ i=1 s q,i ≤ D q , ∀q ∈ {1, … , k} . (6) min x∈X Φ N (x) ∶= P [Q (x, )], DRO k-SIP

where the inner minimization and maximization with respect to the ambiguity set handle the risk-receptiveness and risk-aversion of the attacker by selecting best-case and worst-case distributions, respectively. In case | | = 1 , formulations ( 7 ) and ( 8 ) reduce to (6) . Also, when |Ω| = 1 , formulations ( 6 ), ( 7 ), and (8) reduce to (4).

## Remark 1

The general formulations for distributionally risk-receptive k-SIP (7) and distributionally robust k-SIP (8) can accommodate any choice of ambiguity set such as Wasserstein metric (Gao and Kleywegt 2023) , moment information (Delage and Ye 2010), -divergence (Bayraksan and Love 2015) , and many more, and the solution approaches presented in this paper are applicable for these ambiguity sets. In Sect. 4, we provide sufficient conditions for the ambiguity sets under which the proposed approaches are finitely convergent.

## Feature selection interdiction problem: an application of 1-SIP

Feature selection is a fundamental problem in machine learning, where the goal is to identify a subset of relevant features that contribute most significantly to the predictive performance of a machine learning model. This process not only enhances model interpretability but also improves efficiency by reducing dimensionality and mitigating overfitting issues. Within this context, this paper addresses a specific challenge associated to the feature selection problem in the presence of an adversary. Specifically, data sets are often compromised through targeted attacks on specific features, thereby impacting the performance of predictive models employed by defenders. In our formulation, the attacker strategically selects a subset of features to be interdicted (e.g., corrupted or blocked) before the defender acts. This setting is modeled as an interdiction game, where the attacker acts as the leader and anticipates how the defender will respond. After observing the attack, the defender selects an unaffected subset of features to train the model, aiming to mitigate the degradation in predictive performance. Submodular functions are employed to assist in this feature selection process, a method proven effective by Liu et al. (2013) ; Lin and Bilmes (2009) for choosing subset of features. This strategy is centered around the use of selected features for model training and focusing on maintaining model efficacy rather than enhancing performance directly. ( 7 )

min x∈X Φ R (x) ∶= min P∈ P [Q (x, )] (8) min x∈X Φ A (x) ∶= max P∈ P [Q (x, )]

Mathematically, FSIP is defined as follows. Let N = {1, … , n} be the index set of features, and let X i and X j denote the i-th and j-th feature vectors in the dataset D ∈ ℝ m×n , each represented as a length-m vector over m data points. The similarity score w i,j (≥ 0) between features i and j is computed using a measure such as mutual information or cosine similarity between X i and X j , depending on the application and data type. Then, function f ∶ 2 N → ℝ defined as is a monotone submodular function (Liu et al. 2013) . This function evaluates a given set S ∈ N by selecting, for each i ∈ N , a feature j ∈ S that has the highest similarity to i as given by w i,j , and then aggregating these values. Using this function, we solve problems ( 6 ), ( 7 ), and ( 8 ) and obtain optimal solutions for an attacker and defender. For details on the experimental setup and computational results, please refer to Sect. 5.1.

## Weighted sensor coverage interdiction problem as k-SIP

Consider a set N = {1, … , n} of potential sites for installation of sensors that are of k different types depending on their monitoring ranges. Let i,q be the reward obtained by covering site i ∈ N using sensor type q ∈ {1, … , k} . However, only one sensor can be placed at each site, and at most D q sensors of type q ∈ {1, … , k} can be installed. Let S = (S 1 , S 2 , … , S k ) ∈ (N, k) denotes a feasible sensor placement strategy with S q representing the set of locations where type q sensors are placed. For each installation site j ∈ N and type q ∈ {1, … , k} , let R q (j) ⊆ N denote the set of sites covered when a type-q sensor is installed at j. Given a deployment S , define the set of types that actually cover site i by Then the total reward is given by the k-submodular function f ∶ (N, k) → ℝ , i.e., (Here, the maximum over an empty set equals 0.) In the interdiction framework, the attacker first selects a blocking strategy x ∈ X to disable specific sensor placements. Given this interdiction, the defender chooses a placement strategy S = (S 1 , … , S k ) that maximizes the k-submodular reward f (S) under uncertainty. The attacker's goal is to reduce the defender's utility by anticipating this optimal adaptation. Again, using this function, formulations ( 6 ), (7), and (8) lead to weighted sensor coverage interdiction problem under uncertainty. In Sect. 5.2, we describe the experimental setup and results in details.

f (S) = ∑ i∈N max j∈S w i,j C i (S) ∶= q ∈ {1, … , k} | | i ∈ ⋃ j∈S q R q (j) . f (S) = ∑ i∈N max q∈C i (S) i,q .

## Solution methodologies: valid inequalities and algorithms

We present valid inequalities for deterministic, DRO k-SIP and DRR k-SIP in Sect. 4.1, and decomposition-based exact approaches for solving DRO k-SIP and DRR k-SIP in Sect. 4.2. Specifically, we introduce tight lower approximations for the objective functions of problems ( 4 ), ( 6 ), ( 7 ) and ( 8 ) using affine functions that lead to inequalities, which are referred to as valid inequalities (or cutting planes). These inequalities are used to iteratively refine the lower bounds of the objective functions within a decomposition framework, thereby ensuring a global optimal solution Sect. (4.2). Note that these objective functions Φ D (x) , Φ N (x) , Φ R (x) , and Φ A (x) are non-convex, non-concave, and non-submodular. This complicates the application of known optimization techniques, such as gradient methods or submodular cuts, to optimize them.

Recall that in this paper we assume a finite number of scenarios, i.e. |Ω| < ∞ . In the literature, problems with continuous support set have also been studied, where the second-stage problem is defined as a linear or mixed-integer linear program (Kang and Bansal 2025) and duality-based approaches are used to derive convex approximations or reformulations (Gao and Kleywegt 2023) . However, these approaches are dependent on the selection of the ambiguity set and lead to different reformulations. In contrast, the approaches presented in this paper are applicable to any general ambiguity set.

## Valid inequalities

The term "valid" in the valid inequality implies that all feasible solutions satisfy this inequality, and hence, the inequality is valid. In the following theorems, we present these inequalities and, for the sake of ease for the reader, all validity proofs are provided in Sect. 4.3. These inequalities provide a lower bounding approximation of the non-submodular function using affine function that we use within our decomposition algorithms for solving deterministic, stochastic, DRO, and DRR k-SIPs.

Theorem 1 Given an attacker's solution x and associated defender's optimal solu- tion Ŝ , i.e., Φ D (x) = f ( Ŝ) in Formulation (4), the following inequality is valid for all x ∈ X:

where q,i (� � �) is the marginal gain of adding item i to q th empty set in ∅ ∅ ∅ , where ∅ ∅ ∅ is the tuple consisting of k empty sets.

Theorem 2 Given an attacker's solution x and associated defender's solution in For- mulation (4), denoted by Ŝ = ( Ŝ1 , … , Ŝk ) with an arbitrary permutation of elements in Ŝq ∶= {i q,1 , … , i q,T q } for q ∈ {1, … , k} . The following inequality is valid for prob-

(9) Φ D (x) ≥ Φ D (x) - k ∑ q=1 ∑ i∈ Ŝq 𝜌 q,i (� � �)x q,i

lem (4) for any x ∈ X and it dominates inequality (9), i.e., it provides a tighter lower bound approximation in comparison to (9):

where Ŝq,(t) = ( Ŝ1 , … , Ŝ� q,(t) , �, … , �) such that Ŝ� q,(t) = {i q,1 , … , i q,t-1 } for 2 ≤ t ≤ T q and Ŝ1,(1) = � � �.

Theorem 3 Given an attacker's solution x and associated defender's optimal solu- tions { Ŝ } ∈Ω in formulation (6). The following inequality is valid for all x ∈ X:

where {p } ∈ in the case where | | = 1 , and Ŝ q,(t) is defined similar to Ŝq,(t) in Theorem 2.

Theorem 4 Given an attacker's solution x and associated defender's optimal solution { Ŝ } ∈Ω in formulation (7), the following inequality is valid for all x ∈ X:

where for i ∈ N and q ∈ {1, … , k}, Theorem 5 Given an attacker's solution x and associated defender's optimal solu- tions { Ŝ } ∈Ω in formulation (8). Then, the following inequality is valid for all

where {p 𝜔 } 𝜔∈Ω ∈ arg max P∈ ∑ 𝜔∈Ω p 𝜔 f 𝜔 ( Ŝ𝜔 )

and Ŝ q,(t) is defined similar to Ŝq,(t) in Theorem 2.

Observation 6 Inequalities (10), ( 11 ), (12), and (13) are tight (hold at equality) for x = x.

(10) Φ D (x) ≥ Φ D (x) - k ∑ q=1 T q ∑ t=1 𝜌 q,i q,t ( Ŝq,(t) )x q,i q,t , (11) Φ N (x) ≥ Φ N (x) - k ∑ q=1 ∑ 𝜔∈Ω | Ŝ𝜔 q | ∑ t=1 p 𝜔 𝜌 𝜔 q,i 𝜔 q,t ( Ŝ𝜔 q,(t) )𝜉 𝜔 i 𝜔 q,t x q,i 𝜔 q,t , (12)

Φ R (x) ≥ Φ R (x) - k ∑ q=1 ∑ i∈N max P∈ ∑ 𝜔∈Ω p 𝜔 𝜌 𝜔 q,i (� � �)ŷ 𝜔 q,i 𝜉 𝜔 i x q,i , ŷ𝜔 q,i = 1 if i ∈ Ŝ𝜔 q , 0 otherwise. (13) Φ A (x) ≥ Φ A (x) - k ∑ q=1 ∑ 𝜔∈Ω | Ŝ𝜔 q | ∑ t=1 p𝜔 𝜌 𝜔 q,i 𝜔 q,t ( Ŝ𝜔 q,(t) )𝜉 𝜔 i 𝜔 q,t

## Decomposition algorithms for DRR and DRO k-SIPs

Since formulations (4) and ( 6 ) are special cases of DRR k-SIP, i.e., (7), we present decomposition algorithm for the latter to avoid repetition. Our decomposition algorithm incorporates inequalities (12) to refine the lower bound for problem (7) during each iteration, as detailed in Algorithm 1. The algorithm begins with an initialization stage where the iteration counter L = 1 , the upper bound ub drr ← ∞ , the lower bound lb drr ← -∞ , and an initial feasible solution x1 is selected from the set X . In each itera- tion L ≥ 1 , we set x to xL and solve the defender's problem for every scenario ∈ Ω , as outlined in Line 4, to obtain f ( Ŝ ) . Subsequently, in lines 6 and 7, we obtain an extremal optimal probability distribution by solving distribution separation problem:

and then compute Φ R (x) = ∑ 𝜔∈Ω p𝜔 f 𝜔 ( Ŝ𝜔 ) .

Notice that the distribution separation problem is a linear program when the ambiguity set is a polyhedron. In the literature, it has been showcased that many well-known families of ambiguity sets such as moment-based, Wasserstein distance-based, and total variation distance-based can be characterized using linear constraints.

If Φ R (x) is smaller than the current upper bound ub drr , we update ub drr to the value of Φ R (x) and the best known solution x * to x . Subsequently, we derive and add inequality (12) to a lower bound approximation model from the previous iteration, M L-1 DRR , obtaining M L DRR : which is a tighter lower bound approximation. Note that to derive inequality in Line 11, we solve distribution separation problem for i ∈ N and q ∈ {1, … , k} . Then, we solve M L DRR , L ≥ 1 , in Line 12 to get an optimal solution ( L+1 , xL+1 ) and update the best-known lower bound lb drr to L+1 . We terminate the algorithm when the optimality gap ( ub drr -lb drr ) lies within a predetermined threshold .

{p 𝜔 } 𝜔∈Ω ∈ arg min P∈ ∑ 𝜔∈Ω p 𝜔 f 𝜔 ( Ŝ𝜔 ) (14) lb drr ∶= min x∈X (15) s.t. 𝜂 ≥ Φ R (x) - k ∑ q=1 ∑ i∈N max P∈ ∑ 𝜔∈Ω p 𝜔 𝜌 𝜔 q,i (� � �)ŷ 𝜔 q,i 𝜉 𝜔 i x q,i for x ∈ {x 1 , … , xL }

Algorithm 1 Decomposition Method for the DRR k-SIP (7)

Theorem 7 Algorithm 1 solves DRR k-SIP to global optimality in finite iterations if distribution separation problem, line 6 in Algorithm 1, can be solved in finite iterations.

Proof Refer to Sect. 4.3. ◻

## Remark 2

The assumption in Theorem 7 holds when the ambiguity set is either polyhedral or defined by mixed-binary constraints, as a finitely converging oracle exists for solving the corresponding distribution separation problem.

Remark 3 Algorithms for DRO, Deterministic, and Risk-Neutral k-SIP. Algorithm 1 with inequalities (10),( 11 ) and ( 13 ) in Line 11 provide an exact algorithm for solving problem (4), ( 6 ) and ( 8 ) respectively.

## Proof of Theorems 1-5 and Theorem 7

Lemma 8 (Yu and Küçükyavuz 2021) Let f be a monotone k-submodular function.

For any Y, Z ∈ (N, k) , the following inequality holds:

Proof of Theorem 1 For a feasible attacker's solution x = (x 1 , … , x k ) , let N x = ∪ k q=1 N x q be the set of items interdicted by x where N x q = {i ∈ N ∶ x q,i = 1} for q ∈ {1, … , k} . We define S = (S 1 , … , S k ) , where S q = Ŝq ⧵ N x q for q ∈ {1, … , k} . From the definition, it follows that S q is a subset of Ŝq , and ∑ n i=1 s q,i ≤ ∑ n i=1 ŝq,i ≤ D q holds. Therefore, S is a feasible defender's solution for the attacker's solution x . Sub- sequently, referring to (16), we derive the following: For any p, q ∈ {1, … , k} with p ≠ q , Ŝq ∩ Ŝp = � , and since S p ⊆ Ŝp , equality (18) holds. Similarly, we know that Ŝq ⧵ ⋃ k r=1 S r = Ŝq ⧵ S q and for i ∈ S q , x q,i = 0 , thereby (19) holds. Finally, inequality (20) is established from the diminishing return property of the monotone k-submodular function. Thus, we have ◻ Proof of Theorem 2 For an attacker's solution x , let S q = Ŝq ⧵N x q and S q,(t) = (S 1 , … , S � q,(t) , �, … , �) where S � q,(t) = Ŝ� q,(t) ⧵N x q for 2 ≤ t ≤ T q and q ∈ {1, … , k} . From the feasibility of S for x , the following holds:

(16) f (Y) ≤ f (Z) + k � q=1 � i∈Y q ⧵ ⋃ k r=1 Z r q,i (Z) + k � q=1 � p∈{1,…,k}⧵{q} � i∈Y q ∩Z p q,i (� � �). (17) f ( Ŝ) ≤ f (S) + k � q=1 � i∈ Ŝq ⧵ ⋃ k r=1 S r 𝜌 q,i (S) + k � q=1 � p∈{1,…,k}⧵{q} � i∈ Ŝq ∩S p 𝜌 q,i (� � �) (18) = f (S) + k � q=1 � i∈ Ŝq ⧵ ⋃ k r=1 S r 𝜌 q,i (S) (19) = f (S) + k ∑ q=1 ∑ i∈ Ŝq 𝜌 q,i (S)x q,i (20) ≤ f (S) + k ∑ q=1 ∑ i∈ Ŝq 𝜌 q,i (� � �)x q,i . (21) Φ D (x) ≥ f (S) ≥ f ( Ŝ) - k ∑ q=1 ∑ i∈ Ŝq 𝜌 q,i (� � �)x q,i = Φ(x) - k ∑ q=1 ∑ i∈ Ŝq 𝜌 q,i (� � �)x q,i .

From the definition of S q,(t) , S q ⊆ Ŝq and S � q,(t) ⊆ Ŝ� q,(t) holds for all q ∈ {1, … , k} and t ∈ {1, … , T q } and thereby, inequality ( 22 ) holds from the diminishing return prop- erty of k-submodular function. It is worth to note that this inequality dominates inequality (9) since q,i q,t (� � �) ≥ q,i q,t ( Ŝq,(t) ) for all t ∈ {1, … , T q } for q ∈ {1, … , k} . ◻

## Proof of Theorem 3

The proof follows the same arguments as those of Theorem 4 and Theorem 5 with a singleton ambiguity set, i.e., | | = 1 . ◻ Proof of Theorem 4 Given x ∈ X , let { S } ∈Ω be an optimal defender's solution, and {p } ∈Ω be an associated extremal probability distribution, i.e., Additionally, for ∈ Ω , define N x = ∪ k q=1 N xq as the set of items interdicted by the attacker's solution x , where

N 𝜔 xq = {i ∈ N ∶ xq,i ⋅ 𝜉 𝜔 i = 1} for q ∈ {1, … , k} . For ∈ Ω , we define {S } ∈Ω = (S 1 , … , S q ) where S 𝜔 q = S𝜔 q ⧵ N 𝜔 xq for all q ∈ {1, … , k} ,

∈ Ω . This ensures that {S } ∈Ω is a feasible defender's solution for the given x . Then, ( 22 )

Φ D (x) ≥ f (S) = 𝜌 1,i 1,1 (S 1,(1) )(1 -x 1,i 1,1 ) + ⋯ + 𝜌 1,i 1,T 1 (S 1,(T 1 ) )(1 -x 1,i 1,T 1 ) + 𝜌 2,i 2,1 (S 2,(1) )(1 -x 2,i 2,1 ) + ⋯ + 𝜌 2,i 1,T 2 (S 2,(T 2 ) )(1 -x 2,i 2,T 2 ) ⋮ + 𝜌 k,i k,1 (S k,(1) )(1 -x k,i k,1 ) + ⋯ + 𝜌 k,i 1,T k (S k,(T k ) )(1 -x k,i k,T k ) = k ∑ q=1 T q ∑ t=1

q,i q,t (S q,(t) )(1x q,i q,t )

≥ k ∑ q=1 T q ∑ t=1 𝜌 q,i q,t ( Ŝq,(t) )(1 -x q,i q,t ) (23) = Φ D (x) - k ∑ q=1 T q ∑ t=1 𝜌 q,i q,t ( Ŝq,(t) )x q,i q,t . {p 𝜔 } 𝜔∈Ω ∈ arg min P∈ ∑ 𝜔∈Ω p 𝜔 f 𝜔 ( S𝜔 ). (24a) Φ R (x) = ∑ 𝜔∈Ω p𝜔 f 𝜔 ( S𝜔 ) ≥ ∑ 𝜔∈Ω p𝜔 f 𝜔 (S 𝜔 )

Inequality (24a) holds from the feasibility of set {S } ∈Ω for the attacker's solution x and inequality (24b) follows from (25). Since Φ R (x) = min P∈ P [Q (x, )] , ine- quality (24c) holds. Also, from the definition of ŷ q,i , inequality (21) holds. Finally, inequality (24e) holds because q,i (� � �), ŷ q,i , i and xq,i are non-negative for all q ∈ {1, … , k} and i ∈ N and {p } ∈Ω is a feasible solution for the maximization problem in inequality (24e). ◻

## Proof of Theorem 5

For any feasible attacker's solution x , define S = (S 1 , … , S q )

x q for all q ∈ {1, … , k} and ∈ Ω . From the definition, {S } ∈Ω is a feasible defender's solution for the given x . Referring to (21), the following holds for all ∈ Ω: Moreover, from ( 22 ), the following inequality holds for all ∈ Ω:

Let {p 𝜔 } 𝜔∈Ω ∈ arg max P∈ ∑ 𝜔∈Ω p 𝜔 f (S 𝜔 ) . Then, (24b) ≥ � 𝜔∈Ω p𝜔 ⎛ ⎜ ⎜ ⎝ f 𝜔 ( Ŝ𝜔 ) - k � q=1 � i∈ Ŝ𝜔 q 𝜌 𝜔 q,i (� � �)𝜉 𝜔 i xq,i ⎞ ⎟ ⎟ ⎠ (24c) ≥ Φ R (x) - k ∑ q=1 ∑ 𝜔∈Ω ∑ i∈ Ŝ𝜔 q p𝜔 𝜌 𝜔 q,i (� � �)𝜉 𝜔 i xq,i (24d) = Φ R (x) - k ∑ q=1 ∑ i∈N ∑ 𝜔∈Ω p𝜔 𝜌 𝜔 q,i (� � �)ŷ 𝜔 q,i 𝜉 𝜔 i xq,i (24e) ≥ Φ R (x) - k ∑ q=1 ∑ i∈N max P∈ ∑ 𝜔∈Ω p 𝜔 𝜌 𝜔 q,i (� � �)ŷ 𝜔 q,i 𝜉 𝜔 i xq,i . (25) f 𝜔 (S 𝜔 ) ≥ f 𝜔 ( Ŝ𝜔 ) - k ∑ q=1 ∑ i∈ Ŝ𝜔 q 𝜌 𝜔 q,i (� � �)𝜉 𝜔 i x q,i . (26) f 𝜔 (S 𝜔 ) ≥ f 𝜔 ( Ŝ𝜔 ) - k ∑ q=1 T 𝜔 q ∑ t=1 𝜌 𝜔 q,i 𝜔 q,t ( Ŝ𝜔 q,(t) )𝜉 𝜔 i 𝜔 q,t x q,i 𝜔 q,t . (27a) Φ A (x) ≥ ∑ 𝜔∈Ω p𝜔 f 𝜔 (S 𝜔 )

From the feasibility of S for given x , (27a) holds. Inequality ( 27b ) is based on the definition of {p } ∈Ω . From ( 26 ), ( 27c ) and (27d) follow. ◻

## Proof of Theorem 7

Given that Ω is a set of finite possible realizations, we solve finite |Ω| number of subproblems in each iteration of the while loop (steps from line 2 to line 15). For each subproblem (a k-submodular maximization problem), an optimal solution can be found in a finite iterations, given that the ground set N = {1, … , n} has a finite number of elements (Yu and Küçükyavuz 2021). Addi- tionally, we solve the master problem (a mixed-binary problem) once and solve distribution separation problem in line 6 and 7) at most nk number of times. Assuming the existence of an algorithm that converges in finite iterations for distribution separation problem (line 6 and 7), the steps from line 2 to line 15 will also take finite number of iterations for any counter L. Now, we only need to prove that steps from line 2 to line 15 iterate finite number of times, i.e., L is finite, until the algorithm converges to an optimal solution. Consider an iteration L = t < ∞ . Suppose we obtain optimal solution (x t , t ) by solving the master problem M t DRR , where t = lb drr . If there is no optimality cut separating (x t , t ) , then this solution is feasible for the DRO k-SIP, implying t = Φ R (x t ) = ub drr . Hence, t = lb drr = ub drr , which satisfies termination condition, and we have optimal solution in the finite iterations (at iteration t).

If there exists an optimality cut separating (x t , t ) , it will be added as in line 11 and the process (while loop) continues. Assume we obtain an optimal master solution (x u , u ) in iteration u where u > t . If we already visit x u in previous iterations, this implies (x u , u ) is a feasible solution of the DRR k-SIP and no new optimality cut will be added. We already show that in this case, algorithm will be terminated with the optimal solution (x u , u ) . Finally, if (x u , u ) is the new solution we never visited before, the new optimality cut will be added and algorithm will be continued. Since the attacker's solution x is a vector of binary variables, there exists finite num- ber of feasible attacker's solution that can be visited. Consequently, the algorithm will be terminated in finite iterations with an optimal solution because of Observation 6 .

◻ (27b) ≥ ∑ 𝜔∈Ω p𝜔 f 𝜔 (S 𝜔 ) (27c) ≥ � 𝜔∈Ω p𝜔 ⎛ ⎜ ⎜ ⎝ f 𝜔 ( Ŝ𝜔 ) - k � q=1 � Ŝ𝜔 q � � t=1 𝜌 𝜔 q,i 𝜔 q,t ( Ŝ𝜔 q,(t) )𝜉 𝜔 i 𝜔 q,t x q,i 𝜔 q,t ⎞ ⎟ ⎟ ⎠ (27d) = Φ A (x) - k ∑ q=1 ∑ 𝜔∈Ω | Ŝ𝜔 q | ∑ t=1 p𝜔 𝜌 𝜔 q,i 𝜔 q,t ( Ŝ𝜔 q,(t) )𝜉 𝜔 i 𝜔 q,t

## Results of computational experiments

In this section, we present the computational results for solving DRO k-SIP, DRR k-SIP, risk-neutral (stochastic) k-SIP, and deterministic k-SIP instances. The evaluation is divided into two categories based on the objective function of the defender: k = 1 and k = 2 submodular function in feature selection interdiction problem (Sect. 5.1) and weighted coverage interdiction problem (Sect. 5.2), respectively.

For both problems, we set B i = 1 for all i in the constraint 4b, thereby limiting the attacker to interdicting at most one feature or sensor type per element of the ground set. The algorithms were implemented in Python 3.8.5 with the Gurobi 9.5.2 optimization solver and the experiments were conducted using Intel Xeon(R) W-2255 processor (3.7 GHz) with 32GB RAM. We consider two types of ambiguity set that are widely used in the literature: Moment matching set and Wasserstein ambiguity set.

The moment matching set, denoted by M , is defined by constraining the first moments of a family of m predefined functions, f ∶ Ω → ℝ , for = 1, … , m . These functions are considered real-valued and measurable with respect to the sample space Ω and its sigma-algebra F (on which the expectation operator [⋅] is defined). For each scenario ∈ Ω , f ( ) represents the realized value of the -th random quantity of interest (e.g., f ( ) could represent elements such as i from the success of attack vector or specific feature values derived from the realized dataset D .

For each such function f (which represents a random variable), its empirical mean (i.e., sample average) can be calculated as f = ∑ ∈Ω f ( )∕�Ω� . Given a tol- erance parameter M ≥ 0 for each f , corresponding lower and upper bounds for its true first moment, denoted u and ū respectively, can, for example, be obtained as u = (1 -M )f and ū = (1 + M )f . The moment matching ambiguity set M is then defined as:

where P [f ] = ∑ ∈Ω p f ( ) represents the expected value of the random variable f under a specific probability distribution P = {p } ∈Ω .

In contrast, the Wasserstein ambiguity set is a set of probability distributions within a given W (> 0) distance from a reference distribution P * = {p * } ∈Ω and is defined as:

M ∶= {p 𝜔 } 𝜔∈Ω ∶ u 𝜆 ≤ P [f 𝜆 ] ≤ ū𝜆 ∀𝜆 = 1, … , m, ∑ 𝜔∈Ω p 𝜔 = 1;p 𝜔 ≥ 0, ∀𝜔 ∈ Ω , (29) W ∶= � P = {p } ∈Ω ∶ � ∈Ω p = 1; � i ≠ j ∈Ω ‖ i -j ‖ 1 v i , j ≤ W ; � j ∈Ω v i , j = p i , for all i ∈ Ω; � i ∈Ω v i , j = p * j , ∀ j ∈ Ω; p ≥ 0, for all ∈ Ω; v i , j ≥ 0, ∀ i , j ∈ Ω � .

## Instance generation and setting

For FSIP instances, we use Wisconsin breast cancer data set ( D ), which is widely recognized in the field of medical informatics for research purposes (Wolberg et al. 1995) . This data set is available from the UCI Machine Learning Repository (Carrizosa et al. 2008; De Loera et al. 2017 ) and consists of 569 data points each representing a patient. Each patient is described by n = 30 features derived from digitized images of breast mass biopsies. The data set is primarily used for binary classification tasks within machine learning frameworks. We assume that each data point inherently possesses uncertainty, indicating potential noise within each data point. Specifically, the "true" data point exists within a ball of radius (≥ 0) that is cen- tered around each data point in D.

Utilizing the data set D , we generated multiple data sets, {D } ∈Ω , to repre- sent a set of distinct possible realizations of the true data. For each data set D , ∈ Ω , every feature value of the each observed data in D was perturbed by add- ing uniformly distributed random noise within the range defined by = 0.1 . This means that in D , ∈ Ω , all data points are perturbed independently but concur- rently based on the original data set D , ensuring that we generated distinct data sets without cross-combining perturbed data points from different realizations. Furthermore, corresponding to each variant of the data set, we generate sets of binary vectors, ∈ {0, 1} n , ∈ Ω , indicating the success of the attack on feature i if i = 1 . These vectors are generated from the Bernoulli distribution with a probability 0.75, meaning i = 1 with probability 0.75 for i ∈ {1, … , n} . Finally, we fix the number of scenarios |Ω| to 100.

## In sample test: impact of solutions on accuracy of SVC models

Using {D } ∈Ω , we solve DRO, Risk-Neutral and DRR 1-SIP using the proposed decomposition algorithms and obtain optimal solutions for attackers ( x RA , x RN , x RR ) and for defenders across different data realizations ( {S RA } ∈Ω , {S RN } ∈Ω , {S RR } ∈Ω ). We also solve the deterministic problem (4) using original data set D to find an optimal attacker's solution x DT . Subsequently, for {D } ∈Ω , we obtained a set of defender's solution {S DT } ∈Ω when attacker's solution is fixed to x DT . Then, for each scenario ∈ Ω , we partitioned the data set D into training and test sets using a 70:30 split. We trained four SVCs using the train data from D , however, each with defender selected features S DT , S RA , S RN and S RR respectively. The impact of attack- ing strategies was assessed by comparing the test accuracy of the SVC models for test data from D . For the moment matching set with M = 0.05 , the results are visu- alized in Fig. 2 where each dot represents test accuracy of SVC that is trained with defender selected features under each model setting across all ∈ Ω . Each violin plot's outline encodes the full distribution of accuracy values, with colors distinguishing the four models (Deterministic, DRO, Risk-neutral, DRR). Inside each plot, the horizontal bar at the center marks the mean accuracy, while the top and bottom ticks indicate the maximum and minimum accuracies, which are also annotated numerically.

In Fig. 2a , observe that the attacker's solution x RA achieves the lowest maximum test accuracy, 95% , among the four evaluated problems, indicating its robustness from the attacker's perspective, as higher accuracy is undesirable for the attacker. However, this solution could not degrade model performance as significantly as the attacker's solution x RR , which can reduce performance to 82% but also paradoxically permits accuracy up to 96% for some realizations. This result aligns with our expectation that attacker would opt for x RR (distributionally risk-receptive solution) when they aim to minimize the defender's objective and to reduce test accuracy as much as possible which comes with the risk of allowing the defender to achieve their objective that is not attainable if the attacker opts for any other attacking strategies. In Fig. 2 Performance of Support Vector Classifiers (SVCs) trained on defender-selected features across different problem scenarios and budget settings Fig. 2b , we observe outcomes for different budget and notice that by not leveraging the inherent uncertainties present in real-world data sets, x DT strategy fails to effec- tively degrade the model's performance in comparison to the other three attacking strategies. This (deterministic) attacking strategy leads to a relatively stable but less impactful outcome from an attacker's perspective while the other three (stochastic) attacking solutions force a wider range of model performance, showing their ability to substantially influence model accuracy or compromise data integrity. Overall, from the defender's perspective, solving the DRR k-SIP offers insights by identifying the most vulnerable features, whose removal could significantly compromise data quality.

In Tables 1 and 2 , we report the objective function values, Φ A (x RA ) , Φ N (x RN ) , and Φ R (x RR ) , and the total solution time for instances with equal attacker and defender budgets from 1 to 14. Specifically, the solution time is the CPU time required for the algorithm to terminate at an optimal solution (i.e., when the optimality gap ublb ≤ ) including every step of the algorithm, such as solving the defender's subproblems, solving the distribution separation problem, and deriving the valid inequality. In Fig. 3a , b, we present the objective function values as we increase W and M . Observe that the gap between risk-averse solution values and risk-receptive solution values increase as we increase the W and M to increase the size of the ambiguity set. Also, objective values from DRO k-SIP and DRR k-SIP establish an interval for the objective value of the Risk-Neutral k-SIP, this trend implies that when the attacker has less information associate with the probability distribution, i.e., when they assume the larger ambiguity set, they construct large confidence interval for the expectation of defender's objective value. For the attacker, the interval constructed for the expected values of the defender's objective in a distributional ambiguity, as illustrated in Fig. 3a , serves as a valuable reference which enables them to decide whether to pursue aggressive actions or conservative approach.

## Out of sample testing of deterministic, risk-neutral, DRO, and DRR

For out-of-sample testing, we generate another set of possible realizations Ω ∶= { ω1 , … , ω| Ω| } of ( , D) using Bernoulli and uniform distributions for and D , respectively, as those employed for generating in-sample tests. Then, we mir- rored the same procedure used in Sect. 5.1.2 to evaluate the impact of attacking solutions through the test accuracy of SVCs which are trained solely with defender selected features. For these experiments, we increased the number of scenarios to 300, i.e, | Ω| = 300 . We varied the size of the Wasserstein ambiguity set and for each defined ambiguity set, we followed the aforementioned procedure across different budget settings for both the attacker and the defender. The test results are presented in Figs. 4, 5 and 6.

Overall, we notice that the solution obtained using the stochastic models, x RA and x RR provide significant advantages over x DT obtained by solving deterministic model. The x RA reduces the variability of the outcome, offering a robust attack- ing strategy that minimizes the risk. Also, Figs. 5 and 6 show that x RR consistently yields lower mean test accuracy. For example, Fig. 6b , the mean accuracy drops from 0.963 under x DT to 0.953 under x RR . Likewise, at Fig. 6c , the mean accuracy falls from 0.961 to 0.952, confirming that x RR degrades performance more aggres- sively than x DT . Theses two distinct strategies offer decision makers the flexibility to choose between robustness and aggressiveness.

) W = 0.3 W = 0.5 DRO k-SIP Risk neutral k-SIP DRR k-SIP DRO k-SIP Risk neutral k DRR k-SIP Reward Φ A (x RA ) Time (s) Reward Φ N (x RN ) Time (s) Reward Φ R (x RR ) Time (s) Reward Φ A (x RA ) Time (s) Reward Φ N (x RN ) Time (s) Reward Φ R (x RR ) Time (

) M = 0.03 M = 0.05 DRO k-SIP Risk neutral k-SIP DRR k-SIP DRO k-SIP Risk neutral k DRR k-SIP Reward Φ A (x RA ) Time (s) Reward Φ N (x RN ) Time (s) Reward Φ R (x RR ) Time (s) Reward Φ A (x RA ) Time (s) Reward Φ N (x RN ) Time (s) Reward Φ R (x RR ) Time (

## Calibration of the Wasserstein radius

To identify the radius W that maximizes each attacker's out-of-sample impact, we consider the candidate set W ∈ {0.1, 0.3, 0.5, 0.7, 1.0, 1.5}. For each W and each attacker model m ∈ {RA, RN, RR} (DRO, risk-neutral, DRR), we solve the in-sample problem of Sect. 5.1.2 to obtain x m ( W ) ∈ {0, 1} n , where it denotes the attacker's selected feature set under radius W .

We then assess its out-of-sample performance via 5-fold cross-validation over budgets B = {1, … , 14}: where in each fold k we train on 240 perturbed datasets and test on the remaining 60. Finally, we select i.e., the radius that minimizes mean test accuracy (maximizing attack effectiveness) for each m.

Table 3 reports the defender's average out-of-sample test accuracy (over 5-fold cross-validation and all budgets) for the distributionally robust (DRO) and riskreceptive (DRR) attackers for each candidate W . The radius that minimizes defender accuracy for the DRO attacker is * W,RA = 0.1 , while for the DRR attacker * W,RR = 1.0 or 1.5 . From an attacker's perspective, these results inform the selection of the Wasserstein radius ( W ) according to their risk appetite. For a risk-receptive attacker, employing the larger W appears advantageous as it provides greater flexibility to identify highly impactful attacking solutions. Conversely, a risk-averse attacker may find that an overly large W can be inefficient, as such large radius can compel an overly conservative strategy to counter an extensive range of potential distributions, paradoxically resulting in a modest increase in the defender's mean test accuracy.

## Instance generation

For k = 1 , we use instances provided by Tanınmış and Sinnl (2022) for problem pre- sented in Sect. 3.2.2, where customer locations are randomly generated from Uniform [1, 10] × [1, 10] and candidate locations for the sensor is same as the generated location of the customers. For customer j ∈ N , we randomly generate associated reward p j from Uniform [1, 100] and the customer j is covered by sensor placed at location i ∈ N if euclidean distance d ij ≤ r where r denotes the radius of the sensor. Instances were created for radii r = {1, 2} , maintaining uniform sensor radius within each instance. For k = 2 , indicating the presence of two sensor types with distinct radii ( r = 1 or r = 2 ), only one sensor of either type can be installed at each location.

(30) ām (𝜖 W ) = 1 5 |B| 5 ∑ k=1 ∑ B∈B Accuracy x m (𝜖 W ), B;k , (31) 𝜖 * W,m = arg min 𝜖 W ām (𝜖 W ),

In our instance-generation procedure for computational studies, larger-radius sensors

## Computational results

Table 4 details the results from solving Deterministic k-SIP and applying our decomposition methods to solve DRO k-SIP, Risk-Neutral k-SIP and DRR k-SIP under the moment matching ambiguity set ( M = 0.05 ). The "Reward" and "Time (s)" columns list the objective values and total CPU time to reach optimality (i.e., ublb ≤ ), respectively. We report average over 18 instances for each row in Table 4 , except for n = 100 , where the results are averaged over 8 instances. For each n, we assume that budget for the attacker and defender is 0.1 × n . As expected, defender's covered rewards for DRR k-SIP are consistently less than those for Risk-Neutral k-SIP and DRO k-SIP. This suggests that DRR k-SIP could serve as a strategic tool for attackers who are willing to take a risk, providing them with a quantitative measure of how much they can potentially diminish the defender's objective of covered demand. From the vulnerability analysis standpoint for the defender, the DRR k-SIP identifies the most severe attacking strategies, enabling the identification of critical locations, which can significantly reduce captured reward if compromised. This solution allows the defender to plan fortification of locations against potential attacks obtained from DRR k-SIP. This approach is reasonable, as defenders cannot anticipate the risk preferences of attackers, requiring them to prepare for a risk-receptive attackers as well. Conversely, for attackers who prefer to avoid a risk, the DRO k-SIP offers a conservative estimate of the maximum reward the defender could achieve, thereby informing a risk-averse strategy. Note that defender's Φ D (x DT ) are less than those of the other three problems, reflecting the naive assumption in the deterministic problem that all attacks are successful. This assumption, although optimistic from the attacker's perspective, does not realistically capture the uncertain nature of real-world scenarios, potentially misleading the attacker in determining the best attacking solution.

To underscore the importance of accounting for uncertainty in the optimization models, we measure Value of Stochastic Solution (VSS) that is computed as follows. where Φ N (x DT ) returns the defender's expected covered reward when attacker's adheres to x DT (deterministic optimal solution) and there is no distributional ambi- guity. Additionally, we introduce Value of Distributionally Risk Averse Solution (VAS) and Value of Distributionally Risk Receptive Solution (VRS) as follows.

VSS = Φ N (x DT ) -Φ N (x RN ),

By definition, VSS, VAS and VRS are non-negative as x RN , x RA and x RR are all optimal solutions and x DT is a feasible solution. In Table 5 , we report average of VSS only for instances where VSS > 0 , out of 18 instances for each n , except for n = 100 , and similarly, average VAS and VRS are reported for where VAS > 0 and VRS > 0.

From Table 5 , when n = 100 , VAS is 197.5 and this suggests that if the attacker naively relies on the deterministic optimal solution x DT despite the presence of uncertainty, they miss the opportunity to diminish the defender's reward by 197.5 units, which could have been achieved by solving DRO k-SIP and opting x RA . This interpretation holds when VSS or VRS is greater than zero.

As shown in Fig. 7 , the values of VAS, VSS, and VRS at n = 50 and n = 60 are similar, with a modest dip at n = 60 compared to n = 50 . From n = 70 onward, all three measures increase steadily with n, and VAS remains above both VSS and VRS for every subsequent n. These observations suggest that, as the number of candidate locations and budgets grow, stochastic solutions x RA , x RN , and x RR tend to offer gradually larger advantages over the deterministic attacker's solution.

Weighted Coverage Interdiction Problem with k = 2 . Table 6 details the results for bi-submodular function. The results are averaged over 10 instances for each row in Table 4 , and for each n, we assume that budget for the attacker and defender is 0.1 × n . Additionally, we set the number of scenarios |Ω| = 30 . We observe that defender's optimal captured rewards for DRR 2-SIP is less than those of Risk-neutral 2-SIP and DRO 2-SIP. Again, this results aligns with the fact that DRR k-SIP provides the solution where the attacker can degrade the defender's objective to the greatest extent, making it useful for vulnerability analysis from the defender's perspective. Conversely, the defender's capture rewards for DRO 2-SIP are greater than those of Risk-neutral 2-SIP and DRR 2-SIP, as it provides the conservative strategy towards the distributional ambiguity for the attacker.

## Conclusion

To address submodular optimization in adversarial and uncertain environment, we introduced Distributionally Robust k-Submodular Interdiction Problem (DRO k-SIP) and Distributionally Risk-Receptive k-Submodular Interdiction Problem (DRR k-SIP) and presented exact solution approaches for them. We conducted computational experiments on instances of Feature Selection Interdiction Problem (FSIP) and Multi-type Sensor Coverage Interdiction Problem. Note that feature selection is a key concept in machine learning, underscoring the importance of these results for practical applications. We analyzed the solutions obtained VAS = Φ A (x DT ) -Φ A (x RA ) and VRS = Φ R (x DT ) -Φ R (x RR ), from both problems from each of the decision maker's perspective with varying levels of risk-appetite. In FSIP, the optimal solution from DRO 1-SIP demonstrated robust feature removal strategy which is effective from the attacker's riskaverse (or conservative) perspective. Conversely, solution from DRR 1-SIP identified critical features whose removal reduce the quality of data the most from the attacker's risk-receptive (or defender's risk-averse) perspective. In general, the DRO k-SIP seeks to determine the optimal expected value of the defender's objective function under the worst probability distribution from the attacker's perspective, providing a robust strategy suitable for risk-averse attackers. In contrast, the DRR k-SIP offers insights into effective strategies for risk-taking attackers, thereby identifying critical vulnerabilities in the defender's system.

## Author contributions

The authors contributed equally to the manuscript.

Fig. 3 Comparisons of optimal objective values with different ambiguity sets

Fig. 4 Performance of Support Vector Classifiers (SVCs) trained on defender selected features across different problem scenarios with varying W and fixed attacker and defender budget of 6

Fig. 6 Performance of Support Vector Classifiers (SVCs) trained on defender selected features across different problem scenarios with varying W and fixed attacker and defender budget of 14

Fig. 7 Comparison of VSS, VAS and VRS

Computational results for solving DRO k-SIP, with Wisconsin breast cancer data with Wasserstein ambiguity set and DRR k-SIP Risk-neutral k-SIP, Wasserstein ambiguity set ( Instance | (Budgets)

Table 3 Defender's average out-of-sample test accuracy as a | W | DRO k-SIP | DRR k-SIP function of W | 0.1 | 0.9590 | 0.9562 0.3 | 0.9597 | 0.9550 0.5 | 0.9601 | 0.9551 0.7 | 0.9599 | 0.9548 1.0 | 0.9611 | 0.9537 1.5 | 0.9612 | 0.9537

Weighted Coverage Interdiction Problem: Computational results for solving Deterministic k-SIP, DRO k-SIP, Risk-Neutral k-SIP and DRR k-SIP where k = 1 n | |Ω| | Deterministic k-SIP DRO k-SIP | Risk-Neutral k-SIP | DRR k-SIP Reward Φ D (x DT ) | Time (s) Reward Φ A (x RA ) | Time (s) Reward Φ N (x RN ) | Time (s) Reward Φ R (x RR ) | Time (s) 50 | 100 1687 | 0.37 | 1770 | 21 | 1748 | 10 | 1722 | 56 60 | 2093 | 0.57 | 2215 | 67 | 2185 | 38 | 2147 | 252 70 | 2597 | 1.2 | 2,717 | 361 | 2690 | 204 | 2655 | 1370 80 | 3044 | 2.8 | 3194 | 2378 | 3164 | 993 | 3123 | 4610 90 | 3599 | 11 | 3773 | 5722 | 3733 | 2602 | 3703 | 14,690 100 | 2925 | 37 | 3133 | 6933 | 3100 | 3906 | 3034 | 16,815

Average values of VSS, VAS and VRS Φ N (x n

Weighted Coverage Interdiction Problem: Computational results for solving Deterministic k-SIP, DRO k-SIP, Risk-Neutral k-SIP and DRR k-SIP where k = 2. Time (s)

## References

On solving two-stage distributionally robust disjunctive programs with a general ambiguity set References Bansal M Mehrotra S 10.1016/j.ejor.2019.05.033 Eur J Oper Res 279 2 2019 References Bansal M, Mehrotra S (2019) On solving two-stage distributionally robust disjunctive programs with a general ambiguity set. Eur J Oper Res 279(2):296-307. https:// doi. org/ 10. 1016/j. ejor. 2019. 05. 033

Scenario-based cuts for structured two-stage stochastic and distributionally robust p-order conic mixed integer programs M Bansal Y Zhang J Glob Optim 81 2 2021 Bansal M, Zhang Y (2021) Scenario-based cuts for structured two-stage stochastic and distributionally robust p-order conic mixed integer programs. J Glob Optim 81(2):391-433

Decomposition algorithms for two-stage distributionally robust mixed binary programs M Bansal K-L Huang S Mehrotra SIAM J Optim 28 3 2018 Bansal M, Huang K-L, Mehrotra S (2018) Decomposition algorithms for two-stage distributionally robust mixed binary programs. SIAM J Optim 28(3):2360-2383

Data-Driven Stochastic Programming Using phi-Divergences G Bayraksan D K Love INFORMS TutORials in Operations Research 2015 Bayraksan, G., Love, D.K. (2015): Data-Driven Stochastic Programming Using phi-Divergences. INFORMS TutORials in Operations Research, pp. 1-19.

Interactive graph cuts for optimal boundary & region segmentation of objects in nd images Y Y Boykov M-P Jolly 10.1109/iccv.2001.937505 IEEE international conference on computer vision. ICCV 2001 IEEE 2001 1 Boykov YY, Jolly M-P (2001) Interactive graph cuts for optimal boundary & region segmentation of objects in nd images. In: IEEE international conference on computer vision. ICCV 2001, vol 1. IEEE, pp 105-112. https:// doi. org/ 10. 1109/ iccv. 2001. 937505

Multi-group support vector machines with measurement costs: a biobjective approach E Carrizosa B Martin-Barragan D R Morales 10.1016/j.dam.2007.05.060 Discrete Appl Math 156 6 2008 Carrizosa E, Martin-Barragan B, Morales DR (2008) Multi-group support vector machines with meas- urement costs: a biobjective approach. Discrete Appl Math 156(6):950-966. https:// doi. org/ 10. 1016/j. dam. 2007. 05. 060

Adversarial attack on graph structured data H Dai H Li T Tian X Huang L Wang J Zhu L Song 10.48550/arXiv.1806.02371 International conference on machine learning (ICML). PMLR 2018 Dai H, Li H, Tian T, Huang X, Wang L, Zhu J, Song L (2018) Adversarial attack on graph structured data. In: International conference on machine learning (ICML). PMLR, pp 1115-1124. https:// doi. org/ 10. 48550/ arXiv. 1806. 02371

A sampling Kaczmarz-Motzkin algorithm for linear feasibility De Loera J A Haddock J Needell D 10.1137/16m1073807 SIAM J Sci Comput 39 5 2017 De Loera JA, Haddock J, Needell D (2017) A sampling Kaczmarz-Motzkin algorithm for linear feasibil- ity. SIAM J Sci Comput 39(5):66-87. https:// doi. org/ 10. 1137/ 16m10 73807

Learning to classify with missing and corrupted features O Dekel O Shamir 10.1145/1390156.1390184 International conference on machine learning (ICML) 2008 Dekel O, Shamir O (2008) Learning to classify with missing and corrupted features. In: International conference on machine learning (ICML), pp 216-223. https:// doi. org/ 10. 1145/ 13901 56. 13901

Distributionally robust optimization under moment uncertainty with application to data-driven problems E Delage Y Ye Oper Res 58 3 2010 Delage E, Ye Y (2010) Distributionally robust optimization under moment uncertainty with application to data-driven problems. Oper Res 58(3):595-612

The minimax approach to stochastic programming and an illustrative application J Dupačová 10.1080/17442508708833436 Stoch Int J Probab Stoch Process 20 1 1987 Dupačová J (1987) The minimax approach to stochastic programming and an illustrative application. Stoch Int J Probab Stoch Process 20(1):73-88. https:// doi. org/ 10. 1080/ 17442 50870 88334

Maximizing the minimum source-sink path subject to a budget constraint D R Fulkerson G C Harding 10.1007/BF01584329 Math Program 13 1 1977 Fulkerson DR, Harding GC (1977) Maximizing the minimum source-sink path subject to a budget con- straint. Math Program 13(1):116-118. https:// doi. org/ 10. 1007/ BF015 84329

Stochastic decomposition method for two-stage distributionally robust linear optimization H Gangammanavar M Bansal 10.1137/20M1378600 SIAM J Optim 32 3 2022 Gangammanavar H, Bansal M (2022) Stochastic decomposition method for two-stage distributionally robust linear optimization. SIAM J Optim 32(3):1901-1930. https:// doi. org/ 10. 1137/ 20M13 78600

Distributionally robust stochastic optimization with Wasserstein distance R Gao A Kleywegt 10.1287/moor.2022.1275 Math Oper Res 48 2 2023 Gao R, Kleywegt A (2023) Distributionally robust stochastic optimization with Wasserstein distance. Math Oper Res 48(2):603-655. https:// doi. org/ 10. 1287/ moor. 2022. 1275

Nightmare at test time: robust learning by feature deletion A Globerson S Roweis 10.1145/1143844.1143889 International conference on machine learning (ICML) 2006 Globerson A, Roweis S (2006) Nightmare at test time: robust learning by feature deletion. In: Interna- tional conference on machine learning (ICML), pp 353-360. https:// doi. org/ 10. 1145/ 11438 44. 11438

Explaining and harnessing adversarial examples I J Goodfellow J Shlens C Szegedy arXiv:1412.6572 2014 Goodfellow IJ, Shlens J, Szegedy C (2014) Explaining and harnessing adversarial examples. arXiv: 1412. 6572

Towards minimizing k-submodular functions A Huber V Kolmogorov 10.1007/978-3-642-32147-4_40 Combinatorial optimization: second international symposium, ISCO 2012 Athens, Greece Springer 2012. April 19-21, 2012 Revised selected papers 2 Huber A, Kolmogorov V (2012) Towards minimizing k-submodular functions. In: Combinatorial optimi- zation: second international symposium, ISCO 2012, Athens, Greece, April 19-21, 2012, Revised selected papers 2. Springer, pp 451-462. https:// doi. org/ 10. 1007/ 978-3-642-32147-4_

System interdiction and defense. PhD thesis, Citeseer Israeli E, Wood RK E Israeli R K Wood 10.1002/net.10039 Networks Int J 40 2 1999. 2002 Shortest-path network interdiction Israeli E, Wood RK (1999) System interdiction and defense. PhD thesis, Citeseer Israeli E, Wood RK (2002) Shortest-path network interdiction. Networks Int J 40(2):97-111. https:// doi. org/ 10. 1002/ net. 10039

Distributionally risk-receptive and risk-averse network interdiction problems with general ambiguity set S Kang M Bansal 10.1002/net.22114 Networks 81 1 2023 Kang S, Bansal M (2023) Distributionally risk-receptive and risk-averse network interdiction problems with general ambiguity set. Networks 81(1):3-22. https:// doi. org/ 10. 1002/ net. 22114

Distributionally risk-receptive and robust multistage stochastic integer programs and interdiction models S Kang M Bansal 10.1007/s10107-024-02192-y Math Program 2025 Kang S, Bansal M (2025) Distributionally risk-receptive and robust multistage stochastic integer pro- grams and interdiction models. Math Program. https:// doi. org/ 10. 1007/ s10107-024-02192-y

Maximizing the spread of influence through a social network D Kempe J Kleinberg É Tardos 10.1145/956750.956769 ACM SIGKDD international conference on knowledge discovery and data mining 2003 Kempe D, Kleinberg J, Tardos É (2003) Maximizing the spread of influence through a social network. In: ACM SIGKDD international conference on knowledge discovery and data mining, pp 137-146. https:// doi. org/ 10. 1145/ 956750. 956769

Prism: a rich class of parameterized submodular information measures for guided data subset selection S Kothawade V Kaushal G Ramakrishnan J Bilmes R Iyer 10.1609/aaai.v36i9.21264 AAAI conference on artificial intelligence 2022 36 Kothawade S, Kaushal V, Ramakrishnan G, Bilmes J, Iyer R (2022) Prism: a rich class of parameterized submodular information measures for guided data subset selection. In: AAAI conference on artifi- cial intelligence, vol 36, pp 10238-10246. https:// doi. org/ 10. 1609/ aaai. v36i9. 21264

Submodular function maximization A Krause D Golovin 10.1017/cbo9781139177801.004 Tractability 3 71-104 3 2014 Krause A, Golovin D (2014) Submodular function maximization. Tractability 3(71-104):3. https:// doi. org/ 10. 1017/ cbo97 81139 177801. 004

Robust submodular observation selection 9 A Krause H B Mcmahan C Guestrin A Gupta 2008 Krause A, McMahan HB, Guestrin C, Gupta A (2008b) Robust submodular observation selection 9. https:// api. seman ticsc holar. org/ Corpu sID: 11626 236

Near-optimal sensor placements in Gaussian processes: theory, efficient algorithms and empirical studies A Krause A Singh C Guestrin 10.5555/1390681.1390689 2008 9 Krause A, Singh A, Guestrin C (2008c) Near-optimal sensor placements in Gaussian processes: theory, efficient algorithms and empirical studies, vol 9. https:// doi. org/ 10. 5555/ 13906 81. 13906

Adversarial machine learning at scale A Kurakin I Goodfellow S Bengio 10.48550/arXiv.1611.01236 arXiv:1611.01236 2016 Kurakin A, Goodfellow I, Bengio S (2016) Adversarial machine learning at scale. arXiv: 1611. 01236. https:// doi. org/ 10. 48550/ arXiv. 1611. 01236

Recent advances in feature selection and its applications Y Li T Li H Liu 10.1007/s10115-017-1059-8 Knowl Inf Syst 53 2017 Li Y, Li T, Liu H (2017) Recent advances in feature selection and its applications. Knowl Inf Syst 53:551-577. https:// doi. org/ 10. 1007/ s10115-017-1059-8

Multi-document summarization via budgeted maximization of submodular functions H Lin J Bilmes 10.5555/1857999.1858133 Human language technologies: the 2010 annual conference of the North American chapter of the Association for Computational Linguistics 2010 Lin H, Bilmes J (2010) Multi-document summarization via budgeted maximization of submodular func- tions. In: Human language technologies: the 2010 annual conference of the North American chap- ter of the Association for Computational Linguistics, pp 912-920. https:// doi. org/ 10. 5555/ 18579 99. 18581

Efficient sensor placement optimization for securing large water distribution networks A Krause J Leskovec C Guestrin J Vanbriesen C Faloutsos 10.1061/(asce)0733-9496(2008)134:6(516 J Water Resour Plan Manag 134 6 2008 Krause A, Leskovec J, Guestrin C, VanBriesen J, Faloutsos C (2008a) Efficient sensor placement optimi- zation for securing large water distribution networks. J Water Resour Plan Manag 134(6):516-526. https:// doi. org/ 10. 1061/ (asce) 0733-9496(2008) 134: 6(516

How to select a good training-data subset for transcription: submodular active selection for sequences H Lin J A Bilmes 10.21437/interspeech.2009-730 Interspeech 2009 Lin H, Bilmes JA (2009) How to select a good training-data subset for transcription: submodular active selection for sequences. In: Interspeech, pp 2859-2862. https:// doi. org/ 10. 21437/ inter speech. 2009-730

Submodular feature selection for high-dimensional acoustic score spaces Y Liu K Wei K Kirchhoff Y Song J Bilmes 10.1109/icassp.2013.6639057 IEEE international conference on acoustics, speech and signal processing IEEE 2013. 2013 Liu Y, Wei K, Kirchhoff K, Song Y, Bilmes J (2013) Submodular feature selection for high-dimensional acoustic score spaces. In: 2013 IEEE international conference on acoustics, speech and signal pro- cessing. IEEE, pp 7184-7188. https:// doi. org/ 10. 1109/ icassp. 2013. 66390

An analysis of approximations for maximizing submodular set functions-i G L Nemhauser L A Wolsey M L Fisher 10.1007/bf01588971 Math Program 14 1978 Nemhauser GL, Wolsey LA, Fisher ML (1978) An analysis of approximations for maximizing submodu- lar set functions-i. Math Program 14:265-294. https:// doi. org/ 10. 1007/ bf015 88971

Monotone k-submodular function maximization with size constraints N Ohsaka Y Yoshida 10.5555/2969239.2969317 2015 28 Ohsaka N, Yoshida Y (2015) Monotone k-submodular function maximization with size constraints, vol 28.https:// doi. org/ 10. 5555/ 29692 39. 29693

Algorithms for cameras view-frame placement problems in the presence of an adversary and distributional ambiguity S Park M Bansal 10.1109/TASE.2024.3350973 IEEE Trans Autom Sci Eng 22 2025 Park S, Bansal M (2025) Algorithms for cameras view-frame placement problems in the presence of an adversary and distributional ambiguity. IEEE Trans Autom Sci Eng 22:353-364. https:// doi. org/ 10. 1109/ TASE. 2024. 33509

Constrained monotone k-submodular function maximization using multiobjective evolutionary algorithms with theoretical guarantee C Qian J-C Shi K Tang Z-H Zhou 10.1109/TEVC.2017.2749263 IEEE Trans Evol Comput 22 4 2017 Qian C, Shi J-C, Tang K, Zhou Z-H (2017) Constrained monotone k-submodular function maximization using multiobjective evolutionary algorithms with theoretical guarantee. IEEE Trans Evol Comput 22(4):595-608. https:// doi. org/ 10. 1109/ TEVC. 2017. 27492

Fast and private submodular and k-submodular functions maximization with matroid constraints A Rafiey Y Yoshida 10.5555/3524938.3525669 International conference on machine learning (ICML). PMLR 2020 Rafiey A, Yoshida Y (2020) Fast and private submodular and k-submodular functions maximization with matroid constraints. In: International conference on machine learning (ICML). PMLR, pp 7887- 7897. https:// doi. org/ 10. 5555/ 35249 38. 35256

On maximizing a monotone k-submodular function subject to a matroid constraint S Sakaue 10.1016/j.disopt.2017.01.003 2017 Elsevier 23 Amsterdam Sakaue S (2017) On maximizing a monotone k-submodular function subject to a matroid constraint, vol 23. Elsevier, Amsterdam, pp 105-113. https:// doi. org/ 10. 1016/j. disopt. 2017. 01. 003

A min-max solution of an inventory problem H Scarf 10.1057/9781137024381_3 2005 Palgrave Macmillan UK, London Scarf H (2005) A min-max solution of an inventory problem. Palgrave Macmillan UK, London, pp 19-27. https:// doi. org/ 10. 1057/ 97811 37024

10.1057/9781137024381_3 381_3

On bisubmodular maximization A Singh A Guillory J Bilmes Artificial intelligence and statistics PMLR 2012 proce edings. mlr. press/ v22 Singh A, Guillory A, Bilmes J (2012) On bisubmodular maximization. In: Artificial intelligence and sta- tistics. PMLR, pp 1055-1063. proce edings. mlr. press/ v22/ singh 12. html

A survey of network interdiction models and algorithms J C Smith Y Song 10.1016/j.ejor.2019.06.024 Eur J Oper Res 283 3 2020 Smith JC, Song Y (2020) A survey of network interdiction models and algorithms. Eur J Oper Res 283(3):797-811. https:// doi. org/ 10. 1016/j. ejor. 2019. 06. 024

On maximizing a monotone k-submodular function under a knapsack constraint Z Tang C Wang H Chan 10.1016/j.orl.2021.11.010 Oper Res Lett 50 1 2022 Tang Z, Wang C, Chan H (2022) On maximizing a monotone k-submodular function under a knapsack constraint. Oper Res Lett 50(1):28-31. https:// doi. org/ 10. 1016/j. orl. 2021. 11. 010

A branch-and-cut algorithm for submodular interdiction games K Tanınmış M Sinnl 10.1287/ijoc.2022.1196 INFORMS J Comput 34 5 2022 Tanınmış K, Sinnl M (2022) A branch-and-cut algorithm for submodular interdiction games. INFORMS J Comput 34(5):2634-2657. https:// doi. org/ 10. 1287/ ijoc. 2022. 1196

A probabilistic analysis of the maximal covering location problem R V Vohra N G Hall 10.1016/0166-218X(93)90006-A Discrete Appl Math 43 2 1993 Vohra RV, Hall NG (1993) A probabilistic analysis of the maximal covering location problem. Discrete Appl Math 43(2):175-183. https:// doi. org/ 10. 1016/ 0166-218X(93) 90006-A

Submodularity in data subset selection and active learning K Wei R Iyer J Bilmes 10.5555/3045118.3045326 International conference on machine learning (ICML). PMLR 2015 Wei K, Iyer R, Bilmes J (2015) Submodularity in data subset selection and active learning. In: Inter- national conference on machine learning (ICML). PMLR, pp 1954-1963. https:// doi. org/ 10. 5555/ 30451 18. 30453

Breast Cancer Wisconsin (Diagnostic) W Wolberg O Mangasarian N Street W Street 10.24432/C5DW2B UCI Machine Learning Repository 1995 Wolberg W, Mangasarian O, Street N, Street W (1995) Breast Cancer Wisconsin (Diagnostic). UCI Machine Learning Repository. https:// doi. org/ 10. 24432/ C5DW2B

Removing arcs from a network R Wollmer 10.1287/opre.12.6.934 Oper Res 12 6 1964 Wollmer R (1964) Removing arcs from a network. Oper Res 12(6):934-940. https:// doi. org/ 10. 1287/ opre. 12.6. 934

Topology attack and defense for graph neural networks: an optimization perspective K Xu H Chen S Liu P-Y Chen T-W Weng M Hong X Lin 10.24963/ijcai.2019/550 arXiv:1906.04214 2019 Xu K, Chen H, Liu S, Chen P-Y, Weng T-W, Hong M, Lin X (2019) Topology attack and defense for graph neural networks: an optimization perspective. arXiv: 1906. 04214. https:// doi. org/ 10. 24963/ ijcai. 2019/ 550

An exact cutting plane method for k-submodular function maximization Q Yu S Küçükyavuz 10.1016/j.disopt.2021.100670 Discrete Optim 42 100670 2021 Yu Q, Küçükyavuz S (2021) An exact cutting plane method for k-submodular function maximization. Discrete Optim 42:100670. https:// doi. org/ 10. 1016/j. disopt. 2021. 100670