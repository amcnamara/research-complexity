# A saturated majority can admit one-sided changes

**SYNTH · cost and merge.** In the [two-pass argument](https://github.com/amcnamara/research-complexity/blob/ab8f267c84d8c46ecd346661878a7f9a7fd8f512/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-two-pass/two-pass.md#why-use-the-exact-threshold) MERGE uses a positive table of minimum paid cost $s$ ignoring one coordinate. Restriction to the untouched half recovers cost $s$. A proposed replacement uses address bits $`a,b`$ with the varying data copied at $`01`$ and $`10`$, so that a swap exchanges those two addresses. The problem is to make every nonempty change on first ends $`01`$ negative at an appropriate stage.

Here $`N=2^n`$, $`s=n^2`$, and $C$ is **minimum** size with unit-cost binary AND and OR, unary NOT and constants, free input references, fanout and output designation. Throughout, gates can be shared arbitrarily. The saturation statement below concerns this inner cost. We make no class inference.

## Exact price of the majority selector

For any nonconstant payload $`P(x)`$ and two fresh inputs,

```math
 M(a,b,x)=(a\land b)\lor ((a\lor b)\land P(x)),
 \qquad C(M)=C(P)+4 . \qquad (1)
```

The upper bound is displayed. For the converse, a restriction with nonconstant output permits constant propagation without paying new gates. Delete constant gates, bypass a binary gate reduced to its other input and discard dead gates. In particular, appending one fresh input by AND or OR to a nonconstant function costs exactly one gate. The neutral fixing gives the original function and removes a reader of the new input.

Suppose $`C(M)\le C(P)+3`$. Each fixing of **either** selector bit leaves the other bit AND or OR $P$. Thus every such fixing can delete at most two gates. In a minimum circuit keep only gates reaching the output.

1. Each bit has exactly one direct reader. Otherwise make its last reader in topological order constant by fixing that bit. A reader cannot be the output, because a forcing setting would make the output constant. Its successor also disappears by propagation, distinct from all the readers. This loses at least three gates including the readers themselves.
2. A sole reader cannot be NOT. Its output becomes constant for either fixing. Choose a successor and the fixing making that successor constant. It too has a successor since the restricted function is nonconstant. Again at least three gates disappear.
3. The two sole readers are distinct. A common reader would factor all dependence on $`a,b`$ through one bit of $`a,b`$, whereas the four cofactors include the three distinct functions zero, $P$ and one.
4. Take the earlier sole reader. Its other input is independent of both selectors. Repeated copies of the same bit would give a redundant gate. At every $x$ the earlier selector is essential for some value of the later one, namely $`\neg P(x)`$. Hence its AND or OR reader must pass it identically at every $x$. Bypass it and contradict minimality.

This proves (1). In particular, calibrating the payload to minimum $`s-4`$ really does put this table at minimum $s$.

## A payload with an exposed nearby value

Use context bits $`u,t,z,x`$ apart from $`a,b`$, with $x$ the remaining $`n-5`$ bits. Choose any nonempty set $A$ of $`O(n)`$ points of $x$ on the protected slice specified below. There is a common path $`D_{j,A}(v,x)`$ with

```math
 D_{j,A}(0,x)=1_A(x),\qquad D_{j,A}(1,x)=J_j(x)
```

such that every $A$ has a stage of minimum cost $`K=s-7`$. The same path of backgrounds $`J_j`$ works for all $A$. We give its construction below. At such a stage write $`D=D_{j,A}`$ and form

```math
 R=D(u\land t,x),\qquad P=R\land(t\lor z).
 \qquad C(R)=K+1,\quad C(P)=K+3 .\qquad (2)
```

Indeed $v$ is essential at this stage. Otherwise the sparse indicator alone would have cost $K$, contradicting the initial size bound. The substitution into $D$ uses one gate with all uses shared. Setting $`t=1`$ recovers $`D(u,x)`$ and deletes at least one gate, proving the price of $R$.

At $`z=1`$ the result is $R$. At $`z=0`$ it is $`t\land D(u,x)`$. Both functions have cost $`K+1`$. The bit $z$ is essential since $A$ is nonempty. Force any direct reader of $z$ to a constant. Its successor disappears too, since the output is nonconstant at either setting. This proves the lower bound for $P$. The displayed circuit attains it with $R$ available at no extra cost inside the witness.

## What leaks at the threshold

Use $M$ from (1) with this $P$. The table has **minimum cost exactly $s$**. At every stage across the family, the only entries depending on $A$ are at $`01`$ and $`10`$ with $`u\land t=0`$, $`t\lor z=1`$ and $`x\in A`$. Both ends there carry the same bit. Take the hidden set to include these possible pairs and the test pairs below. All other entries are common backgrounds.

The supervisor suggested using an internal cofactor in the second arm of the majority. In this family the following witness uses exactly the available budget, even paying for all gates of (2),

```math
 M'=(a\land P)\lor (b\land(a\lor R)).
```

Indeed it adds four gates to the displayed minimum implementation of $P$. Its cofactors in order $`00,01,10,11`$ are $`0,R,P,1`$. It changes **only first ends** at

```math
  a=0,\quad b=1,\quad t=z=0,\quad x\in A,\quad u\in\{0,1\}. \qquad (3)
```

These entries change from zero to one. For a singleton $A$ this is a two-entry edit. The changed table remains positive. The pair of positions in (3) could even be in the same first parity part. No promise about the second reader is needed to contradict the proposed inner rigidity. This example tests additions outside the occupied support, which matter for blindness tests at a comparison table.

A dual example tests deletions from the common background. Dualize **every** signal as $`f^\star(x)=\neg f(\neg x)`$, exchanging AND with OR and zero with one in the entire circuit. Costs are identical by involution, and the roles of $`a,b`$ can be exchanged to restore the original first orientation. At the sites (3) this gives a deletion from one to zero. The change from the empty-support stage at the dual test positions is still zero. The example by itself does not establish a deletion precisely on the varying support.

**Scope.** This family permits hidden sets containing the displayed witnesses, for example a constant-density subcube chosen to include the protected positions. The two test contexts differ in $u$, so (3) alone does not put them in a single address parity class. Nor does this example show that every choice of saturated majority admits a unilateral edit.

## Common backgrounds and exact costs

This is a specialization of [MERGE's common sequence](https://github.com/amcnamara/research-complexity/blob/ab8f267c84d8c46ecd346661878a7f9a7fd8f512/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-two-pass/two-pass.md#a-common-sequence-of-backgrounds) and [the earlier substitution rule](https://github.com/amcnamara/research-complexity/blob/43feca606369c015f639e56d6855897cc1965304/programs/hardness-magnification/sprints/locality-barrier/runs/mag-dec27/tickets/mag-merge-preprocess/cap.md#an-exact-cost-core). Reserve $`y,r`$ and $`h=\lceil(41/20)\log_2 n\rceil`$ further bits $`x_i`$ of $x$. Require $`y=r=0`$ and all reserved $`x_i=1`$ on every eligible point. Start with $`1_A`$ on $`v=0`$ and $y$ on $`v=1`$. This takes $`O(n^2/\log n)`$ gates. For chunks of $`\lfloor\log_2 n\rfloor`$ bits share all prefix conjunctions of literals at cost $`O(n)`$ per chunk. Join one test per chunk for each prescribed point, OR the resulting indicators and pay for the selector. Empty sets need only the zero constant on their slice.

To add any positive conjunction indexed by a middle-layer subset $I$ of the reserved ones, successively substitute at input ports

```math
 y\gets y\lor r,\qquad
 r\gets r\land x_i\quad(i\in I),\qquad
 r\gets r\lor v.
```

Each step costs at most one more gate on a minimum circuit. On $`v=0`$ the first substitution preserves the joint zero condition, the middle ones cannot repair a missing required one and otherwise do nothing, and the last does nothing. Each prescribed point is therefore preserved exactly. On $`v=1`$ each completed term adds that term to a disjunction starting from $y$, independent of $r$ between terms.

Different subfamilies give distinct endpoints by testing on the middle layer at $`y=0`$. Their log count is at least $`2^h/(h+1)`$, which eventually exceeds the $`O(s\log(n+s))`$ bits specifying a size-$s$ circuit by a gate list. Fix an endpoint on $`v=1`$ of cost above $s$ and one ordering of its terms, independently of $A$. Each path has fewer than $`n^3`$ stages. Its starting minimum is $`o(s)`$ and its final minimum is above $s$ by restriction. Since the increase is at most one per step, it hits $K$ exactly. This step needs no monotonicity. The construction also works at any target $`s-O(1)`$.
