# Every doubling can be worse than a redesign by an unbounded power

Use the same polynomial graphs and the same $n$ raw labels as [the first price example](https://github.com/amcnamara/research-complexity/blob/20c8b8c31391c140f11218f76923f470543a7e47/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/transfer.md#a-concrete-unconditional-family). We select splits with room for a quantitative comparison. The inputs of a selected split stay fixed for **all** producers, covers and decisions.

For an increasing bit $f$ on all inputs write $`H=[|x|\ge p]`$, $`L=f\lor H`$, $`U=f\land H`$. Let $s$ pay for the three supplied positive circuits and $`U\lor(L\land\neg H)`$. Count binary AND and OR and unary NOT once per physical gate including all ancestors. Constants, wires, inputs, depth and fan-out are free. A positive producer computes $L$ exactly. A proof takes one OR edge and both ordered AND edges, independently at repeated occurrences. One has empty support, zero has no proof. A proof is enabled when all its distinct raw labels are present. A common rule $K$ depends only on this support. Write $`J_K`$ for existence of an enabled accepted proof. Require $`U\lor J_K=f`$.

At every physical node, including each leaf, cover the accepting entries of its matrix of subproofs against complete proof contexts with one hole there, pooling all occurrences. Use arbitrary all-one rectangles and sum the minimum cover counts to obtain $R$. Let $`C_{\mathrm{low}}`$ minimize $`b+R`$ for a producer of $b$ binary gates, imposing the further condition that **no support of weight at least** $p$ may be accepted. The earlier price $C$ omits this last condition. The default rule accepts exactly the proofs below $p$. It is always admissible since a produced support below $p$ satisfies $f$.

## An upper bound on the optimized low price

For any family of excluded sets $`\mathcal Y`$ with intersections of distinct members smaller than $d$, call a set *clear* if no member contains it. Consider a clip

```math
 f(x)=[|x|\gt b']\lor([|x|\ge a]\land[x\text{ clear}]),
 \qquad d\le a\lt p\le b'\le n .
```

Every clear set of size at least $d$ has a clear subset of size at most $`d+1`$. Take any $d$ labels. If they fit, there is a unique containing member, and adding any one label outside it suffices.

For each clear $T$ of size $d$ or $`d+1`$ below $p$, produce the term

```math
 \left(\bigwedge_{i\in T}x_i\right)
 \land\left[\sum_{i\notin T}x_i\ge\max(0,a-|T|)\right].
```

Use the prefix threshold recurrence selecting distinct labels, with a constant one at requirement zero. Each proof uses exactly $`\max(a,|T|)\lt p`$ labels. OR these terms to obtain $J$. Every required low positive enables one and every proof has a true support. Use $`J\lor H`$ as producer of $L$, keeping the two arms internally separate. Under the default rule every proof of $J$ is accepted and every proof of $H$ rejected. Each internal arm matrix is constant, the root has a single context and a shared leaf has at most one row. Thus at most one rectangle per physical node is enough. With $`D=\binom nd+\binom n{d+1}`$ this proves

```math
 C_{\mathrm{low}}\le O(np(1+D)),\qquad S_0(f)\le s+O(np(1+D)). \qquad (1)
```

The same certificate construction gives $`S_0(f)\le O(n^2(1+D))`$ without using the source. Include both sizes even if above the split and OR the threshold above $`b'`$. These bounds apply also to the affine family in [the prior strengthening](https://github.com/amcnamara/research-complexity/blob/20c8b8c31391c140f11218f76923f470543a7e47/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/spread.md). They can exceed the source price by a large factor.

## A lower bound uniform over two complete invocations

A minimal true input $M$ below $p$ is a minimum of $L$ in the inclusion order. Every enabled proof there has support exactly $M$, and the rule must accept **all** such proofs. Suppose a producer has a physical node such that for each member of a family of these minima we can choose a proof with the entire $M$ both inside the hole and outside. This holds for an AND of **any two** exact producers of $L$, including one wire used twice. Other wiring is allowed if the displayed cuts still exist.

Let the chosen sets have common weight $a$, and put $`t=p-1-a`$. Two chosen cells in one accepting rectangle require

```math
 |M\cup M'|\le a+t,\qquad |M'\setminus M|\le t .
```

This uses the new rejection requirement even when the union is a true input covered by $U$. From a fixed cell, every other one in its rectangle comes from deleting and adding the same number of labels, at most $t$. A sharper count for the full family below uses just containment of an $`(a-t)`$-subset of the fixed cell.

In the polynomial example, fix two different labels at one field point. Take every set of size $a$ containing this pair. Each is clear and a minimum, so there are $`\binom{n-2}{a-2}`$ chosen cells. When $`0\le t\le a/2`$, a uniformly random such set matches at least $`a-t`$ labels of a fixed one with probability at most

```math
 2^a\left(\frac{a-2}{n-2}\right)^{a-t-2}.
```

Indeed union bound over the required subsets of the fixed cell and use sampling without replacement on at least $`a-t-2`$ additional labels. With $`n=qM_0`$ on $`M_0`$ field points and $`a\le M_0`$, **every** admissible rule on this class of producers therefore has

```math
 R\ge 2^{-a} q^{a-t-2}=q^{\Omega(a)}
 \quad\text{as }a,q\to\infty. \qquad (2)
```

The bound holds regardless of the number of gates in either invocation. Deleting or changing the invocation can remove the hypothesis. The earlier default identity at $`p-1`$ alone does not handle positive slack or optional supports.

## Selecting hard parents with controlled slack

The following selection ensures this is a genuine loss relative to the optimized price on hard decisions. For large primes $q$ take [the earlier parameters](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/construction.md#model-and-parameters)

```math
 r=\lfloor q^{1/5}\rfloor,\quad h=200r,\quad d=(2h+1)r,\quad
 M_0=2d\lfloor q/(2d)\rfloor,\quad n=qM_0 .
```

The excluded sets are all graphs of polynomials of degree below $d$ on the $`M_0`$ points. In particular the separation property follows from the root bound. Start the hierarchy at $`a_0=\lceil q^{7/16}\rceil`$, ending at $`M_0`$. Its root still has positive complexity greater than $`q^{r/40}`$.

Here is the required change to [the marker lower bound](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/separator.md). Use $`a_0`$ groups of $`l=\lfloor M_0/a_0\rfloor`$ points, discarding leftover points only from the positive tests. Restrict the circuit by setting their labels to zero. Positive tests choose one point and one value per group, independently and uniformly. The first $d$ values determine a graph, so the root accepts with probability $`1-q^{d-a_0}`$. Every negative test is a graph restricted to the retained points and is still rejected.

The [conditional moment estimate](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/moment.md) needs distinct groups outside a core and at most $`(2h+1)r=d`$ points in any one product. It places no upper bound of $`2d`$ on the number of available groups. The closure count and errors on the negative tests use at most $`q^2`$ labels and exactly the same evaluation law. On positive tests the gate loss bound with $`\lambda=q^{3/2}`$ becomes

```math
 2^r\left(\frac{\lambda}{lq}\right)^r
 \le (8a_0/\sqrt q)^r\le q^{-r/20}
```

eventually, since $`l\ge q/(4a_0)`$ and $`7/16-1/2=-1/16`$. The same gate union bound gives acceptance at most $`2q^{-r/40}`$ at size $`q^{r/40}`$, a contradiction.

Split the interval starting at $a$ by taking a left piece of length $`\lfloor a/2\rfloor`$ or the entire remaining interval if shorter or equal. Continue on the right remainder and bisect each piece to singletons. Every actual split has $`p-a\le a/2`$. The starts on the right chain grow by a factor at least $`3/2-1/a_0`$. Counting those splits and then the balanced splits inside a piece gives height at most

```math
 \left(\frac{9/16}{\log_2(3/2)}+1+o(1)\right)\log_2 q
 \le 2\log_2 q .
```

Every singleton has a polynomial positive circuit by [the ordinary interpolation and weight rails](https://github.com/amcnamara/research-complexity/blob/20c8b8c31391c140f11218f76923f470543a7e47/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/transfer.md#a-concrete-unconditional-family). Floor all costs at $`K_0=2^{\lceil\log_2(n+2)\rceil^4}`$. Follow the more expensive floored child from the root to a singleton. The ratios of parent log size to larger child log size telescope, so one such ratio is at least

```math
 \left(\frac{(r/40)\log_2 q}{\log_2 K_0}\right)^{1/(2\log_2 q)}
 \ge 2^{1/10-o(1)} .
```

Let $k$ be that larger child price including the floor. For this parent the two children are $L,U$ and the parent exceeds the floor. Supply minimum children and a positive threshold. By [the old witness](https://github.com/amcnamara/research-complexity/blob/20c8b8c31391c140f11218f76923f470543a7e47/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-clip-misses/transfer.md#a-general-condition-on-the-false-inputs) and the level comparison,

```math
 n=k^{o(1)},\quad s+C+1\le k^{1+o(1)},\quad
 S_0(f)\ge k^{2^{1/10}-o(1)} . \qquad (3)
```

All of $`s,C_{\mathrm{low}},S_0(f)`$ are at most $`q^{O(d)}`$ by (1) and its direct decision variant applied also to the children. But $`a\ge a_0`$ and $`a_0/d\to\infty`$. Thus **every** producer satisfying the double invocation hypothesis needs more rectangles under the low rule constraint than every fixed power of $`n+s+C_{\mathrm{low}}+S_0(f)`$ eventually. All these comparisons hold on the same inputs and threshold. The proof is nonuniform and changes only the choice of intervals and positive tests for the existing polynomial graph family.

In particular an optimum for $`C_{\mathrm{low}}`$ escapes that hypothesis. Neither (2) nor the earlier cheap witness bounds $`C_{\mathrm{low}}`$ from below by a power of $k$. The question compares the decision to $`s+C_{\mathrm{low}}+1`$, where (3) alone prices only $`s+C+1`$.
