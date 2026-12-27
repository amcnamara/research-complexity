# A whole reverse rectangle from implication tests

**Candidate for reuse, lift2-dec27.** A monotone producer using only implication ports before a single NOT can constrain a family of possible edge sets with no fixed list of reversals. On the four-occurrence product images, the cost of repairing this whole rectangle agrees up to a constant with a vertex problem in which at most **one** party is restricted. The restricted side and its exact domain are read off from the producer. Intersecting arbitrarily many named implication reversals instead gives the charged component predicted in [the earlier comparison](https://github.com/amcnamara/research-complexity/blob/fea6719dbb518d8514d75927038c981e0fb3582b/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-component/local.md). The proof below uses a different projection and charges failures before the vertex search.

## Model and claim

Use the [four-occurrence family](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md#preserving-the-exact-width-with-four-occurrences) on the simple cubic graph $H$ with singleton charge at $o$. Four copies of each raw edge take two original occurrences apiece. Around their directed cycle each link from $u$ to $v$ has a private switch $t$, four other private variables and the seven [clauses in this table](https://github.com/amcnamara/research-complexity/blob/49e26727852b91546d7e0fa377a0637a2fa91513/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-reversals/threshold.md#promise-and-labels). All grouped triples and padding are retained. Every variable is the product of two private bits. A positive port is Alice's local test for the falsifying pattern. A negative port complements Bob's test. Required ones are tested on both sides and each required zero on its specified side. The output may be **any** failed clause occurrence. On encoded words require a forward coordinate, equal to one on the positive and zero on the negative.

Write $I$ for the implication coordinates. The implication $`\neg u\lor v\lor\neg t`$ has two ports. Call a port type $A$ if Alice tests only $u,t$ for ones and Bob also tests $v$ for zero. Type $B$ interchanges the tests. On a clean assignment each player duplicates one private bit per raw edge to all four copies and puts all other bits at one. For private edge vectors $a,b$, the encoded restrictions to $I$, in type order and repeated at each corresponding link, are

```math
L(a)=(a,0),\qquad R(b)=(1,\neg b).
```

Allow a down-set $X$ of positive implication words and an up-set $Y$ of negative implication words, independently. Retain **all** inputs whose respective words belong. Assume nonempty sides. Define $s$ as the least physical binary rectangle DAG size for finding a defective vertex of $H$ on the following private product, with edge values $`a_e b_e`$.

```math
\{a:L(a)\in X\}\times\{b:R(b)\in Y\}.
```

Both private families are down-sets containing zero. Write $S$ for the corresponding minimum for the full four-occurrence task. The result holds for either the private clause task or the forward-coordinate task on raw images or their order closures with the same side tests.

```math
s\le S\le922s.\qquad (1)
```

All answers are exact. Rectangles have one full root and two covering children per internal node. Enlargement, overlap and multiple parents are unrestricted. Count every physical node including sinks once. There is no bill for describing a rectangle, and no transcript or randomness is supplied.

* For a nonconstant increasing producer $h$ on implication ports, take $`X=\{h=0\}`$ and $`Y=\{h=1\}`$. Its negation disagrees in the forward direction on exactly this product. Since $`L(a)\le (1,0)\le R(b)`$, the value of $h$ at the middle word decides the unrestricted side. At one Bob is free. At zero Alice is free. This statement concerns the entire gate rectangle, even if a particular history reveals more information. A constant producer has empty reverse product.
* For **any list** of implication reversals take $X$ to require zero at its entries and $Y$ to require one there. Each type $A$ entry forces the clean Alice bit of its edge to zero, each type $B$ entry the clean Bob bit. Both orientations, repetitions and empty lists are allowed. Let $D$ be the set of named raw edges and $C$ the component of $o$ after deleting $D$. Then $s=P(C)$, the full product vertex cost there. Indeed, one can use just the surviving edges of $C$, since deleted edges have product zero. Conversely embed that full problem by extending both inputs by zeros. All vertices outside $C$ pass. These are separate local maps and the answer at every nonempty pulled-back sink is fixed. In particular all lists are feasible. For $n$ vertices, paths from $o$ realize each vertex of $C$ as the unique defect, so $`2n-1\le P(C)`$. This proves the earlier $1024$ comparison, including isolation, without relying on the earlier upper construction.

## Proof of (1)

**Lower bound.** Use the clean duplication map. Every helper, implication, grouped and padding clause holds. Any failed occurrence is original and names a defective vertex. A forward coordinate gives such an occurrence. Pull back all rectangles by the two maps, preserving covers and every physical merge. Prune empty rectangles and bypass a single sufficient child. This proves the lower inequality.

**Fold the arbitrary private inputs.** On each edge take, separately for each party, the AND of its four copy bits and its four switch bits. Write these folds as $a,b$. At a type $A$ port the clean positive bit $`a_e`$ is bounded by the actual positive test. At type $B$ the clean positive bit is zero. The corresponding inequality on negative words is reversed, since the negative encoding complements Bob's tests. Thus $`L(a)\in X`$ and $`R(b)\in Y`$ on every allowed pair. Pull the optimum vertex DAG back by the folds. Its vertex label concerns the folded products. It remains to find a genuine failed occurrence.

### Switches, including simultaneous failures

Let $`\ell`$ be the number of physical sinks of that DAG. At most $3\ell$ distinct edges touch any reported vertex. Prepend a chain testing the four switches of each of these edges, **once per link**. No other switch needs testing. A product test first splits on Alice's bit, then on Bob's bit if Alice's is one. Success at one continues the chain. A zero exit fixes one private zero. All passing conditions form a rectangle. Intersect the pulled-back vertex DAG with it. The folds on untested edges still include their switches.

On a zero exit use the [mixed-row construction](https://github.com/amcnamara/research-complexity/blob/d7f642e622f39b5b0069870e66014aeec4c111f7/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-reversals/sizes.md#the-mixed-row), keeping the promise and just the private zero of $t$. Query products in the following order. The letters denote the exact clauses in the linked table.

| Product conditions | Next step |
|---|---|
| $b=1$ in this helper | Query $a$, return $P$ at zero and go to the shared test at one. |
| $b=0,c=1$ | Query $a$, return $Q$ at zero and go to the shared test at one. |
| $b=c=0$ | Query $d$, return $R$ at one and $S$ at zero. |
| Shared test with $a=1$ | Query $d$, return $T$ at one and $U$ at zero. |

Here $a,b,c,d$ are local helper variables. Retain the zero orientation of every tested product used by a label. Each of the two graphs for a private zero of $t$ has 22 internal vertices and 21 leaves. Between them identify the four $Q$, four $R$ and eight $S$ leaves in matching orientations. Each identified leaf can take the entire rectangle defined by its forward port within the promise. These three labels do not mention $t$. In particular the two incoming cases may be crossed even if the resulting pair has $t=1$. The clause still fails. No such identification is assumed for $P,T,U$. Including the switch test, the cost per link is

```math
2+2\cdot43-(4+4+8)=72.
```

A reversed link does **not** guarantee a zero source. Both players may have all copies one, the party without the zero test may have its switch bit zero, and the other party misses the required zero of the target. The chain handles this case even if arbitrarily many other clauses fail.

### From a folded star to an occurrence

At each vertex sink query its three folded products, using at most $`2(1+3+9)=26`$ internal nodes. Only wrong words occur. A word with $j$ zeros gives at most $`2^j`$ outcomes. Summing yields at most 14 outcomes for charge one and 13 for charge zero. On each outcome check the three copies used by **that word's copied occurrence**. A required one is automatic. Test each required zero until a mismatch. If all match, return the occurrence with the tested zero sides. This uses at most 14 more internal nodes and eight successful leaves per outcome, hence at most $`26+14\cdot22=334`$ nodes per original sink apart from mismatch exits.

A mismatch starts at a copy equal to one with an **oriented** zero fold. Keep the promise, the passed switches, the starting one and that private zero fold. These conditions define a rectangle. Some other copy is zero, so query up to three successive copies clockwise, stopping at the first zero. Its incoming implication fails, with the preceding product and switch both one and the zero orientation known. This uses at most $`3(2+2)=12`$ nodes per starting copy **and side**. There are just two wrong words at that vertex requiring zero on a specified edge. Thus at most two starting copies times two sides suffice per incidence, regardless of how the occurrences were paired. This prevents an invalid merge of two product-zero orientations.

### Physical count

In a minimal reachable DAG either $s=1$ or $`s\ge3`$. Otherwise two vertices would allow bypassing the root. With two outgoing edges per internal vertex, $`2\ell\le s+1`$. For $`s\ge3`$ the bound is

```math
S\le s-\ell+\big(3\cdot4\cdot72+334+3\cdot2\cdot2\cdot12\big)\ell
=s-\ell+1342\ell\le922s.
```

When $s=1$, the all-zero pair requires the label $o$. For each incident edge, at least one private family forbids its singleton. Otherwise downward closure permits the singleton on both sides, making $o$ correct. Pick one such side per edge. Each folded zero then has a fixed orientation, the wrong word is $000$, and one starting copy per edge suffices. The bound is $`3(4\cdot72+12)+22=922`$.

This construction touches no other switches. Grouped or padding failures may coexist with any exit. Every exit already has its own legal label. Overlaps at higher nodes cannot invalidate a label checked on its entire rectangle.

### Images and order closures

At any nonempty rectangle with a common failed occurrence, both sides supply all its required ones. At every required zero some side is identically zero, since otherwise a cross pair gives two ones. Choose those orientations once at the sink. This gives a common forward coordinate.

For an allowed positive word in the upward closure, choose one raw preimage below it. For an allowed negative word in the downward closure, choose one raw preimage above it. Both choices are local, and the down-set and up-set hypotheses keep them in the allowed domain. Pull back the private DAG with its fixed forward labels. Each such label remains forward on the actual words. The reverse inequality used raw words directly. The argument does not require inverting either encoding by gates.

## Circuit use and two parents

Cut a one-NOT separator at the NOT output and let $g$ count its remaining reachable binary gates above that cut, including shared side computations. Use one rectangle per physical gate or input where the value on the positive side is one and on the negative side zero. OR and AND give binary covers by the positive and negative side respectively. A reachable cut terminal has the full reverse rectangle of its producer. Replace that **one** terminal by one fresh repair graph. Every incoming edge is redirected to its root. If the old graph had $b$ vertices and the repair has $S$, the new count is $`b-1+S\le2g+S`$. With no cut terminal the cost is at most $`2g+1`$. The original total circuit must separately pay the producer and NOT, counting shared gates once. A smaller product inside that rectangle containing every pair required by the incoming covers would also suffice. A lower bound for the full rectangle need not hold for that smaller product.

Here is a way to make the whole product unavoidable **in the gate traversal of a particular circuit**. Let $f$ be any increasing separator, let $p,q$ be increasing with $`p\lor q=1`$ on positives, and take a common gate $`z=\neg h`$. Use

```math
(f\land h)\lor\big(((f\land p)\lor h)\land z\big)
\lor\big(((f\land q)\lor h)\land z\big).
```

The output is correct on the promise by setting $h$ to zero or one. Above the four signals this uses nine binary gates and one NOT. For a reversed pair the first term is zero on Alice, and each available parent of $z$ has its other child one on both sides. A traversal must reach $z$. With the helper labels above, take $p$ to be the positive test of $R$ assigning its two zeros to Bob, so $p=d_A$ on raw rows. Take $q$ to be the port of $S$ assigning only the zero of $d$ to Alice, OR the analogue of $p$ on a fresh link. These cover even the upward closure. The two helper $d$ bits are independent of implication signals, so both exclusive cases and the overlap occur at reversed pairs. This costs one further OR. The construction pays for $f$ in full. It demonstrates actual reachability and sharing, without producing a cheap separator.

## Same support, different repair costs

In the cubic graph take one type $A$ port $`z_e`$ per distinct edge on a simple two-edge path from $o$. Use precisely these coordinates for both producers

```math
h_{\rm path}=\bigvee_{(e,j)}(z_e\land z_j),
\qquad h_{\rm all}=\bigwedge_e z_e ,
```

where the OR runs over all six paths in order from $o$. These cost at most 11 and 8 binary gates respectively. Each displayed coordinate matters to its producer. Both producers have **no common reversed input coordinate** on their respective full reverse products. Any singleton of the support is allowed on a clean row, and all those coordinates are one on a clean column. Other coordinates can be raised on the positive side of the closure without changing either producer.

For the first producer the clean row has no two-edge path enabled from $o$. Test the three incident products in order. At the first one, its far endpoint has every other incident Alice bit zero, so that endpoint is defective. At three zeros return $o$. There are at most 14 internal vertices, eight all-zero leaves and three one exits shared by ending edge. Thus $`s\le25`$ and $`S\le23050`$ unconditionally.

For the second producer the clean domain includes the entire product with any one chosen support edge set to zero. Hence $s$ is at least the vertex cost after deleting that edge. On the [eight-port family and singleton charge](https://github.com/amcnamara/research-complexity/blob/d665c663fbb7d70e0d6fa2c5ed9d319e316110c4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-check-product/review.md), this gives $`\log_2 S=\Omega(|V(H)|)`$ for sufficiently large sides **conditional** on the cited spectrum, layout and McGuire degree and lifting inputs. The same premise makes every single named implication reversal expensive here. No lifting input is needed to compare the games. Replacing an actual producer by one named reverse port can therefore lose the entire distinction.

In fact the full **closed product** does not admit a shortcut from either of these producers alone. On clean images raise all positive implication ports to the common middle word $(1,0)$ and lower all negative ones to it. These are legal closed images, every implication-only producer is constant on the new words and all forward outputs still name original defects. Consequently the full product lower bound applies to a separator with this type of NOT, by freezing it and taking the gate rectangles. The unrestricted two-address vertex ports have no copy links or such general middle word.

## Coverage

[Fold.lean](Fold.lean) checks both private maps, the pivot, the list constraint, the abstract four-cycle descent and the price arithmetic in Lean 4.19.0. Axioms reported are at most `propext`, `Classical.choice` and `Quot.sound`. It does not formalize the DAG assembly, the graph family or the external lower bound.

[replay.py](replay.py) constructs the 72-vertex switch graph with an extra continuation, verifies binary covers and every full leaf on all 1,024 private pairs, and checks all 16 joint leaves. It tests both sides of the fold on all 256 copy and switch strings, every one of the 256 lists without repetitions at one edge, and the 252 possible mismatches with passing switches. It also checks the cost accounting, both producers on $`K_4`$ and the two-parent truth table. These are author checks. There is no independent verdict on (1).

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-reverse
python3 -B -Werror "$d/replay.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Fold.lean")
node graph/github_math.cjs "$d/comparison.md"
```

The rooted binary model follows [Garg, Göös, Kamath and Sokolov, Theory of Computing 2020, §2](https://theoryofcomputing.org/articles/v016a013/v016a013.pdf#page=3). The six local clauses come from [Berman, Karpinski and Scott, 2003, §2.1](https://theory.cs.uni-bonn.de/ftp/reports/cs-reports/2003/85249-CS.pdf#page=3). The component comparison and 43-node construction are prior project results linked above. The extension to arbitrary monotone restrictions of the implication coordinates, its proof by folding and the two producer examples are deductions here. Priority remains open.
