# One shared consistency test for a suffix of NOT gates

**Conditional size implication.** Start with one ordinary DAG of polynomial size for an increasing bit. Keep $q$ of its NOTs in topological prefix order. The remaining NOTs can all be dropped at once with polynomial total cost under the following structural condition. In the signed proof DAG defined below there are polynomially many different pairs of a gate and a requested set of literals, and each set has logarithmic size. Constant size at each separate occurrence already suffices. Logarithmic size **at each occurrence alone** can force superpolynomially many distinct auxiliary signals in this method. The example has a small positive redesign.

All claims concern exact nonuniform size. A wire has the same value at every consumer. The construction uses no restriction on fan-out, depth, repetition of variables or sharing between the two children of a gate.

## Form one language from the actual source

Let $n$ count input bits, $B$ binary AND/OR gates, $h$ unary NOTs including input negations, and $`0\le q\le h`$. Retain the first $q$ NOTs and their actual inputs. Write $`u_i=\neg g_i(x,u_{\lt i})`$ for their outputs, where the $`g_i`$ are positive once earlier retained outputs are formal inputs. Let $`B_{\rm pre}\le B`$ be the binary cost of the retained ancestors. The signed part of the construction works even with the weaker assumption

```math
s\le x,\quad u(s)=u(x)\quad\Longrightarrow\quad f(s)\le f(x).
```

Regard $`x,u`$ as formal variables in the rest of the source. Compute a signed-leaf DAG for the answer by keeping both polarities of each binary gate, swapping AND with OR on the negative side and exchanging the two wires at every remaining NOT. Use the positive output. Adjoin the factors

```math
\bigwedge_{i=1}^{q} (g_i\lor u_i).
```

The positive gate copies already include the $`g_i`$. This syntax costs at most $`b=2B+2q`$ binary gates. Use formal signed leaves, with opposite signs labelled separately. They are not supplied as free negated inputs. Delete zero-proof branches, keeping surviving tags. If no complete proof exists the answer is zero.

A proof uses both children of an AND, one tagged child of an OR and literal or true leaves. A proof is consistent when its set of signed literals contains no opposite pair. For enablement require only its positive leaves, treating every negative leaf as one. The desired bit $J$ says that a **consistent** complete proof is enabled. This is one specified language for all uses, independent of the evaluation input.

**Why this computes the answer.** On a true input take a proof of true signed literals, including the true history factors. This gives coverage. Conversely let $s,t$ be the raw and formal positive supports of an enabled consistent proof at $`x,u(x)`$. Then $`s\le x`$ and $`t\le u(x)`$. All its signed leaves hold at $`s,t`$, including every negative leaf by consistency. Every factor holds there. Inductively, if $`u_i(x)=1`$, decreasing the raw bits with earlier history fixed keeps $`g_i=0`$ and the factor forces $`t_i=1`$. If $`u_i(x)=0`$ then $`t_i=0`$, so its factor forces $`g_i=1`$. Thus $`u(s)=t=u(x)`$. The signed output proves $`f(s)=1`$, and the hypothesis gives $`f(x)=1`$. For the necessity of paying attention to the history, keep $`u=\neg x`$ in the source $`f=\neg u`$. Erasing the negative formal leaf without its factor would yield one everywhere.

