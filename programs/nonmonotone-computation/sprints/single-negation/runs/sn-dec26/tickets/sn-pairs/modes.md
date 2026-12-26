# When one identified pair already tests removal

For a class of sources with one missed query, the [bank construction](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/pairs.md) can be reduced from $n$ identified pairs to **one**. The cost is at most twice the original table width. The deduction quantifies over every redesigned guard, producer and choice of shared gates after the identification.

## Class and conclusion

Use [the same model and miss count](repair.md#input-and-the-one-missing-bit). In the actual unfolded high cofactor call a context **bare** when the path from its hole to the output passes through OR gates only. Equivalently there is no sibling proof on this path. A sibling proof with no raw labels still counts as a sibling. All bare contexts at a gate give the same column. When present, it contains every other column there, since removing exterior labels preserves a zero of the positive guard.

Let $`\mathcal C`$ consist of sources of binary size $B$ with a consistent choice of width $`w\ge1`$ and at most one missed prime parent column. If there is a miss, **every representative of that prime must be bare**. For example, an AND feeding the root through ORs only qualifies. Other columns at the same gate may have siblings. Use a single polynomial in $`B+w+1`$ throughout each assertion.

1. All sources in $`\mathcal C`$ admit polynomial-size positive circuits for the same total output.
2. On all sources in $`\mathcal C`$, identifying **one** raw pair always gives some implementation with at most one NOT, polynomial binary size and polynomially many all-one rectangles covering each of its own default matrices.
3. The same holds for any collection of disjoint pairs.

**These assertions are equivalent.** For the implication from 2 to 1 it even suffices to test pairs read once per member. No condition on missed products is needed after identification. The proof also gives the following implication without the bare hypothesis. Single-pair stability on all sources with at most **two** misses would give polynomial removal on all sources with at most **one** miss. This last implication changes the source class.

The easy directions use a positive answer, simultaneous wire substitution and the zero guard, then restriction to one pair. Here is the converse.

## Two ways to supply each old leaf

Write $`f(x)=H(x,\neg G(x))`$ with positive $H,G$. Keep every binary gate of the high proof DAG in the construction, including its shared uses. We use the syntax obtained by replacing the NOT output by one. A positive source or constant guard needs no argument, so suppose $`G(\mathbf1)=1`$. Drop unused variables, leaving $`1\le n\le B+1`$ by the edge count in the ancestor DAG. The NOT has one input and does not change that bound.

Use a graph on $N$ vertices with an edge and maximum degree four, and the occupancy and conflict signals

```math
P=\bigwedge_i(o_i\lor z_i),\qquad Q=\bigvee_{\{i,j\}\in E}o_i o_j.
```

Add one bank of $n$ inputs $a$ and **two** further bits $u,v$. Set

```math
M=\bigwedge_i a_i,\qquad b=PMu,\quad c=Qv,\quad S=b\lor c,
\qquad Y_i=x_i\lor(ca_i).
```

The sole NOT is $`z=\neg G(Y)`$. Feed the old continuation $H$ using

```math
x_i^*=(b x_i)\lor(c(x_i\lor a_i)),\qquad
1^*=S,\qquad 0^*=0,\qquad z^*=S\land z. \qquad (3)
```

In particular replace every old constant one, and let every old consumer of the NOT read the same $`z^*`$. When $S$ is high the data are $Y$ and the other replacements have their original meanings. Otherwise all leaves feeding the continuation are zero. Thus the full answer is the increasing bit

```math
F=(b\lor c) f(Y).
```

Charge at most $`2B+6N+7n+5`$ binary gates by making separate copies for the guard and continuation if necessary. Occupancy and conflict cost at most $`6N`$, the bank fewer than $n$, and routing $`6n`$ including the guard data. The remaining products and the two shared signals cost at most five. The two bits $u,v$ have one outgoing wire each.

Setting $`u=v=t`$ gives exactly

```math
F_{\rm tied}=t\, (PM\lor Q) f(x\lor Qa)
           =t F_{\rm eq}. \qquad (4)
```

The last factor is the answer after **all** identifications in the cited bank construction (21). Its cost of redesign will constrain $f$.

## Proof matrices before identification

Tag each supplying proof in (3) by which selector it proves. The high NOT wire is now a one. At the interface of each old leaf a proof still has a tag, including at $`z^*`$. Project a proof at an old gate to the old proof by collapsing each supply. It is pure of one mode if all its tags agree, and mixed otherwise. Every old proof has lifts in both pure modes, independently at different occurrences.

* In the first mode the support omits $v$, so $`c=0`$. Exactly the old raw labels occur in $x$. The bank in $b$ cannot activate any extra logical leaf.
* In the second mode $`c=1`$. Each selected old raw label is supplied by its own $`x_i`$ or $`a_i`$, and no other part of this mode supplies either label for an unselected index. Thus $Y$ is again exactly the old support.
* A mixed proof supplies all of $a$ via $b$ and has $`c=1`$. It makes $Y$ all ones and is rejected.

Consequently a complete proof passes exactly when it is pure and its projection passes. At an old gate a context with a sibling can be lifted with its exterior entirely of either mode. A mixed exterior accepts nothing. A bare context imposes no choice of mode.

**Rows.** For a fixed mode, lift each old prime row by keeping its answers in bare contexts and in exteriors of this mode, and assigning zero elsewhere. This preserves unions and gives actual rows. Mixed rows are empty. Thus at most $`2w`$ primes suffice on old row gates.

**Columns.** For an old column $C$ let $`C^0,C^1`$ consist of pure lifts in each mode of its proofs. A non-bare representative gives both as actual columns. A bare representative gives $`C^0\cup C^1`$. The following detail prevents loss of a required child column.

If $D$ has a non-bare representative and a prime $`C\subseteq D`$ had only bare ones, then maximality would give $`D\subseteq C`$. Equality contradicts the premise about $C$. Hence every prime used to decompose $D$ has non-bare representatives too.

It follows that each non-bare column decomposes separately by mode. For the bare column, take the union over both modes of its old prime decomposition. If the bare column itself is prime and has only bare representatives, use its single combined lift instead. If it has a non-bare representative, the combined lift is the union of the two actual separate lifts. These generators are actual columns, at most two per old prime. Every new prime must be among them. This proves the column bound $`2w`$.

**Products.** In a non-bare lift of a parent query only its specified mode is possible on both children. In a bare lift either common mode is possible. For a passing old query lift each old product using that same mode on its two sides, taking both versions when both are allowed. Each child factor has a non-bare representative because the parent AND supplies a sibling. The factors can therefore be lifted separately. If the lifted factors need further decomposition into new primes, distribute their unions. This proves coverage without any newly missed query from a passing column.

Each old miss thus gives at most two misses. A missed prime having **only bare** representatives gives at most one, the combined column. If still missed, that column has only bare representatives since it contains nonempty parts in both modes. This is why (3) maps $`\mathcal C`$ into itself. It is also why merely having one bare representative would not suffice for this argument.

**Introduced gates.** Give all new leaf supplies and their interiors row tables. Each supply has at most two behaviors, one per mode. Within a selector, all proofs of any given subgate are interchangeable in each context. Each completion in the first selector forces the whole bank, and each in the second forces the conflict. The port choices have no further effect, since the first mode omits $v$ and mixtures are rejected. Within $`x_i\lor a_i`$ either choice supplies the same index in the second mode. Raw leaves have at most one proof. Gates private to the guard are outside the high producer. Using rows at old leaves can only waive product checks at their parents. This accounts for sharing of selectors, data and constants in one table per physical gate.

## Applying the bank obstruction to an arbitrary rewrite

Write $`B',w'`$ for the redesign's binary count and a bound at least one on its rectangle counts. One cannot generally plug a one into a raw coordinate and presume the default language unchanged. Here it is justified.

**Mandatory coordinate.** If an increasing output implies the presence of a raw bit $t$, setting $`t=1`$ preserves the default proof language of every one-NOT implementation when retaining the proof syntax. Every accepted proof has true support by high-cofactor evaluation at that support. Hence it already contains $t$. Every rejected proof stays rejected when $t$ is added to the support evaluated by the guard. Keep the constant leaf and its wires in place without simplification. Thus the old covers restrict, with no change to the binary count. For an already positive implementation simply restrict its output.

Apply this observation to (4), then [the bank inequality (22)](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/pairs.md#after-identifying-the-pairs). If $`\sigma`$ is the minimum vertex cover size of the crossing edges of a balanced cut with both sides at least $`N/3`$, it gives

```math
S_0(f)\le B'\qquad\text{or}\qquad
2^n B'w'\ge (17/16)^\sigma. \qquad (5)
```

For completeness, the argument uses the new guard at each conflict edge with the whole bank on, $`x=0`$ and all other ports off. A low test extracts $f(a)$ from the high cofactor by varying the bank. If none is low, every conflict with the full bank has high guard. At a maximal independent orientation with the full bank, the low cofactor either computes $f(x)$ or misses a true input. In the latter case some accepted high proof is enabled and its support must use the full bank and all ports of this orientation, since it has no conflict.

Here are the remaining counting details from [the cut argument](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/lift.md#applying-the-proof-cut). Weight an occurrence by the closed neighborhood size of its one-port vertices. At the root this is $N$ by maximality, at leaves at most five. Descending via the chosen child of ORs and the heavier child of ANDs finds a binary occurrence of weight between $`N/3`$ and $`2N/3`$ for $`N\gt15`$. Group proofs by gate, covering rectangle and subset of the bank inside this occurrence. Every splice in a group retains the bank, including when labels repeat. It passes and therefore has no conflict.

Let $U,W$ be the unions of one-port vertices inside and outside the cuts in one group. No edge connects $U$ to $W$. Fix a member with inside and outside sets $L,J$. Across the cut of the closed neighborhood of $L$, each crossing edge touches a vertex outside $`U\cup W`$. Its inside endpoint cannot be in $L$, so has a neighbor there and cannot be in $W$. If in $U$, its outside endpoint cannot be in $W$. That endpoint must then have a neighbor in $`J\subseteq W`$ by maximality and so lies outside $U$ too. This leaves a fixed set of at least $`\sigma`$ vertices avoided by the group. Under a uniform independent set followed by greedy extension, the probability of this avoidance is at most $`(16/17)^\sigma`$. Condition successively on avoiding earlier vertices before extension. At the next vertex, removing its neighbors and inserting it maps omitting sets to containing sets with at most sixteen preimages. Extension can only reduce avoidance. Summing over groups proves (5).

Take the square grid of side $`4096(B+1)`$. A balanced cut has at least a third of a side in crossing edges, by counting mixed rows or using a full and empty row. Hence $`\sigma\ge4096(B+1)/12`$. Since $`(17/16)^{16}\ge2`$, the second branch forces $`B'w'\ge2^{n+1}`$. Recursive cofactoring via $`f_0\lor x_i f_1`$ gives positive size below that. Thus always $`S_0(f)\le B'w'`$. The grid has polynomial overhead. For linear nonuniform overhead one can instead take the [two-path graphs](https://github.com/amcnamara/research-complexity/blob/89c7b5c21b038e656f417e72c55e2bb2dc55deec/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-one-product/price.md#narrow-tables-can-cost-essentially-the-full-positive-size) with $`\sigma\ge N/80`$ and $`N=\Theta(B+1)`$ sufficiently large. This proves the claimed polynomial implications. No hardness assumption or preservation of any old guard is used.

## A control with a sibling

[The test](modes.py) uses a left and right choice of two among four variables, with one membership probe per position on each side. The main branch accepts unequal choices. In the first version the product feeds only an OR. In the second a fresh raw main tag is required by an AND, and gates the main guard term too. Here is one realization as a total increasing output. With $`L,R`$ the two thresholds, let $`z=\neg G`$ and use $`Lz,Rz`$ both in the main product and in their respective probe branches. The guard tests intersection size at least two on the main branch, or an active probe with two available positions other than the indicated one. On proof supports this tests exactly the intended rejections. In the version without a main tag the main guard term cannot fire on a probe proof, since it lacks the other side.

To complete the output, OR in $`G\land A`$ where $A$ tests existence of a main pair of distinct two-sets with its required tag, or an enabled probe choice containing its indicated position. This is a fixed positive DNF. Below $G$ every enabled proof passes, so the result equals $A$ everywhere. All proofs in the extra private branch are high, also after (3), and contribute only empty rows or columns. The test omits that branch when counting nonempty primes.

| Guard and producer before the single identification | Prime rows and columns per child | Misses at the product |
|---|---|---|
| Original, either exterior | 6 and 4 | 1 |
| Tagged, OR path only | 12 and 8 | 1 |
| Tagged, exterior input | 12 and 8 | 2 |

The misses are forced at caps four and eight respectively by the child row counts. This is a failure of one proposed preservation argument with an exterior input. It gives no lower bound for all reductions. A separate six-variable check compares (3) with its full-cube formula on $262144$ words and checks (4) on all $131072$ tied words for a single graph edge.

[Modes.lean](Modes.lean) checks the selector identities, support implications, mandatory-coordinate implication, lifting products and the containment step for sibling contexts. With Lean 4.19.0 and `--trust=0 -DwarningAsError=true`, `mandatory` and `boxes` use no axioms, `tied` uses `propext`, `Classical.choice` and `Quot.sound`, and the others use `propext` and `Quot.sound`. The translation to the gate matrices, bounds and graph counting are hand proofs. The implication for one pair is a candidate for separate review. The historical equivalence for simultaneous pairs does not supply this one-pair conclusion by itself.
