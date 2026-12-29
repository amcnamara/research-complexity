# A bound in terms of the inputs used in both polarities

**SPREAD · candidate for reuse.** There is one full decision, fixed **before** any comparisons below, whose actual NOT word increases strictly with every raw port. On this one order, a single set of $O(P/\ell)$ cuts hits every certified interval arising from the following class. All comparisons, including mixtures of different placements, may be chosen after fixing the circuit.

* On the positive side, take any collection of at most $O(P^3)$ positive wire substitutions with at most $C\ell$ distinct variable wires each, for an arbitrary fixed $C$. Take any positives in their images and **all their supersets**. Allow every negative.
* Alternatively take any negatives in these images and **all their subsets**, against every positive. The two collections can be different. Every wire may be repeated arbitrarily and the substitutions may overlap everywhere. Constants can fix unrelated words on the other positions, including arbitrary interacting components. There is no boundary or treewidth hypothesis.
* More generally only a small number of inputs need to be read in both polarities by an appropriate one-sided test. Positive dependence on the remaining raw inputs is allowed to have full support. The test and the dependence can vary among the collection, subject to the joint price below. We include a version with overlapping readouts.

The cut set is even independent of the chosen collection for fixed scale constants. The **tests** at those cuts may depend on the collection. A single original decision and its order are shared across **all** collections. In particular a proof trying to carry one logarithmic test across a linear sequence of changes of exterior cannot force the lower gain in this way. A quantifier over all possible placements in **one** comparison needs the stated library bound or another common description.

## Decision and intervals

Use [the sprint](../../../../SPRINT.md) and [the fixed comparison](../../../../../beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) at `c060812c806717c8acbca153a2de1d39121b3dfc`. The labelled ordered split graph, constants, trees, matching and first-core singleton charge are fixed. With $P=16v$ ports write $\ell=\log_2 P$, $L=\log_2\ell$. Accept all supersets $U$ of coherent binary rows and reject all subsets $V$ of common two-entry table columns. Require zero error, charge each binary AND and OR and each unary NOT including raw complements once, free input wires, constants and fan-out. The lower comparison retains induced packing, fixed-alphabet Index lifting and connected rational Tseitin degree. The obstruction itself needs none of those lower estimates.

