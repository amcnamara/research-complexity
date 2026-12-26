# A signed extension that survives averaging over labels

We construct the block measure used in the peak estimate. Its large entries are allowed to cancel before bounding the size of each column. The two operations below are important. A short list of positively answered edge queries selects the rows on which to use a transitive law. Averaging the remaining labels acts on the gap polynomial by a symmetric multilinear form.

Fix $k\ge2$ and use

```math
R=\lceil\sqrt{k}\rceil,\qquad
K=k+\lfloor k/R\rfloor,\qquad
d=K+\lceil\log_2(2K+1)\rceil,\qquad m=2^d .
```

Take the arrays from [the gap lemma](gaps.md) at `ffb7bca10aa3c29627448797b188afc22fe01e07`. In particular $`b_K-1\ge 2K`$. Use fixed orders of the labels and of unordered pairs on the ambient universe. All restrictions inherit these orders.

## Block statement

For each $m$-set $B$ we give a signed mass-one measure $`\mu_B`$ on tournaments on $B$.

1. Every refinement of a source or directed triangle whose specified graph has a vertex cover of size at most $k$ has mass zero.
2. Every subcube has absolute mass at most $`m^{6m}`$.
3. Fix a distinguished set $D$ of size $a\le m$. Sample $m-a$ distinct further labels uniformly without replacement from a disjoint pool of size $`N\ge m^2`$, obtaining $B$ together with $D$. Fix **any** comparison requirements among $D$. For each pool label $x$ prescribe an admission factor $c(x)\in[0,1]$ and a subset $D(x)\subseteq D$. If selected, require all members of $D(x)$ to beat $x$. There are no requirements between pool labels. Write $`W_B`$ for all the fixed comparisons thus obtained. Then, with

```math
A_k=4(m+1)6^K(K!)^2 [2(K+1)]^{2k(1+R)},
```

we have

```math
\left|\mathbb E_B\left[\mu_B(W_B)
          \prod_{x\in B\setminus D}c(x)\right]\right|
\le A_k [2(K+1)]^a .
\qquad (1)
```

In particular $`\log_2 A_k=O(k^{3/2}\log k)=o(k^2)`$. The direction of the pool comparisons in (1) matters. Incoming comparisons will force selection in the placement proof.

## The signed row laws

For $A\subseteq B$, $`t=|A|\le K`$, weight each permutation by $`w_t(\pi(A))/m!`$ using its sorted ranks of $A$. Read comparisons in this order and denote the resulting signed law by $`\lambda_A`$. It has no source in $A$ on its support. The following is the common-observation argument of [the earlier construction](../ge-order-growth/growth.md) at `121e1d8c9e3aa4d51ec03bffa0349758e22ef145`, included to specify exactly which moments are needed.

If $A,A'$ both cover an edge set $F$, the laws agree on $F$. Put $C=A\cap A'$ and $H=A\cup A'$. Every edge in $F$ meets $C$ or has both ends in $H$. Remove the labels of $A\setminus C$ one at a time. For a deletion of $v$, fix the ranks of the still marked labels, the gap of each other label, and the relative order within each gap of all members of $H$ there. These data fix $F$ even after earlier deletions. If $v$ has gap $[l,u]$ with $i$ specified labels before it and $j$ after it there, the number of permutations in this group with rank $x$ of $v$ is a constant times

```math
\binom{x-l}{i}\binom{u-x}{j}.
```

Choose the slots in their fixed order, then permute the other labels freely within their gaps. The degree is at most $2K$. Equation (1) of the gap lemma shows equality of the group masses across this deletion. Both sets reduce to $C$. Comparing with the empty set on the empty observation gives mass one.

## Choosing rows in the character expansion

Give each edge an orientation sign in $`\{-1,1\}`$. For a set $F$ of unordered pairs let $`\chi_F`$ be the product of those signs. To define its coefficient, the following deterministic procedure reads membership bits of $F$. Never query the same edge twice. Positive means that the queried pair belongs to $F$, without regard to its orientation.

1. Scan all pairs in the fixed order, querying a pair only when both endpoints are still unmatched. Match its endpoints on a positive answer. Reject if there are more than $k$ matched pairs. Let $H$ be the matched endpoints. Every remaining unqueried edge meets $H$.
2. Start $Z=H$. Process $h\in H$ in label order. In pair order query the as yet unread edges from $h$ to labels outside the current $Z$, adding the other endpoint to $Z$ on each positive answer. Stop this scan for $h$ after $R$ such additions, calling $h$ saturated, or when exhausted. Thus the lists of added neighbors of different vertices are disjoint.
3. Query all remaining pairs within $Z$. If the graph of **all positive answers** has no vertex cover of size at most $k$ in $Z$, reject. Otherwise take a deterministically chosen such cover, using only the order on $Z$ to break ties. Adjoin all saturated vertices of $H$ to give $A$.

