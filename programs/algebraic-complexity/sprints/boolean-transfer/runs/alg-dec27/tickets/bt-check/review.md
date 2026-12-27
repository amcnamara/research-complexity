# Reusing restricted wires at multiple parents

**Confirmed for the supplied DAG.** This CHECK of `alg-dec27/bt-check` is linked to `bt-context` and covers only the [opening statement and proof, lines 7–19](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/programs/algebraic-complexity/BASELINE.md#L7-L19). The SHA-256 of the Git object contents matched the pin, `136974aceaa18affb55f7e0f2799ecf58f38ab61944c7382f915a9f874dd35be`. I froze the reconvergence test and exposure before seeing the proof, program records or parent. I knew Boolean interpolation and syntactic multilinearity. My selector agrees with the pinned one. The path and coefficient checks below were built independently before I opened the proof.

## Why the merge is safe

Use the statement's scopes $V_v$, product intersections $O_v$ (empty elsewhere) and propagated sets $D_v$. Along a path to $v$, take the union of product intersections **strictly above** $v$, then intersect once with $V_v$. This gives the propagated set on that path. Indeed, on moving to child $u$, the inclusion $V_u\subseteq V_v$ makes all earlier projections redundant. Thus merging identical sets preserves the list of descendant requests, even when the paths diverge again.

The wire key is $(v,S,a)$, with $S\in D_v$ and $a$ a Boolean assignment to $S$. It must use only variables in $V_v\setminus S$ and agree with the source node at **every** Boolean input extending $a$. This specification ignores all other past assignments. It works simultaneously for all parents requesting this key. Keeping only one output per set would fail even for $x\cdot x$, since the two restrictions of the child $x$ must give different constants.

Process nodes in child-first order. Leaves are free. At a sum, use one binary addition per assignment, restricting the key to each child's scope. At a product put $B=S\cup O_v$ and $T=O_v\setminus S$. For each extension to $B$ request the two child wires with both set and values projected to their own scopes. Both keys exist by propagation. Their syntactic scopes are contained in the child scopes minus $B$, hence disjoint. This includes two edges to the same child, whose remaining scope must then be empty.

For one inherited assignment, organize the extensions in a binary tree querying $T$ in any fixed order. Each leaf costs one multiplication. Each fork on $x$ costs three binary gates to combine its low and high wires as $p_0+x(p_0+p_1)$, using free fan-out of $p_0$. At that fork both branches still exclude $x$ and all variables fixed above it. The new product is disjoint and the new output agrees on both branches over $\mathbb F_2$. Induction to the top gives the required wire.

With $`t=|T|`$, the tree costs $2^t+3(2^t-1)$ gates, including when $t=0$. Across all assignments to one $S$ the product cost is

```math
2^{|S|}(4\cdot 2^t-3)=4\cdot 2^{|S\cup O_v|}-3\cdot 2^{|S|}.
```

A sum gate costs $`2^{|S|}`$ operations for that set. Counting each key once bounds the whole circuit by $`4\sum_v\sum_{S\in D_v}2^{|S\cup O_v|}`$. Every product has disjoint syntactic scopes, so the output is formally multilinear. The root key fixes nothing. For uniqueness, the coefficient on any monomial with variable set $M$ equals the sum of the output at the indicator vectors of all subsets of $M$. Every proper submonomial contributes an even number of times in this sum. This determines every coefficient from the cube.

## Challenges and replay

Take $H=(x+y)(y+z)$ and add $xH$, $yH$, $zH$ and $(1+x)H$. Two paths induce the same singleton on $H$, two others induce different singletons, and one singleton already fixes the entire local overlap. The sum vanishes on the cube because $(y+z)(1+y+z)=0$ there. To expose errors that cancellation might hide, add $H\cdot H$ with both edges pointing to the same node. This adds a full restriction at $H$ and gives $xy+xz+y+yz$ as the formal answer. A third probe uses $x((x+y+z)(x+y+w))$ with the inner product sharing the sum $x+y$. Only $x$ of its two overlapping variables is inherited.

| Source | Distinct wire keys | Binary gates emitted | Stated bound |
|---|---:|---:|---:|
| Canceling sum | 36 | 59 | 176 |
| Sum with square | 46 | 97 | 244 |
| Partial overlap | 21 | 27 | 96 |

[Wire audit](audit.py) compares the complete key set with literal path enumeration, checks syntactic scopes before polynomial multiplication, counts emitted operations and compares **every** requested wire's formal coefficients with the subset sums from the source. It also passed 20, 200 and 3,200 ordered DAG encodings with one, two and three binary gates, respectively, on leaves $0,1,x,y$ with unordered child pairs, repetitions allowed and every internal gate used. Separate controls cover leaf roots and distinct leaves with the same name.

[ProductCheck.assemble](Product.lean) checks the local product construction in Lean 4.19.0. Its `Build` rules count a pair of child ports as one multiplication and a split as the three explicit operations with the low output reused. The hypotheses supply correct restricted child ports for each valuation, coverage of the intersection by $B$, and a duplicate-free list $T$ inside $B$ and the combined scope. With the assignments outside each child scope ignored, the conclusion gives disjoint multiplications, agreement and scope exclusion for $B\setminus T$, and the exact local count above. `#print axioms` reports only `propext` and `Quot.sound`. DAG scheduling, port availability, total accounting and formal coefficient uniqueness remain hand proofs.

Replay from the repository root with the pinned toolchain available.

```sh
d=programs/algebraic-complexity/sprints/boolean-transfer/runs/alg-dec27/tickets/bt-check
python3 -B "$d/audit.py"
(cd lean && lean "../$d/Product.lean")
```

## Scope and attribution

[Allen and Darwiche, UAI 2003, Definition 2 and Algorithm 1](https://arxiv.org/pdf/1212.2455#page=2) already use the context, remaining cutset and their union on a decomposition tree, caching by context assignment. Those correspond to $S,T,B$ along a product path. Their algorithm sums over the cutset for probabilistic inference. Here we reconstruct a polynomial, charge binary selectors and retain distinct inherited sets at a shared node. [Hakoniemi, Limaye and Tzameret, Fact 18](https://arxiv.org/pdf/2412.20114v1#page=22) records cube uniqueness. [Raz and Yehudayoff, Theorem 3.1](https://www.wisdom.weizmann.ac.il/~ranraz/publications/Pbalancing.pdf#page=12) start with syntactically multilinear circuits for balancing. None of these comparisons is a premise of the proof.

I checked the program index, the [older two-state construction](https://github.com/amcnamara/research-complexity/blob/e6cdacf44cc920e48bc3516375ea41f61ba6613d/branches/canonical-polynomials-of-strict-two-state-decisions.md), and sampled public semantic and citation matches for decomposability, syntactic multilinearity and [functional computation](https://arxiv.org/abs/1605.04207v1). The historical index flagged staleness. The local arXiv update ran through December 25, 2026, the CS citation snapshot through November 10, and Crossref through July. The conference DOI of the functional paper did not resolve in the local CS citation lookup. **Priority remains open.**

This verifies the counting and propagation in the `context` obligation. It gives no verdict on later parent work. The `formal` step would require control of the cost under equivalent implementations. For example, squaring a shared sum of all inputs forces a full intersection in this accounting while leaving the same inexpensive sum on the cube. A new review would need a separate claim about that control or a different conversion.
