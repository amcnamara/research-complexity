# A linear bound using one and three eligible vertices

[Two insertions](hidden.md) · [Formal exchange and branch lemmas](Opposite.lean) · [Pointer checks](exchange.py)

**Finite theorem.** For a family on $`4n=2^m`$ vertices, $`m\ge3`$, the target admits both the adaptive graph and the certified default descriptions. Even a computation that asks the NP question **first** and then chooses a graph depending on the answer needs at least $`n/2`$ graph rows on some deciding trace, subject to the marker capacities below. There is no multiplicity restriction on the competing graph. The input graph has either one eligible vertex or three with both colours. Every nontrivial proposal is reciprocal.

This uses the missing-edge exchange of the [earlier exact-three result](https://github.com/amcnamara/research-complexity/blob/2b89cf0f1af9475c1a7ffc09e79913031baa5163/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-three-to-one/exchange.md#proof). There the paired controls have the same colour. A unique **name** and deterministic replay on that name force a hit. Here a pair of controls has opposite colours, the common graph is mixed, and arbitrarily many distinct paths can give the same decision. The two arrays and the order of the query make those opposite paths incompatible.

## Family

Index vertices by $`0,\ldots,4n-1`$. Use two copies of $`I=\{0,\ldots,2n-1\}`$. The left and right vertices at index $i$ are respectively

```math
 L_i=2i+1,\qquad R_i=2i .
```

The initial vertex is $`R_0=0`$. Put $`R_i\to L_i`$ for every $i$. For a permutation $f$ of $I$, put $`L_i\to R_{f(i)}`$ except when $`f(i)=0`$. Write $`t=f^{-1}(0)`$. Call the resulting table $`G_f`$. Use self proposals for missing ports. Each row records both proposals. The first edge is always $`0\to1`$ with $`P(0)=P(1)=0`$. The source path ends at $`L_t`$, and any remaining components are cycles. The endpoint colour is the literal high bit $`c(t)=[t\ge n]`$.

For any $r$ of colour opposite to $t$, write $`u=f(r)\ne0`$. Delete the additional edge $`L_r\to R_u`$ from $`G_f`$, obtaining $`W_{f,r}`$. The nonzero eligible vertices are exactly $`L_t,L_r,R_u`$. These are distinct even if $u$ agrees numerically with one of the two left indices. The vertices $`L_t,L_r`$ have opposite bits.

The [two arrays](hidden.md#forcing-a-colour) are as follows.

* On every legal input exactly one cell $`X(v,l)`$ is one, with $v$ **any eligible vertex** and $l$ any of $`M_X`$ indices. Thus the default may select a full endpoint, even on a mixed graph.
* On $`G_f`$, the array $Y$ can be empty or have one entry $`Y(z,j)`$. On $`W_{f,r}`$ it must have one entry. The index $j$ has $`M_Y`$ choices and $z$ may be either bit.
* With empty $Y$, the answer is $`c(t)`$. Otherwise it is $z$.

An adaptive graph description reads any reply $b$ and flips it exactly if an entry exists in bank $`1-b`$ of $Y$. The other description certifies the bit of the unique endpoint **named in** $X$ and uses that same branch. Both descriptions are correct even when the two left ends disagree and the right end supplies a third possible witness. The second description does not need to certify that no other graph endpoint exists.

## A stronger competitor than a parallel query

Take one arbitrary positive predicate $J$ with existential verification. On reply zero or one it picks respectively $`D_0`$ or $`D_1`$. Each is a polynomially clocked [robustly overproductive generator](hidden.md#a-larger-class-of-competing-defaults). Each has at least one deciding path on every auxiliary filling. On a legal filling, only the **selected** generator must give the correct bit on every deciding path. The other need not be single-valued. Neither gets an accepting witness for $J$.

This allows an arbitrary new query and an answer-dependent constructor. Run the chosen constructor, guess and verify one endpoint of its graph, and compute the final bit from the chosen branch and reply. Use a constant on malformed construction or invalid source for hypothetical histories. This fallback preserves existence by degree parity. It changes nothing on histories where a valid graph is required. Direct oracle reads by the entire constructor, endpoint checks and final decoder enter the same trace. Deterministic generation of the NP question is included in its verifier. A skipped query can be constant. Any direct oracle preprocessing that is used again can be rerun. Thus the competitor includes the proposed parallel model.

Count at most $a$ distinct $X$ indices and $s$ distinct $Y$ indices on a deciding path of either generator. Count over all names and banks, and include auxiliary fillings. Bound $Y$ indices on a positive path of $J$ by $q$. Suppose

```math
 M_X\gt3a,\qquad M_Y\gt\max\{3s,s+q\}.
 \qquad (1)
```

A blank means that both arrays are empty. For each $`G_f`$ choose any deciding path of $`D_0`$ on its blank. Let $`Q(f)`$ be the set of rows of the input table that it touches, counting a full row as soon as one bit is read. Assume $`|Q(f)|\le d`$. All other oracle answers outside the block are fixed. The claim, assuming correctness for all legal fillings, is

```math
 2d\ge n .
 \qquad (2)
```

### The question must be negative on unmarked controls

Insert an eligible $X$ entry and leave $Y$ empty on a control. If $J$ holds, fix one positive path and one deciding path of $`D_1`$ with output $b$. Choose a $Y$ index outside both paths and place a mark of colour $`1-b`$. This is legal with the same $X$. Both paths survive and the required answer is now $`1-b`$, a contradiction. Thus $J$ fails on **every** such unmarked control.

In particular, placing $`X(L_t,l)`$ away from the chosen blank $`D_0`$ trace makes that trace operative without changing any of its replies. Its output must be $`c(t)`$. The observed rows on the blank also occur on a legal input in the actually selected branch. We have used no assumption on the truth of $J$ on a blank.

### The same punctured table must cost a read

Exchange the images at $t,r$ to get $`g=f\circ(t\ r)`$. The new terminal index is $r$. The control $`G_g`$ differs from $`W_{f,r}`$ only by the edge $`L_t\to R_u`$. The common table satisfies

```math
 W_{f,r}=W_{g,t}.
```

If the first trace misses rows $`L_r,R_u`$ and the second misses $`L_t,R_u`$, both replay on the blank common table. Their outputs are opposite. Now fix any deciding trace of $`D_1`$ on this common blank, of output $b$. All three deciding traces can be preserved at once by (1). Install a single $X$ entry for **one** of the three eligible vertices outside all their $X$ reads, and set one $Y$ entry in bank $`1-b`$ away from all their $Y$ reads. The endpoints used to justify earlier legal completions need not be reused.

If $J$ is negative, both opposite $`D_0`$ decisions survive. If it is positive, the $`D_1`$ decision $b$ is wrong. This requires no persistence of either sign of the question on the common table. We conclude

```math
 Q(f)\cap\{L_r,R_u\}\ne\varnothing
 \quad\lor\quad
 Q(g)\cap\{L_t,R_u\}\ne\varnothing .
 \qquad (3)
```

### Counting

For each $f$ there are exactly $n$ opposite choices of $r$. Call $`(f,r)`$ paid if the first alternative of (3) holds. A row of $`Q(f)`$ pays for at most one choice. A left row names $r$ directly and a right row names it through $`f^{-1}`$. The map $`(f,r)\mapsto(g,t)`$ is an involution of the directed choices, and (3) says at least one of each pair is paid. Therefore

```math
 (2n)!\, n\le 2\sum_f |Q(f)|\le 2(2n)!\, d .
```

This proves (2), including an average bound on the chosen traces. It works for **any** selection of a deciding trace at each control. In the simpler model of one exclusive default XOR a positive event, [the two-path replay](hidden.md#opposite-colours-cannot-replay-together) proves (3) with $`M_X\gt2a`$ and $`M_Y\gt\max(2s,s+q)`$.

The factor two is sharp for the combinatorial coverage requirement (3) alone. For each control of colour zero include precisely the left rows of opposite indices of the same parity as $t$. For colour one use opposite indices of different parity. Each set has size $`n/2`$ since $n$ is even, and exactly one side of every exchange is paid. These sets are allowed to depend on the full permutation and need not arise from actual machine paths. Reading all rows suffices in the finite model to choose some endpoint deterministically, then use one test for an opposite mark. The lower bound measures table access. It does not count ordinary explicit circuit bits as though they were queried rows.

## Checks

[Opposite.lean](Opposite.lean) records the single variable port at each vertex with the fixed arrows implicit. It verifies missing ports, reciprocity, equality of the common tables, unaffected rows, the exchange involution and the counting bound given the stated conflict condition. The two `Guarded` theorems check the unmarked and punctured arguments given replay implications and capacity bounds. Axiom reports use subsets of `propext`, `Classical.choice` and `Quot.sound`. Machine simulation, the extraction of traces, and the correspondence of the guarded hypotheses to (3) remain hand arguments.

[exchange.py](exchange.py) checks all 24 and 40,320 controls at widths three and four, including 48 and 161,280 directed exchanges. It checks the full proposal records, all missing ends, both reply bits with each selected endpoint, all three control choices of mark, and equality in the abstract coverage bound. It also checks 125,000 branch and support profiles for the three-path argument. Run from the root with the [pinned setup](joint.md#scope-of-the-checks).

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-two-descriptions
python3 -B -Werror "$d/exchange.py"
(cd lean && export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" &&
 "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Opposite.lean")
```