All positives are within $Z$ and $`|Z|\le 2k(1+R)`$. Each saturated vertex omitted by the chosen cover charges $R$ distinct neighbors to it. Hence $`|A|\le K`$. The only remaining unqueried edges go from saturated vertices to labels outside $Z$. Thus $A$ covers both positives and every possible unread positive. If $F$ has a cover of size at most $k$, the procedure cannot reject, since a matching lower bounds cover size and the restricted positive graph has a cover in $Z$ of size at most $k$.

Use $`a_F=0`$ on rejection and $`a_F=\lambda_A(\chi_F)`$ on acceptance. Define

```math
\mu_B(X)=2^{-\binom m2}\sum_F a_F\chi_F(X).
```

Uniform sign orthogonality gives exactly these moments. For every edge set covered by at most $k$ rows all its subsets are accepted and have the moments of the same law on those covering rows by common-observation agreement. Thus all events on those rows have that law. A source star covered by $k$ or fewer rows must have its center among them because $m-1\gt k$. Transitivity excludes directed triangles. This proves property 1 and the empty coefficient is one. Every coefficient has magnitude at most $`m^{6m}`$ by the individual estimate of the gap lemma. A conjunction expands with character coefficient absolute sum one, giving property 2.

## A bound for products of gap factors

Fix $`t=|A|`$ and an order of $A$. Suppose each of the $p=m-t$ remaining labels contributes one factor depending on its gap, with vector $`f=(f_0,\ldots,f_t)`$. For constant factors involving only the marked labels we can work separately. Let $`\mathcal P_t`$ be the symmetric $p$-linear form with diagonal polynomial $`P_t`$. Concretely, for each monomial of $`P_t`$ distribute its $p$ factors uniformly over the $p$ labeled arguments, then multiply the corresponding entries and average. The contribution for this marked order, summed with the permutation weights, is

```math
\frac{p!}{m!}\mathcal P_t(f^{(1)},\ldots,f^{(p)}).
```

Indeed for each gap vector the unmarked labels fill its slots in all $p!$ orders. In the difference basis the same form is $`\mathcal Q_t`$ applied to the vectors $`\Delta f=(f_0,f_1-f_0,\ldots,f_t-f_{t-1})`$. This follows by multilinearity and the change of variables in the gap lemma, or by equating coefficients on the diagonal after introducing one scalar per argument.

Suppose $h$ vectors have entries in $[-1,1]$ and the other $p-h$ are coordinatewise nondecreasing in the gap, with entries in $[0,1]$. For these latter vectors $`f^{(i)}`$, the differences are nonnegative with sum $`f^{(i)}_t`$. Suppose the latter vectors are independent, identically distributed, possibly with some zero factors, and $`\mathbb E f^{(i)}_t\le \rho`$. Take their expectation first, independently of the fixed $h$ vectors. We claim

```math
\left|\mathbb E\mathcal P_t\right|
\le (p+1) C_t [2(t+1)]^h \rho^{p-h}.
\qquad (2)
```

Use the convention $`0^0=1`$. Bound symmetric multilinear coefficients by those of $`Q_t^\#`$, taking entrywise absolute values of the arguments. Each special difference vector is bounded by twice the all-ones vector, or $2(t+1)$ times the uniform probability vector $u$. The ordinary mean difference vector is at most $\rho v$ for some probability vector $v$. Evaluate $`Q_t^\#`$ at $(h/p)u+(1-h/p)v$. The nonnegative term with exactly $h$ arguments $u$ has multiplier

```math
\binom ph (h/p)^h (1-h/p)^{p-h}\ge 1/(p+1).
```

Indeed $h$ is a mode by the ratio of consecutive binomial probabilities, including both point mass cases. The simplex bound proves (2). Here $p\gt0$ since $K\lt m$.

## Summing the records of positive queries

For fixed $B$, expand the indicator of $`W_B`$ in signs. Equivalently flip a fair inclusion coin for every specified edge, with all unspecified edges absent from $F$. A specified sign is denoted $`\sigma_e`$. The desired mass is

```math
\mathbb E_F\left[a_F\prod_{e\in F}\sigma_e\right].
```

Run the procedure while revealing only the coins it queries. Fix a possible record of the positive queries in each stage. This determines the entire run on a specified domain by answering all other queries negatively. On acceptance, $A$ does not depend on the unread coins. Each unread specified edge contributes, on summing its coin, the factor $`(1+\sigma_e\chi_{\{e\}})/2`$, the exact indicator of its orientation. Each queried positive contributes $`\sigma_e\chi_{\{e\}}`$, in addition to the probability of its answer. The expression remaining under $`\lambda_A`$ therefore consists of sign factors on $Z$ and a conjunction of unread comparisons. Rejection contributes zero.

