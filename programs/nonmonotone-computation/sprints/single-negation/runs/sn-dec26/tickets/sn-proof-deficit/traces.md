# Saving the deficit on a subset of labels

**A sufficient condition at growing deficit.** Use the [given two positive circuits](https://github.com/amcnamara/research-complexity/blob/a701adc2855f0d1a76e435a808f984e7c8104618/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/statement.md#the-two-representations), with $`a+b=m-1-d`$ and positive gate cost $c$. This construction allows a new encoder, two new positive branches and a single majority on independent ports. It does not require a complementary raw input. Write $`D=n+m+c+1`$.

Choose a subset $B$ of $r$ labels and let $C$ be the remaining $`l=m-r`$ labels. List subsets of $B$ in two families $`\mathcal I,\mathcal J`$. The **trace** of a proof is the intersection of its distinct labels with $B$. Require only that at each true raw input **some** enabled short left proof has listed trace, and at each false input **some** enabled short right proof has listed trace. Equivalently use short accepting sets throughout. Discard traces longer than the corresponding budget. Put $`t=1+|\mathcal I|+|\mathcal J|`$. Define

```math
e=\max\left(\{0\}\cup
 \{d-|B\setminus(I\cup J)|:
 I\in\mathcal I,\ J\in\mathcal J,\ I\cap J=\varnothing\}\right). \qquad (5)
```

For nonnegative $`h+k=e`$ there is a total code with $`O(D^2)`$ ports and gate count at most

```math
O\left(D^4+
t(1+\max(h,k))(c+m^2+1)
\sum_{j=0}^{\max(h,k)}\binom lj\right). \qquad (6)
```

Thus polynomial trace lists and **bounded residual** $e$ suffice, including when $`d=\lceil\log_2 m\rceil`$ or larger. In particular one may take $`r=O(\log D)`$ at no superpolynomial list cost if the disjoint traces together leave $`d-O(1)`$ labels unused there. Intersecting traces need no size test. Neither the existence of a suitable $B$ nor the efficient recognition of the coverage condition is assumed for all inputs to the original problem.

## The switch

Enlarge the right tests to the dual of the left tests as in [the owner's criterion](https://github.com/amcnamara/research-complexity/blob/763e3e4b42dce84f804b017fc1d9e0daecf13ee5/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/criterion.md#a-positive-test-through-a-chosen-number-of-layers). Thus work at the left vector and its complement. If there is no disjoint listed pair, the positive test that some listed left trace is contained in the $B$ bits is exact on the image. A true input has one, and on a false input the enabled right trace excludes every left trace. Empty lists include the constant cases. This gives a positive encoder and an independent projection for both branches, with the majority and its gate cost included even if unused.

Otherwise put $`s=r-d+e`$. We have $`0\le s\le r`$ and

```math
I\cap J=\varnothing\ \Longrightarrow\ |I|+|J|\le s,
\qquad l+s=(a+h)+(b+k)+1 .
```

For $`u\in\{0,1\}^B`$ let $`\alpha(I)=\min(|I|,s)`$ and $`\beta(J)=\min(|J|,s)`$. Add $s$ unary bits $y$ to the encoder, with weight

```math
\lambda(u)=\max\big(\{0\}\cup
 \{\alpha(I): I\in\mathcal I,\ I\subseteq u\}\big).
```

Use positive conjunctions for trace inclusion and one disjunction of qualifying conjunctions per unary level. On the image $`I\subseteq u`$ implies $`|y|\ge\alpha(I)`$. If $`J\subseteq\bar u`$, every enabled $I$ is disjoint from $J$. Consequently $`|\bar y|\ge\beta(J)`$, including when no $I$ is enabled.

Now allow **all three words** $`u,v,y`$ on $`B,C,[s]`$ independently. At trace $I$ fix the $B$ inputs of $U$ to the characteristic vector of $I$, and prune the resulting circuit on $C$ with budget $`a-|I|`$ and depth $h$ by [COMPOSITION (3)–(4)](https://github.com/amcnamara/research-complexity/blob/763e3e4b42dce84f804b017fc1d9e0daecf13ee5/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/criterion.md#a-positive-test-through-a-chosen-number-of-layers). Call the result $`L_I(v)`$. It accepts whenever a support of this budget is present, and is exact for that condition on words of weight at most $`a-|I|+h`$. Use the circuit directly if the budget exceeds $l$. Define $`R_J`$ on the other side with $V$, $`b-|J|`$ and $k$. Form two positive tests

```math
\begin{aligned}
L(u,v,y)&=\bigvee_I
 \big([I\subseteq u]\land[|y|\ge\alpha(I)]\land L_I(v)\big),\\[0pt]
R(u',v',y')&=\bigvee_J
 \big([J\subseteq u']\land[|y'|\ge\beta(J)]\land R_J(v')\big).
\end{aligned}
```

Use the dual circuit $`R^*(u,v,y)=1-R(\bar u,\bar v,\bar y)`$ built by swapping gates and constants. Use branches $`A=R^*`$ and $`A\lor L`$ with switch $`[|v|+|y|\ge a+h+1]`$. On the image every true input enables $L$ and every false input enables $R$ on the complementary word. These follow from the chosen short proofs and the unary weight inequalities.

**No fall on the entire cube.** A fall would have to go from a low word to a high word above it. Let $`u,v,y`$ be the low word enabling $L$ by trace $I$ and $`u',v',y'`$ the complement of the high word enabling $R$ by trace $J$. Corresponding supports are disjoint. Hence $`I\cap J=\varnothing`$, and neither trace was clipped. Therefore

```math
|v|\le a+h-|y|\le a-|I|+h,\qquad
|v'|\le b+k-|y'|\le b-|J|+k .
```

The two prunings now give short proofs inside disjoint labels, contrary to global intersection. An independent word may have a completely incorrect unary encoding. Only the two positive guards on unary counts entered the argument.

**Image correctness.** At a single word enabling $L$ and its complement enabling $R$, the traces are again disjoint and unclipped. If the input is a true high word and $R$ fires, the second displayed bound certifies a short right proof disjoint from the supplied true proof. At a false low word where $L$ fires, use the first bound and the supplied false proof. Both are impossible. True low and false high words are settled directly by their own enabled tests.

## One unweighted majority

The $r$ original trace bits are needed to exclude conflicts. They must be present even though the switch ignores them. To realize this, treat them together with the raw bits as $`N=n+r`$ spare coordinates. Set $`q=N+1`$, $`T=a+h+1`$ and $`W=q(l+s)+N`$. Use $`2W`$ independent ports in this order.

* Carry $x$ and $u$ on the first $N$ ports.
* Repeat each of the $`l+s`$ counted features $q$ times.
* Append $`W-qT`$ ones and $`qT`$ zeros.

All counts are nonnegative because $`1\le T\le l+s`$. On arbitrary ports let $M$ be majority accepting ties. Decode each counted group by

```math
(\text{all designated ones high}\land\text{all group bits high})\lor
\big(M\land(\text{some designated zero high}\lor\text{some group bit high})\big).
```

These are [the published projection tests](https://github.com/amcnamara/research-complexity/blob/8d5ea33795ebe3bda2521db72a8e184f67781e72/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-majority/controls.md#making-one-integer-threshold-into-a-full-majority) with extra spare coordinates. They give the exact feature vector on the image. At low majority fewer than $T$ groups decode high, since $T$ full groups and all designated ones would reach $W$. At high majority at least $T$ do, since otherwise the total is at most $`q(T-1)+W-qT+N=W-1`$. Keep $u$ unchanged. This positive map on the independent ports has exactly the switch already proved safe. Use its two positive branches and one NOT of the shared majority. The original label bank costs at most $c$, trace tests and unary encoding cost $`O(tm+m^2)`$, and the per-trace prunings give the sum in (6). Prefix thresholds and projection groups cost $`O(W^2)`$ including the majority, with $`W=O(D^2)`$. Thus every gate and port fits (6).

## Scope controls

**Which pairs matter.** Let $`p\ge5`$, $`s=2^p`$, $`d=p+2`$, $`l=s+3`$, $`r=s+d`$, $`m=2s+d+3`$ and $`a=b=s+1`$. This has exact logarithmic deficit. For three raw inputs $x,y,z$ take as first core label their majority. Use $z$ on the remaining core labels, $y$ on $B$ and dual right tests. Each proof circuit requires its first core label and either at least $`s+1`$ core labels or at least $s$ labels from $B$. Global intersection follows from the first label. On either side when that label is present, one of the two repeated bits on that side is high. The bit represented is majority.

Use the empty trace and the same fixed $s$-subset on both lists. A full $s$ labels in $B$ are necessary on the left at $`(1,1,0)`$ and on the right at $`(0,0,1)`$. The two separate worst sizes sum to $`2s\gt r-d`$. But two such heavy traces always intersect, since $`r\lt2s`$. The disjoint pairs give $`e=0`$.

**Why guard the unary word.** At $`l=3,r=4,d=3,a=2,b=1`$ take $`U=u_1\land(v_1\lor(v_2\land v_3))`$ and $`V=v_1`$, with listed traces $`\{1\}`$ on $B$ and the empty set respectively. Short proofs intersect at the first core label. Take the core as raw input, $`u=(1,0,0,0)`$, with dual right tests. The bit is $`v_1`$. Here $`e=0,s=1`$. If the left unary test alone is dropped, on independent words with this $u$ and $`v=(0,1,1)`$, increasing $y$ from zero to one makes the output fall from one to zero. The incorrect low word is outside the image. The duplicated and padded words realize this same edge comparison as a comparable pair of ports. This tests the construction while a different positive code is immediate.

**A limitation for every choice of $B$.** Take $`m=2L+2`$, $`d=\lceil\log_2 m\rceil`$, $`b_0=L-d-1`$, $`a=L+1,b=b_0+1`$, for large $L$. Give $`2L`$ raw labels in $L$ pairs, and two more labels $`\alpha=[|x|\ge L]`$ and $`\beta=[|x|\ge 2L-b_0+1]`$. Use dual tests on the right.

* The left circuit requires its $`\alpha`$ label and either its $`\beta`$ label or a hit in every pair.
* The right circuit requires its $`\beta`$ label and either its $`\alpha`$ label or at least $`b_0`$ raw labels including both members of some pair.

Short proofs intersect globally by a common flag or a hit in the complete pair. The represented bit is the positive left circuit on its tests. Every one has a short proof by taking the flags or a transversal with $`\alpha`$. Every zero enables $`\beta`$ on the right and either both flags there or a raw set of size at least $`b_0`$ containing a complete pair, which can be shrunk to that budget. Costs are polynomial.

At each raw transversal $S$ the only enabled short left set is $`S\cup\{\alpha\}`$. At the complement of each raw $`b_0`$-set $T$ containing a complete pair the only enabled short right set is $`T\cup\{\beta\}`$. Thus their respective traces are forced. If $B$ contains more than $`L/3`$ raw labels, the transversals give more than $`2^{L/6}`$ different traces by varying a choice in every touched pair. Otherwise take any transversal $S$. Include in $T$ every raw label in $`B\setminus S`$ and a complete pair outside $B$. Fill to $`b_0`$ outside $B$, possible since $`L/3+2\le b_0`$ for large $L$. The traces on $B$ are disjoint and together cover $B$, even when flags are included. Hence $`e=d`$. This rules out polynomial lists with bounded residual **for this presentation**. The raw target already has a polynomial positive circuit.

[COMPOSITION (20)](https://github.com/amcnamara/research-complexity/blob/2648dbc7ed49c6c7a52e8edd51ed601c8617262f/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-total-code/supports.md#cost-and-quantifiers) concerns how often a **group** pattern can lie between an enabled proof and its available groups, on two special sets under a price cap. Here coverage is existential at **every** input and (5) uses pairs of traces on **distinct labels**. In particular merging identical tests can change (5).

## Checks

[Trace.lean](Trace.lean) checks the spare unary capacity when an enabled maximum is zero or attained, the two exact ranges at a crossing, the order argument from the absence of such a crossing, and the image logic from the one-sided implications. The four axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. Disjointness of the traces, the pruning properties, the physical implementations and the general estimates are hand arguments.

[traces.py](traces.py) takes every subset $B$, all short traces and every split of (5) on three systems with six, seven and eight labels. The first and third accept all oversized sets. The middle system is the missing-guard control. There are 128 direct projections and 550 switched cases. It checks 334,656 independent words in the switched cases, 112,640 prescribed evaluations there, and 1,687,872 edges including the direct cases. Separate tests of the positive projection on all 182,272 independent words of seven small padded systems check 1,402,880 edges, the cutoff and every encoded input. These checks concern the two modules separately.