[The earlier whole-suffix argument](https://github.com/amcnamara/research-complexity/blob/40dc51975f6527fe5f706f35dcc53844c051370c/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-iteration/suffix.md) uses all the guard factors and tests the answer on the raw support. Here the suffix is expanded in both polarities, only the retained guards get factors, and the test uses just literal consistency. Omitting factors in that earlier syntax would not implement this construction.

## Propagate one choice to all paths with the same request

For a physical gate $v$ let $`D_v`$ be its possible literal labels, taking unions over all subproofs, including inconsistent ones. Write $`\bar S`$ for the set of opposites of the literals in $S$. Start at the root with the empty request. At a parent with request $R$, send to its child $a$ with sibling $b'$ the request

```math
R_a=
\begin{cases}
D_a\cap R & \text{at OR},\\[0pt]
D_a\cap (R\cup\overline{D_{b'}}) & \text{at AND}.
\end{cases} \qquad (5)
```

Use the symmetric update for the other slot, even when both slots read the same gate. The request records the inside labels that could meet an opposite outside this occurrence. It depends on the path of slots from the root, taking the union over possible siblings along the path. It is fixed before any input. **Identify equal pairs** $`(v,R)`$. The two predecessor pairs are then fixed by (5), so this identification is consistent under further reuse. A larger request contained in the child's label set can also be used if it contains the required one. Drop the extra coordinates when projecting back.

At each pair keep one bit for each possible intersection of a consistent subproof's signed support with $R$. This bit asserts existence of an enabled such proof. At a leaf the bit is just its positive wire or one. At an OR project both child lists onto $R$ and OR contributions to each result. At an AND try each pair of child entries. Drop the pair when their labels contain an opposite across the two sides. Any cross-conflict is visible because (5) records **both** involved literals. For each surviving pair AND the two bits and route to the union of their labels intersected with $R$. OR the contributions there. Any two witnesses can be used, even if they come from different choices in the same physical child. This proves exactness by induction. The root has only the empty signature, with absent entries read as zero.

Let $L$ count reached pairs at binary gates. Bound the number of different signatures per pair, including leaves, by $`W\ge1`$. An AND takes at most $`W^2`$ pair gates and at most that many ORs. An OR costs at most $`2W`$. The proof syntax need not be evaluated separately. The single output has at most $q$ NOTs and total size at most

```math
B_{\rm pre}+q+2LW^2. \qquad (6)
```

All label comparisons and routing choices here are on **fixed** indices of the nonuniform DAG. There is no input-selected relabelling or external equality test. If the number of distinct gates needed for making a full copy of the syntax is of interest, one binary gate per reached pair suffices, so add at most $L$.

If the maximum size of a request along any individual path is $k$, the canonical requests satisfy

```math
W\le 2^k,\qquad
L\le (2B+2q)\sum_{j=0}^{k}\binom{2(n+q)}j . \qquad (7)
```

Thus for a fixed source exponent $A$, a length-independent constant $`k=k(A)`$ suffices. More generally at $`k=O_A(\log n)`$ it suffices to bound $L$ by one polynomial in $n$. One may also retain a single union request at each gate if that union is logarithmic. All these implications delete the requested suffix with **one** polynomial bill, regardless of its length. Existence of such a representation for K3 or native HC is open.

## A selector family separates the two quantifiers

Use $`3p`$ independent inputs $`x_i,y_i,z_i`$ and $`1\le t\lt p`$. Define

```math
D=\bigwedge_i (x_i\lor y_i),\qquad C=\bigvee_i(x_i\land y_i),
\qquad G=\bigvee_i(x_i\land z_i).
```

For a list $a$, let $`Q_j(a)`$ mean $D$ AND the threshold of at least $j$ ones in $a$. **Keep the shared base** in the following producer. Start $`Q_{i,0}=D`$, read impossible entries as zero, and construct

```math
Q_{i,j}=Q_{i-1,j}\lor(Q_{i-1,j-1}\land a_i),\qquad Q_j(a)=Q_{p,j}.
```

The notation $`za`$ means coordinatewise conjunction. The following three sources give the same exact total output.

```math
\begin{aligned}
A_0&=(D\land C)\lor Q_{t+1}(z),\\[0pt]
f&=A_0\lor Q_t(z\neg x)\\[0pt]
 &=A_0\lor (Q_t(z)\land\neg G)\\[0pt]
 &=A_0\lor Q_t(zy).
\end{aligned} \qquad (8)
```

Outside occupancy all terms vanish. With occupancy a collision or more than $t$ active selectors suffices. Fewer than $t$ selectors without collision give zero. In the remaining case there is one port per position and exactly $t$ selectors. All three tests ask whether every selected port is $y$. This proves the increasing property on the whole cube. The first and last sources cost at most $`(4t+7)p+1`$ binary gates each, with $p$ and zero NOTs respectively. Each uses two threshold tables, the products for the second list and the two port tests. The middle source shares the threshold table up to $`t+1`$, costing at most $`(2t+8)p+1`$ binary gates including the $`2p-1`$ gates of $G$, and one NOT.

**Path test.** In the first source take $`q=0`$ and the indicated signed syntax. A path through the signed threshold reaches at most $t$ take-products, each adding at most one possible exterior negative literal. Inside its shared base the remaining siblings use only positive port bits. In a tag the only potential internal literal with an exterior opposite is $`\neg x_i`$. All paths through $`A_0`$ have no conflict. Therefore (5) gives $`k=t`$. At the shared $D$ every $t$-subset occurs as the request of positive $x$ labels. At each such use there are at most $`2^t`$ signatures.

**Forced replies under sharing.** Fix any $t$-sets $S,U$. Use exactly the $y$ ports on $S$ and the $x$ ports outside $S$, and activate exactly the selectors in $U$. On the erased first producer the only enabled complete proof consists of the unique orientation proof of $D$ and the unique take decisions for $U$. On the folded high cofactor of the middle source the same assertion holds, with $`A_0=0`$. Off-diagonal proofs must be rejected and diagonal ones accepted by **any** language giving the exact answer by the enabled-proof rule (also if ORed with $`A_0`$). This remains true after any copying that fixes one predecessor per arm and retains all choices once. The $D$ copy reached may depend on $U$, but cannot depend on the proof inserted in the hole.

At the cut, each actual context query is an OR of designated reply bits, in a row table, a column table or the signed-signature implementation. For the latter, with the exterior fixed, consistency of a subproof is already tested and every conflict with the exterior is visible in its signature. On the orientation inputs the replies form the identity between $S$ and $U$. To compare signals on the same raw inputs, evaluate the prefix replies for all queries with **one fixed selector word**, say all zero. A table answers its actual contexts on every input, independently of whether the exterior proof is enabled. The only enabled proof at the hole still depends just on $S$. Choose a physical signal witnessing each diagonal one. No two can be the same signal, or a cross query would accept. Thus at least

```math
\binom pt \qquad (9)
```

different auxiliary signals are compulsory. For $`2\le t\le p-2`$ no free port or constant isolates one orientation among these, so this many gates are required even after identifying equal signals across copies. This applies to the prescribed OR replies. Arbitrary decoding need not obey it.

For any $`t\to\infty`$ with $`t\le\lfloor\log_2 p\rfloor`$, (9) is superpolynomial in $p$ by $`\binom pt\ge(p/t)^t`$. The per-occurrence signature count is at most $p$. The failure of that separate count cannot be remedied by a better proof language within the specified table rule. Replacing the last input list as in (8) eliminates the issue with polynomial total cost. Hence this is a boundary of the sufficient condition and no obstruction to unrestricted simulation.

## Provenance and checks

* [Jukna, Theorem 2](https://arxiv.org/pdf/2012.10976v1#page=7) treats erasure and contradictory terms. [The formula orientation argument](https://github.com/amcnamara/research-complexity/blob/6145ce307f27641c8fb3ae21a52299c4db67bf49/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-formula/orientation.md) uses consistent signed proofs and charges choices on root paths. Here the key quantity is the **number of different requests** at reused gates of a DAG. The [one-wire history proof](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#certifying-the-history) supplies the retained-prefix induction.
* Run `python3 -B boundaries.py` here. [The compiler](boundaries.py) builds positive gates with a cache keyed by (5). On 300 seeded three-input DAGs it checked 1,296 eligible prefix choices against all inputs. Omitting factors gave failures on 225 choices. For $`3\le p\le6`$ and every $`1\le t\lt p`$, 14 instances checked (8), the cost caps and the compiled positive output over 1,455,104 inputs, plus 1,258 ordered pairs of designated supports. The one-NOT test uses a single shared table for both ordinary thresholds.
* [Boundary.lean](Boundary.lean) checks detection of cross-conflicts and exact projection of the combined support at an AND, with no axioms printed. The distinct-signal injection uses `Classical.choice`. The proof syntax, recovered history, full induction, cost bounds and asymptotic conclusion are hand arguments here. Run with the pinned Lean 4.19.0 from the repository root.

```sh
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-sharing/Boundary.lean)
```