There is a sampling issue. Taking absolute values separately for each block would lose the control in (2). To keep the records normalized while averaging, first draw the $m-a$ additional labels in ordered slots independently and uniformly from the pool. Let $J$ be the event of distinct draws. We must sum the expression with the factor $`1_J`$ and divide by $\Pr(J)\ge1/2$, the latter by a union bound since $`N\ge m^2`$.

For counting probabilities even when labels repeat, treat repeated labels as distinct copies with the same requirements to $D$. Resolve ties in label and pair orders by slot indices, keeping all comparisons of different underlying keys unchanged. There are no required edges between pool slots. This defines a probability experiment for the inclusion coins and query procedure on every draw. No tournament law on repeated labels is needed.

Group by accepted records, specifying also the slots and labels of $Z\setminus D$. Keep only records where these specified labels are distinct. Require that none of the remaining slots uses these labels. This restriction is automatic under $J$. Put $E=D\cup Z$, $`h=|E\setminus A|`$ and $`p=m-|A|`$. There are $p-h$ remaining ordinary slots. For this group the following facts hold.

* All decisions about the queries inside $E$ are fixed. In the first scan, the matching positives determine when each endpoint becomes matched. In the second, the positives determine when a new neighbor joins $Z$ and when a scan stops. The third scan and the choice of cover are entirely internal to $Z$.
* An ordinary slot with label $x$ must return zero on every edge to it that is queried. The list of such **specified** edges depends only on $x$ and the record. In the first scan compare its incident edge priorities to the matching times of their other endpoints, using infinity for unmatched endpoints. In the second scan compare to the last positive of a saturated scan, or scan to exhaustion. There are no ordinary-to-ordinary coins. Extra negative replies cannot change any of these stopping positions. Formally, replaying the scans with exactly the recorded positives yields these queries, and conversely those replies suffice to replay the record. Ties between ordinary copies have no effect since neither copy participates in a positive. Comparisons against positive edges have no ties because their pool labels were reserved.
* Let $g(x)$ be zero for a reserved label and $`2^{-j(x)}`$ otherwise, where $j(x)$ is the number of these queried specified edges. Let $`c_0`$ be the probability of the prescribed draws in $Z\setminus D$ and all internal queried coin answers, excluding admission factors. An impossible record has zero contribution. With $`\rho=\mathbb E_x g(x)`$ for a uniform pool label, the probability of the record with the reservation, **allowing ordinary repeats**, is exactly $`c_0\rho^{p-h}`$. These events are disjoint over records since the actual positive replies determine $Z$ and its occupied slots. Their probabilities sum to at most one.

Now take a marked order. For an ordinary label $x$ the vector of gap factors is $g(x)c(x)$ times the indicator that all its required **unread** predecessors are earlier than its gap. Each such predecessor is in $A$ since $A$ covers unread edges and $x$ is outside $Z$. This is a nondecreasing vector with last entry at most $g(x)$. A special label in $E\setminus A$ has a vector with entries in $[-1,1]$, incorporating any incident queried signs, unread requirements and admission factor. No sign or unread factor joins two unmarked vertices. Factors internal to $A$ are bounded by one for the marked order.

At this point $`1_J`$ still restricts the ordinary draws. Expand the multilinear form **in the difference coordinates before dropping that restriction**. For each monomial and assignment of arguments, take absolute values. Ordinary differences are nonnegative. The restriction on ordinary repeats can now be dropped to upper bound each term, leaving exactly the independent means used in (2). The reserved labels retain $g=0$. Thus (2) still bounds the restricted sum, including when $\rho=0$ or there are no ordinary slots. This one-sided comparison uses absolute values in the difference basis. The original signed experiment retains its distinct draws.

Multiplying by $`c_0`$, summing over $t!$ orders of $A$ and including the factor $p!/m!$ bounds the group's contribution by

```math
c_0\rho^{p-h}\,(p+1)\frac{C_t}{\binom mt}[2(t+1)]^h.
```

Here $`C_t/\binom mt\le 2\cdot 6^t(t!)^2`$, since $`m^t/(m)_t\le2`$ by the collision bound for $t\le K$ draws, with $`(m)_t`$ the falling factorial. Also $h\le a+2k(1+R)$. Sum the disjoint record probabilities, use $t\le K$ and divide by $\Pr(J)$. This proves (1). In particular no factor counting the possible lists of successful queries enters the estimate.
