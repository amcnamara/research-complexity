# What a paid history sees after conditioning on the matching pools

**Small-gap obstruction for an explicit certificate.** On the actual [joint placement](https://github.com/amcnamara/research-complexity/blob/2d4a5a7b536b5a3bb3cad27734ca9a41fb0683cc/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-profiles/menu.md#two-ways-to-generate-a-placement), a history paying for its negative answers needs exponentially many final support choices for appreciable success. This applies even when the history is chosen for the sampled pools and the old true input is known. It gives a different test from [TABLE's single-forest prefix estimate](https://github.com/amcnamara/research-complexity/blob/5d4f7863ce58f98825ebe91c7fd48d45dbc98e54/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-forest/history.md#simultaneous-prefix-bound). We count support descriptions after observing the replies. A shared circuit can describe many supports.

## Model and law

Use native HALF-CLIQUE (HC) on all $`N=\binom V2`$ labelled edges, with clique threshold $`K=\lceil V/2\rceil`$. An answer is a positive binary AND and OR DAG on edge and complement rails, charging all gates including unary input negations. Constants, wiring and fan-out are free. A proof follows both edges at AND and one edge at OR with true leaves. Write $`P,T`$ for its distinct positive and negative labels. Keep the standing eventual polynomial ordinary size hypothesis. The counting result needs no such premise.

At one integral central $`w\in[N/3,2N/3]`$, take a polynomial list of signed answers rejecting **all false words** at $`w+g`$, $`g=\lceil\sqrt{\log_2 N}\rceil`$. Index $j$ has a matching $`E_j`$ with $`m_j\ge N^\beta`$ positions and wins on a true graph at $w$ if some proof there has $`|T\cap E_j|\le t_j=\lfloor m_j N^{-\gamma}\rfloor`$. Fix positive $`\beta,\gamma`$.

Use [the sizes and placements (2)–(5)](https://github.com/amcnamara/research-complexity/blob/2d4a5a7b536b5a3bb3cad27734ca9a41fb0683cc/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-profiles/menu.md#growing-menus-and-sampling). In brief, the old graph has $v$ vertices and $`r=\binom v2`$ bits. For fixed $`0\lt\delta\lt\min(\beta,\gamma)`$ and $`0\lt\epsilon\le\delta/4`$ take $`V=\lceil r^{8/\epsilon}\rceil`$. Draw a nonempty menu $B$ of at most $`N^{\min(\beta,\gamma)-\delta}`$ entries independently of the old word on its layer. Fix this draw. There are $r$ data groups and one reserve group of $b$ slots each, with $b$ even and polynomial and $`(r+1)b=o(V)`$. Each group has $`b_j=2\lceil N^\epsilon(1+t_j)\rceil`$ designated slots per $`j\in B`$, disjoint within the group. They use disjoint pools of matching pairs, one pool per group and entry. In particular $`b_j\gg r+g+t_j`$ uniformly, where the ratio diverges.

Fix **any** true old word $x$. Independently in data group $i$ choose $`b/2+x_i`$ uniform highs. All reserve slots are low. These bits control individual links from distinct singleton anchors to their respective value-one records. The remaining parts check old HC after testing at least $`b/2+1`$ per data group. On **any** slot setting the new HC value is the old HC value on these threshold bits. Indeed, compatible records verify an accepted subword, which is equivalent to acceptance by increasingness. No clique through a spare reaches $K$. The graph at the specified fill is low and true.

Use the reference law of [menu (6)–(7)](https://github.com/amcnamara/research-complexity/blob/2d4a5a7b536b5a3bb3cad27734ca9a41fb0683cc/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-profiles/menu.md#reverse-a-specified-placement), also allowing [the three partial columns](https://github.com/amcnamara/research-complexity/blob/2d4a5a7b536b5a3bb3cad27734ca9a41fb0683cc/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-synth-profiles/density.md#choosing-the-histogram). A slot's two endpoints have degree $`D_1`$ when high, $`D_0`$ when low. Independently of the fill, draw a uniform labelled degree vector from its fixed histogram. In each pool use uniform ordered injections of the designated high and low positions to pairs of their respective degrees, aborting if impossible. Orient each pair in advance. Map all remaining roles by uniform bijections within each degree. Abort has zero success. All upper bounds below include any mass lost to aborts.

## Why complete positive supports are forced

Call an old high group intact for a proof of entry $j$ when **every designated high of $j$** in that group occurs in $P$. At least one old clique of size $`k_0=\lceil v/2\rceil`$ has all its pairs intact on every winning proof, with the clique allowed to vary.

Otherwise delete one designated high outside $P$ from each nonintact old high group. At most $r$ links change. Those threshold bits all drop to zero. By assumption the new graph is false. If $s$ links were deleted, add $`s+g`$ low reserve links of $j$ avoiding $T$. This is possible since $`b_j-t_j\ge r+g`$. The answer is still false, now of weight $`w+g`$. Every leaf used in the proof still holds, a contradiction. This step uses exactly the assigned rejection gap.

## What is hidden

Fix one possible old clique among the true pairs of $x$, and put
```math
 A=\binom{k_0}{2},\qquad D=A b_j .
\qquad (1)
```
The hidden coordinates are the $D$ designated slots of $j$ in those groups. Reveal the labelled assignment of **every role**, the padding draw and all fill bits outside the hidden set. One may reveal $x$, the clique and the menu too. This fixes the numbers $`h_i`$ of hidden highs in each clique group. It does **not** reveal the original sampled degree vector. At a hidden endpoint that vector would disclose the bit itself.

Conditional on this information and no abort, the hidden high sets are independent uniform subsets of the specified cardinalities. To see this, permute the hidden statuses within one block and change the degree vector at the actual pairs accordingly. The histogram and its probability are unchanged. The counts of eligible pairs in that pool stay exactly fixed, since the changed pairs are disjoint pool edges and the number of each type is unchanged. No other pool sees the endpoints. All ordered-injection denominators and all residual bijection counts stay the same. The exterior edges do not depend on the changed bits. This is a mass-preserving bijection, separately in each block.

## A stopping rule with a list at the end

Give an address rule all this information. It can read individual hidden positions adaptively using the replies, paying for distinct zeros. Repeats can be replayed. At its stopping point allow at most $`2^\ell`$ proposed hidden high sets as a function of its transcript, $`0\le\ell\le D`$ integral. Success means at most $t$ observed zeros and one of the proposals is exact. The rule can use any computation, fixed before the hidden draw. The choice **within** the final list may depend on all bits. An independently chosen random rule is permitted by averaging.

For a fair independent hidden cube the exact maximum success is

```math
 B(u,t)=2^{-u}\sum_{i=0}^{\min(u,t)}\binom ui,\qquad u=D-\ell .
\qquad (2)
```

At each stop before $u$ distinct probes pad its reply string by ones to length $u$. Otherwise use the first $u$ distinct replies. For the same string, deterministic replay either stops early or reaches the cut, never both. Successful early stops account for at most $`2^\ell`$ words per string by the list. At the cut, $u$ fixed distinct addresses and replies leave at most that many words even allowing every continuation. The successful strings have at most $t$ zeros. This counts at most $`2^D B(u,t)`$ words, and the rule reading $u$ fixed positions and listing all suffixes attains equality. If the prefix itself is chosen after seeing the full record, use the union bound over $`D+1`$ possible distinct hidden probe counts, grouping any side observations at a count into its allowed list.

For the reference law the success probability for this clique is at most

```math
 \left(\frac{2^b}{\binom b{b/2+1}}\right)^A B(D-\ell,t)
 \le (2(b+1))^A B(D-\ell,t).
\qquad (3)
```

Indeed divide the fair-cube **count** by $`\prod_i\binom{b_j}{h_i}`$ under the conditional law. This upper bound depends on the exterior fills only through the counts. Average with the abort indicator bounded by one. For each clique group the expectation of the reciprocal factor over the original uniform fill is

```math
 \sum_{h\text{ feasible}}
 \frac{\binom{b-b_j}{b/2+1-h}}{\binom b{b/2+1}}
 \le \frac{2^{b-b_j}}{\binom b{b/2+1}} .
\qquad (4)
```

Group fills were independent. The $`2^D`$ from the count gives (3). The middle binomial is a maximum, and increasing its lower argument by one costs at most a factor two. Equations (3)–(4) have **no additive error** from discarding atypical profiles.

## Consequences on the actual draws

Allow a polynomial number of rules per entry. For a proposed winning proof, consider the support of its positive leaves on the hidden block of any intact clique. If this support is described by one of the final proposals, it identifies **exactly** the hidden highs. All its labels are high and intactness forces the reverse inclusion. The same statement holds for any described set of genuine positives containing this support there. Union over the rules, $`j\in B`$, and at most $`2^v`$ old cliques. Each term in (3) has prefactor $`2^{o(D)}`$ even including these unions and the optional prefix charge, since $`\log b=O(\log N)=o(b_j)`$ and $`A=\Theta(r)`$. The result is uniform in the initial menu, so no union over possible menus is needed.

* For fixed $`0\le\alpha\lt1/2`$ and fixed $`\eta\gt0`$, if $`t\le\alpha D`$ and $`\ell\le(1-2\alpha-\eta)D`$, then $`u/2-t\ge\eta D/2`$. The binomial lower tail gives $`B(u,t)\le\exp(-\eta^2 D/2)`$. Thus the total success is at most $`\exp(-\Omega(\min_{j\in B} A b_j))`$. In particular a polynomial list of final proposals needs about half the critical slots in **observed negatives** to have appreciable mass.
* For $`t=o(D)`$ and $`\ell=o(D)`$ the bound per entry is $`2^{-D+o(D)}`$ by (2) and the binomial entropy bound. This applies to $`t=t_j`$ and polynomially many choices even of unbounded individual support size.
* The leading rate $`1-2\alpha`$ of terminal bits is attainable for the **support description problem**. With $`\alpha\gt0`$ read $`\lfloor(2\alpha-\eta)D\rfloor`$ fixed hidden positions for any $`0\lt\eta\lt2\alpha`$ and list every remaining suffix. The upper tail of observed zeros exceeding $`\lfloor\alpha D\rfloor`$ is exponentially small under the independent fair law and under the original fills by the conditioning factor in (3). Aborts have negligible mass at the cited sizes. At $`\alpha=0`$ list all words. This grants full layout information and makes no claim about paying for a small circuit to carry out the selection.

For [TABLE's original history and terminal (12)–(15)](https://github.com/amcnamara/research-complexity/blob/265f1a01be00c4383f30ee6ffa2d92641fb93338/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-policy/weak.md#a-terminal-branch-for-a-given-set), take the support proposed by the read positives together with each terminal guess $I$. The displayed certificate pays for **all** distinct negative replies in the matching. If its branch works, its subgraph contains a clique. All priced positives of this subgraph occur among the proposed positions. Equivalently, deleting a designated high from every disrupted group would destroy such a clique even without the reserve. There are only polynomially many guesses at constant guess size. The same bound holds with arbitrary terminal sets chosen from a polynomial menu depending on the actual history. Thus **on every fixed old true word** the certified history route has at most $`2^{-A b_j+o(A b_j)}`$ success for entry $j$, in place of the unconditional estimate of (14). This is a loss on the original unguarded construction.

There is a second implication even when a proof omits read negatives. In the specified positive implementation (12), no unselected address can introduce a true leaf through its selection conjunction, since its address flag is zero. Thus a proof in that branch can use matching positives only among the read highs and the guessed set. For any fixed $`\eta\gt0`$, except for exponentially small mass, a cheap proof there would have to **omit** at least $`(1/2-\eta)A b_j-t_j`$ distinct observed matching negatives from its actual trace, applying the first bullet to the trace. This gives a necessary omission. A general DAG's ability to bypass observations remains open.

An arbitrary signed fallback need not be described by such a list. Even a small positive threshold circuit may have exponentially many distinct positive supports. Thus this proof alone does not control all accepting proofs of a signed answer. The all-proof question requires different evidence.

## Verification

[Prefix.lean](Prefix.lean) checks the cut count given the receipt injection, and the middle and restored conditioning inequalities. At trust zero Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reported only `propext`, `Classical.choice` and `Quot.sound`. [prefix.py](prefix.py) optimizes the finite count over stopping trees in 4,899 fair cases and 5,520 balanced cases, and checks exchangeability in 144 labelled outcomes. The proof interpretation, injection, full conditional symmetry and asymptotics are hand arguments. From here with the sibling Mathlib checkout, run

```sh
python3 -B prefix.py
sourceFile="$PWD/Prefix.lean"
(cd ../../../../../../../../../math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
```
