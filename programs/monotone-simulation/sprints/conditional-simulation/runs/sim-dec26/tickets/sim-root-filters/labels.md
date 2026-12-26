# What is gained by adding labels to the projected words?

Use the [actual extension condition](overlap.md#the-condition-on-a-negative-row) on a fixed context. Keep the same underlying ordinary class $`\mathcal A`$ and the same physical projections, called base bags here. An additional label is a function of an annotated row of $`\mathcal A`$. Each is a **separate bag containing only that label**, offering its entire alphabet on every input at a capacity at least its alphabet size. These are important restrictions. A label with a physical word in the same bag can give more information. Restricting the offers by the current input can also give more information.

The following results apply to the complete actual relation, with no assumption that every structural trace is realized. The sharpness controls use abstract increasing functions.

## Binary labels

Let $d$ be the number of new bits. Let $`\mathcal S_q`$ be survival with cutoff $q$ in the base bags on a given negative, $`\mathcal S'_q`$ survival after including the labels. As usual only bags at or below capacity on this input are relevant. Assume at least one such base bag. One can prescribe a dummy constant bag for the entire comparison. It has no effect when some base bag is in use, and avoids vacuous survival when no other bag is in use.

For all integer $`K\ge0`$,

```math
 \mathcal S_{f(d)K}\ \Longrightarrow\ \mathcal S'_K\space
 \ \Longrightarrow\ \mathcal S_K,\qquad\space
 f(0)=1,\quad f(1)=2,\quad f(d)=d+2\quad(d\ge2).
 \qquad (1)
```

Thus at zero cutoff any number of these bits adds **no power** to the condition. At polynomial cutoff, polynomially many bits can be removed by raising the cutoff within polynomial size. The implications concern the survival conditions, which are upper bounds on negative acceptance of [the compiled circuits](overlap.md#one-shared-circuit-for-all-comparisons).

### At zero cutoff

Fix the base choices certifying survival. Each value is represented by the set of all genuine rows in $`\mathcal A`$ realizing it. Say a set of rows touches the choices when it meets at least one chosen value in **every** base bag. Each chosen value itself touches the choices.

For each bit keep both sides of its partition that touch the choices, discarding any side that does not. Some side remains. If one side misses an entire bag of chosen values, any chosen value in that bag lies wholly in the other side and touches every bag. Moreover **every** set touching the choices meets a remaining side of each bit. If it misses one remaining side it is contained in the opposite side, which therefore also touches the choices. This gives partners from base to bit and from bit to bit. The reverse partners in the base are part of the definition. The original choices survive with these additions. Restriction back to the base proves the other direction of (1).

### Counting distinct terminals

For a set of annotated rows $R$ use

```math
 w(R)=|\{V(x):x\in R\}|.
```

It is subadditive under unions even when one terminal occurs in many rows. Fix base choices at cutoff $`f(d)K`$. Keep them all. Initially allow both options of every bit. Remove a bit option if its own weight is at most $K$, or if it has no intersection of weight greater than $K$ with an available option in some other bag. Remove one option at a time and stop at the first empty bit bag. If no bit empties, continue until no removal applies. Each removal has one of the following explanations, fixed when it occurs. An event means that an actual row has the removed value.

* A small event has weight at most $K$.
* For a base bag cited in the removal, the event meets **each** chosen value there in weight at most $K$.
* For a bit bag with both options present, the event meets each of its two sides in weight at most $K$. Call this a split. Its whole weight is at most $`2K`$.
* For a bit bag with one option left, let $E$ be the earlier removal event of its other option. The current event outside $E$ has weight at most $K$. Record $E$ as its sole predecessor.

The first three cases end a path of predecessors. For the fourth, charge the set difference just specified. When a path ends at a cited base bag, restrict to any one of its chosen values before charging the last event. Every row of the starting event in this restriction is covered by the charged sets of the path. In counting a union of paths a shared event is charged only once.

Suppose first that a bit bag empties. Follow the paths from **both** of its options. There are at most $`d+1`$ distinct events since this is the first empty bag. There are at most two endpoints. Choose one value in each cited base bag so that their joint support has weight greater than $`f(d)K`$. This uses just the base pair condition, or a single chosen value if the bags agree. With zero citations use any chosen base value. The two starting events cover this entire support. Each distinct event costs at most $K$ there, with an extra $K$ possible for each split endpoint.

For $`d=1`$ there is no split, so the price is at most $`2K`$. For $`d\ge2`$ the price is at most $`(d+2)K`$ except possibly when **all** $`d+1`$ events occur on the two paths and there are two split endpoints. In this case the paths are disjoint as lists of removal events since shared events have the same predecessor history. Every bit occurs, and only the starting bit occurs twice.

In that last case charge every event except one split endpoint at its previous price. On any as yet uncovered row the starting event of the other path is false since all its charges were included. In fact all its events are false, by induction from its paid endpoint using the paid set differences. The starting event on the path with the unpaid endpoint is therefore true. By its paid differences all events on that path are true. This fixes **every bit** on the uncovered rows. Thus the unpaid split event is needed on just one side of its splitting bit, of weight at most $K$. This saves the extra $K$. In all cases we contradict the weight of the base support.

Finally, a chosen base value might have no partner in a bit bag after the removals. If both options are present, its weight is at most $`2K`$. With one option present, charge at most $K$ for that intersection and trace one path from the missing option. There are at most $d$ removals and at most one split. Restrict the starting base value by a partner in the cited bag if there is a citation. As before the cost is at most $`f(d)K`$, an impossibility. This exhausts the requirements for the augmented family. Restriction proves the reverse implication at unchanged cutoff.

### The factor cannot be reduced for arbitrary row relations

Take $`K\ge1`$ and one always offered constant base value. Every row has a different terminal. For one bit take $K$ rows of each kind. For $`d\ge2`$ use a line of $`d-1`$ bits and a final separate bit.

* Use $K$ copies of each constant line with each final bit, giving $`4K`$ rows.
* For each internal cut of the line use $K$ more rows with ones before the cut, zeros afterwards and last separate bit zero.

There are $`(d+2)K`$ terminals. The zero option at the first line bit lacks a partner in the separate bit, since each intersection has weight $K$. Similarly the one option at the last line bit lacks a partner there. A one followed by a zero has weight exactly $K$ at each cut. Thus the first bit must be one, forcing ones along the whole line in contradiction with the last bit. This also covers a one-bit line. The base survives at any smaller integer cutoff. This is a possible incidence table even for a monotone OR with one singleton minimal word per row, a dummy high word on disjoint inputs and the bit values assigned as indicated. It does not require such a table to occur at a particular K3 start.


## Three options can already carry the whole positive circuit

At unchanged base and cutoff zero the smallest example is three singleton wins, one per bit of a three-input OR. Offer zero in each base bag and also one when that data bit is set. A losing input with three zeros passes the base condition since each pair of zeros occurs on the third singleton. One may use dummy positions to give the loser larger weight. By (1) every collection of fully offered binary singleton labels still allows survival. One ternary label indicating the winning coordinate prevents survival, since each option lacks a partner in its indicated base bag. Encoding the same label by two **separate** bits loses this effect.

Here is the general consequence for the [two laws](overlap.md#arbitrary-restricted-contexts). Let $G$ be any positive binary AND/OR circuit on the available observation bits, of size $S$. Take

```math
 \mathcal A=\{x\in\mathcal P:G(x)=1\},\qquad K=0 .
```

Use a base bag per observed bit, with offers as for the three-input example. Include a dummy constant bag. For constants use their fixed values. Use **one** fully offered label per gate, with these values on complete rows in $`\mathcal A`$.

| Gate | Zero output | Nonzero output |
|---|---|---|
| AND | 0 | 1 |
| OR | 0 | 1 if the first child is true and 2 otherwise |

All labels and the extra restriction on $`\mathcal A`$ together have ordinary cost $`O(S+u+1)`$ on top of the row predicates for $u$ observation bits. An OR pointer may use the complement of the first child inside this ordinary computation. Offers cost constant size per bag with capacities at most three. In [the circuit bound](overlap.md#one-shared-circuit-for-all-comparisons) the sum of capacities, number of bags and total offer cost are all $`O(S+u+1)`$. The extension cost uses the all-length ordinary premise with this additional gate description. The label values are never data wires supplied by the negative row.

On any surviving negative $y$, if a chosen value of any gate or input is nonzero then that node evaluates to one on $y$. Prove this in topological order. The input offers enforce the assertion. A true AND label must have partners at both children and every actual extension forces them both to be nonzero. A nonzero OR label fixes a child for which the same argument applies. Different extensions may supply the two children or other comparisons. The output must have a chosen nonzero value, since every row in $`\mathcal A`$ has output one. If the class is empty even the dummy bag fails. Hence

```math
 \mathcal S'_0\subseteq\{y:G(y)=1\}\quad\text{on negatives},\qquad\space
 \Pr_+[\mathcal A]-\Pr_-[\mathcal S'_0]\ge\space
 \Pr_+[G=1]-\Pr_-[G=1].
 \qquad (2)
```

The reverse transformation, from a survival gap to a circuit of at least that advantage, is [overlap (1)–(5)](overlap.md#the-condition-on-a-negative-row) under the ordinary premise. Thus unrestricted polynomial lists of ternary labels with an ordinary subclass can express the full weak positive separation question at polynomial price. This is a statement about the **same two distributions**, even when the circuit depends on them. It gives no independent reason to expect a gap. For an exact separator take all of $`\mathcal P`$.

### When a small joint range suffices

If a list of larger labels has only $M$ distinct **joint** values across $`\mathcal A`$, fix each of those values in turn as an additional ordinary restriction. Keep all physical bags and remove the larger labels. Also remove $d$ remaining binary singleton labels using cutoff $`f(d)K`$. OR the resulting $M$ circuits. This costs the sum of their individual prices and $`O(M)`$ gates. Membership in each restricted class costs at most the original joint label computation and a comparison with a fixed string.

Every positive of $`\mathcal A`$ is still accepted by its own circuit. If a negative passes some circuit, (1) restores the binary bags in its slice. Restore the larger labels at their fixed values. Every chosen option already has more than $K$ extending terminals with those fixed values. The dummy bag ensures the same for pairs of fixed labels. The negative therefore survives the original condition. This preserves the directed lower bound on the advantage of the **whole OR**. A single slice need not have that advantage. In particular $`O(\log n)`$ ternary labels may always be treated by a polynomial list of ordinary restrictions even with polynomially many additional binary labels. Separating the cases by all gate labels in (2) can cost exponentially many restrictions.

## Comparisons and checks

[Stergiou and Walsh, Theorem 1](https://cgi.cse.unsw.edu.au/~tw/swaaai99.pdf#page=2) compare a hidden variable holding an entire allowed tuple with generalized arc consistency on a nonbinary constraint. [Bessiere, Katsirelos, Narodytska and Walsh, Theorem 2](https://ijcai.org/proceedings/2009/0076.pdf#page=4) relate polynomial CNF decompositions of a consistency checker to polynomial monotone circuits, including a gate encoding. These give relevant precedents for local support and for (2). Here all pair relations are projections of **one actual annotated row class**, the input offers may themselves be circuits, and the support threshold counts distinct terminals. The binary-label bound concerns precisely that relation with unrestricted base bags. No general novelty or priority claim is made.

[Labels.lean](Labels.lean) proves the zero-cutoff lifting with an arbitrary type of rows and a nonempty collection of base bags, two counting inequalities and the induction on gates given the child implications. The sharp path count and the projection constructions are hand arguments. [labels.py](labels.py) checks 1,827 triples of base sets against all splits of four rows, 6,561 tables of distinct terminal counts for three bits at cutoff one, 36 sharp examples, the three-way split and 1,920 input evaluations of two-gate DAGs. Among the three-bit tables 179 fail, with maximum failing count five. These checks are finite illustrations independent of any asymptotic seed claim.