Use $X=U\cap Z,Y=V\cap Z$ for $`Z=\{(F_-,F_+)=(0,1)\}`$ from [the reviewed pair](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c`, or take both full closures. For a word $p$ of actual NOT inputs in topological order, earliest most significant, call $(l,h]$ certified for sign sets $A\subseteq X,C'\subseteq Y$ if

```math
 0\le l\le h\lt 2^k,\qquad
 \mu\big(A_{p\ge l},C'_{p\le h}\big)\gt P^8. \qquad (1)
```

Here $\mu$ is minimum positive binary gate count. The [tail rule](../l3-certified-windows/plateaus.md#fixed-decision-and-quantifiers) at `4569bdde7ae25970862d40225bc4b9f29a3c50fb` cuts the physical NOTs at guessed digits and folds backwards from the output by the first difference. Hence empty intervals never qualify at the literal cap. The same rule applies with the roles of the displayed sets and the full tails distinguished. Hardness on a restriction implies full hardness. Cheapness on that restriction rules out certification **by it**.

Use the full bypass of [equations (10)–(13)](../l3-certified-windows/raw.md) at `b1ecab80017e7723e527e53c65800afd5c4cfe4a`. We can take precisely its label, including its previous paid selectors. For a self-contained choice let $p_0$ be [the reviewed seven-rank word](../l3-review-windows/review.md) at `1f42985a23d9f3b842688c7f2759ab1c7040c197`. Use

```math
  p=|x|+e,\qquad e=p_0+b,\qquad b=O(P). \qquad (2)
```

Allow **any** nonnegative increasing integer $b$ with all cuts available positively at $O(P^7)$ cost. It may include the old scaled selector. It can also include the raw sizes of any fixed number of positive preprocessings within that price. No assumption of variation bounded independently of weight is made.

Explicitly, buy all positive cuts of $p_0$ and a positive answer $G_i$ for each true label $i$ by supplying constant selectors. This costs $O(P^7)$ in total by the reviewed size $O(P^6)$, since the remaining calculation at fixed selectors is positive. Count unary sums with quadratic tables. Read $p$ by binary search with a single NOT at each depth, gating the threshold at each node by the active prefix. Exactly the binary digits of $p$ are the NOT inputs. At leaf $a$ use the positive answer

```math
 \bigvee_i\big([p_0\ge i]\land[|x|+b\ge a-i]\land G_i\big).
```

Only $i=p_0$ can pass both guards there. Gate by that leaf and OR the results. This gives one physical $O(P^7)$ decision with $k=\ell+O(1)$ and $O(P)$ labels, below the literal cap eventually. Every single port opening strictly increases the word, so even a linear number of attained labels on one trajectory is possible.

## One-sided positive simulation

Consider a test with raw positive inputs and $t$ marked bits $z=(z_i)$, available in both polarities **in its description**. Write $C(x,z,\bar z)$ for the circuit after pushing signs to these literals. It uses only AND and OR on the indicated wires. Its value on consistent signs may be nonmonotone in $z$. On every raw word let $z=z(x)$ have positive circuits and put $r=\sum_i z_i$. Assume for some positive integer $d$ that the nonnegative slack

```math
 E=d|x|-r
```

has positive cuts, paid below. The main case is $d=1$ and distinct marked raw bits. For a member covering $A\subseteq U$ require

```math
 \begin{aligned}
 x\in A &\ \Longrightarrow\ C(x,z,\bar z)=1,\\[0pt]
 y\in V,\ z'\le z(y) &\ \Longrightarrow\ C(y,z',\overline{z'})=0 .
 \end{aligned} \qquad (3)
```

One may mark raw bits in **every** occurrence, positive ones included. A test that accepts $A$ and rejects $V$ with negative literals on just those bits then satisfies (3) by downward closure of $V$. More generally the raw wires held fixed in (3) must be used only positively. The second line guards against a false signed guess becoming a witness. Correctness on a mixture of signs only inside $Z$ would not by itself imply it.

For start $j\ge0$, width $a$ and a set $D$ of cleared bits let $z^D$ be $z$ with those bits zeroed and $r_D$ its count. Compute

```math
 \begin{aligned}
 B(D,0)&=[r_D\ge j],\\[0pt]
 B(D,a)&=[r_D\ge j]\land\big([r_D\ge j+a]\lor
 C(x,z^D,(B(D\cup\{i\},a-1))_i)\big)\qquad (a\gt 0).
 \end{aligned} \qquad (4)
```

At any state with $r_D\ge j$ where the consistent decision is true, this returns one. Each needed true opposite has zero bit, so clearing that bit leaves the entire consistent decision and rank unchanged. Apply induction and positivity of the literal circuit. At a negative with $r_D\lt j+a$ the simulation returns zero. If above the lower guard, every false opposite belongs to a present bit. Clearing it lowers the count below the next overflow and the consistent decision is still false by (3). Induction gives zero for those wires, and the simulated answer is bounded above by the false consistent answer. Width zero is immediate. This is the [earlier clearing recurrence](../l3-certified-windows/cuts.md#clipping-local-affine-tests-with-varying-exterior-rank) used **only** on the signed part of the test.

For a raw weight interval of $w$ levels starting at integer $l$, even a negative start, return

```math
 \bigvee_{j=0}^t \left([E+j\ge dl]\land B_j(\varnothing,dw)\right). \qquad (5)
```

At a covered positive with $`|x|\ge l`$ use $j=r$. At a negative with $`|x|\lt l+w`$, any live term has $r\lt j+dw$ by subtraction and fails. Thus only the **marked bits** enter the subset count. A test on complemented raw ports with the two sides interchanged gives the other direction by exchanging AND and OR and the constants. Indeed weight on those inputs is $`P-|x|`$. Use start $P-l-w+1$ before dualizing. This requires no physical input negations in the resulting circuit.

Take the OR of all positive-side tests and the AND of all dual tests. To lift either kind from weight to (2) at start $l$, take

```math
 \bigvee_{i=0}^{\max e} [e\ge i]\land T_{l-i}(x), \qquad (6)
```

where $T_s$ is the weight test starting at $s$. On the upper tail $i=e$ suffices and on the lower tail every enabled term fails on the required negatives. One may also enforce the two exterior cuts of $p$ to clip the output. The actual order may thus include raw bypasses shared with the decision. No cut is assumed to meet every path.

## Physical price

Allow $t\le C\ell J^\gamma$, $G=1+\log_2 J=o(\ell)$ for $J\ge1$ and fixed $C,\gamma\gt 0$. Use

```math
 d\ge 1,\qquad dG=o(\ell),\qquad
 w=\left\lfloor c\ell/(dG)\right\rfloor .
```

A common upper bound $d$ suffices by padding slack with copies of $`|x|`$. Count every member of both libraries, allowing sharing explicitly. Charge once for all common positive input circuits and cuts for the $z_i$ and $E$, at most $O(P^7)$ gates. For each member charge its literal circuit size plus $P^2$ and require the sum to be $O(P^{13/2})$. These exponents are sufficient, with room for the construction below.

The number of distinct cleared sets is at most $P^{1/4}$ eventually for sufficiently small fixed $c$. Indeed for $a=dw$ use $\sum_{i\le a}\binom{t}{i}$, enlarging $t$ to $\lceil C\ell J^\gamma\rceil$ and choosing $c$ below $C/4$. Its logarithm is at most

```math
 a\log_2\frac{e_{\rm nat}\lceil C\ell J^\gamma\rceil}{a}
 \le \frac{c\ell}{G}\left(\log_2(4e_{\rm nat} C/c)+\log_2 G+\gamma\log_2 J\right)
 \le \ell/4
```

eventually, where $e_{\rm nat}$ is the base of natural logarithms. This is uniform even for slowly growing $G$. Starts $j$, remaining widths and all local counts contribute only $P^{o(1)}$ factors. The last comparisons in (5) at all relevant weight starts require $O(P(t+1))$ gates per member. Lifting the combined tests in (6) costs $O(P^2)$ for all starts at width $w$. Width $w$ already covers every shorter interval of (1) by using its left endpoint. Including all underlying cuts, library, sums, markers and selector, $O(P^7)$ gates suffice jointly. In particular **each** comparison fits $P^8$.

Every certified interval on the indicated one-sided families has $h-l\ge w$. The positive multiples of $w$ hit every such interval in the **same** actual label range. This gives $O(PdG/\ell)$ disjoint intervals, even for an arbitrary union over separately eligible comparisons. For a mixture within one comparison fix both paid libraries. Write $A_l,C_l$ for the two tests. With a remaining-tail test $B$ on the two uncovered sets, $A_l\lor(C_l\land B)$ solves the original tails. Thus any short hard interval survives intact on the uncovered sets at price $P^8-O(P^7)$ for sufficiently large constants in the subtraction. This last rule, as in [the full bypass](../l3-certified-windows/raw.md#global-implication-for-changing-the-tops), preserves the labels on all inputs.

At fixed $d,J$ this excludes **every** unbounded packing factor by this mechanism. With growing parameters it excludes factors growing faster than $dG$, in particular the midpoint when $dG=o(\sqrt\ell)$ and linear growth when $dG=o(\ell)$. The charge holds on every subsequence. If the chosen library actually covers a whole required side, positive clipped answers at multiples of $w$ decide the bins via one selector for $\lfloor p/w\rfloor$ with $\ell-L+\log_2(dG)+O(1)$ NOTs. This is a restricted upper implication unless coverage holds on the full promise. No such unrestricted coverage is known here.

## Arbitrary repeated wires and both generated closures

For a wire substitution let $I_i$ be the nonempty set of positions copying variable $i$, with the other positions fixed to zero or one. There is no bound on the number of occurrences. For the positive-side test require the compulsory ones and set $z_i$ equal to the AND of the corresponding positions. Construct the substituted word from these $z_i$ and test its affine hull feasibility. This test has ordinary binary signed size $O(P^3)$ independent of the substitution. Compute local hull equations by constant tables. For each of $O(P)$ columns in the system keep a pivot if available among the unprocessed rows, choosing first by prefix tests. With one pivot selected, eliminate it in the other unprocessed rows by binary addition. Selecting and updating those $O(P)$ rows of length $O(P)$ per column fits the bound, including the final inconsistent constant check. Push signs to the inputs by computing both polarities. A coherent row gives feasibility. Under a common table cover each local affine hull still obeys its covering parity equation, whose sum would contradict the singleton charge. No soundness assumption about intermediate gap words is needed.

At a superset of an image positive, the reconstructed word contains that image. At any negative passing the compulsory test and **any** smaller proposed $z'$, the reconstructed word is contained in the negative. This proves (3). In complemented coordinates use the same construction for the transformed image with constants interchanged, using failure of feasibility on the complement. Equivalently take the OR on each fiber for the upper reconstructed word and check the forbidden ones. This covers the entire downward closure of the image negatives. The slack cuts in each computation come from summing $`\min(|x_{I_i}|,|I_i|-1)`$ and the remaining raw ones, using $O(P^2)$ binary gates per substitution. Up to $O(P^3)$ substitutions on each side meet the price. The variables can be chosen anew in each. This includes a signed description of a hard test on $C\ell$ variable wires even if those wires control a linear number of distant physical ports. The constant in $C$ affects the width constant, never the polynomial degree.

There is a useful general load calculation. Suppose each positive marker $z_i$ has support $I_i$ and at most $d$ such supports contain each raw position. Then

```math
 E=\sum_i (|x_{I_i}|-z_i)+\sum_j(d-\#\{i:j\in I_i\})x_j
```

for markers zero at zero. A local threshold at $a$ for the first summand passes above weight $a$, fails below it and uses the opposite of $z_i$ at weight $a$. This last test is positive on the slice by using threshold $a$ on the other positions for the complementary literal of each input, with the two exterior guards. One may compute all those comparisons separately and sum the unary results. The calculation gives a positive implementation, with the actual cost still charged under the stated budget. Merely using load one with overlap can give a decreasing slack.

## Checks

[Bands.lean](Bands.lean) verifies both inductions for an arbitrary state space, the slack comparison, the adverse direction of (6) and a combination rule. [bands.py](bands.py) tests 32,768 evaluations over all three-bit truth tables, 49,152 inclusions, 8,064 shifted cases and 500 wire comparisons. There are 2,827 false positives if one treats every false entry of an arbitrary table as downward protected and 24 decreases of the putative slack if load is ignored. Gate counts, the nonuniform interpretation, the received physical decision and the asymptotic deductions are hand proofs.
