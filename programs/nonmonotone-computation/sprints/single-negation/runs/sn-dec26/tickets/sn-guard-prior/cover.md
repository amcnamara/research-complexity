# Moving a switch to majority by correcting its exceptional inputs

Let $`f=A\lor(B\land\neg G)`$ be an increasing bit on the whole cube with positive $`A\le B`$ and positive guard $G$. One shared NOT suffices, and binary gates, the NOT and every gate computing the guard are charged. Let $s$ count the source, so each branch frozen at that NOT costs at most $s-1$. Use $M(u)$ for the worst minimum positive size among such increasing outputs of size at most $u$ with at most one NOT, required to complement the unweighted majority of **all** independent inputs, with ties accepted.

## A sufficient condition

Take any proposed threshold $`T(x)=[\sum_i w_i x_i\ge t]`$ with nonnegative integer weights. A word is live when $`A(x)=0,\ B(x)=1`$. Supply two lists.

* A list of $a$ words $u$ with $G(u)=1$. Each live word with $`G(x)=1,\ T(x)=0`$ must contain at least one $u$.
* A list of $b$ words $v$ with $G(v)=0$. Each live word with $`G(x)=0,\ T(x)=1`$ must be contained in at least one $v$.

Only existence is required. In particular the lists may depend on both branches. Use subsets of coordinates to denote words and form

```math
A'(x)=A(x)\lor\bigvee_v B(x\cap v),\qquad
B'(x)=B(x)\land\bigwedge_u A(x\cup u).
```

The mask comparisons are related to [the mixed control (3)](https://github.com/amcnamara/research-complexity/blob/8a4afaddc50a9b4940459a14c5ef8e4ee8e33335/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-distance/matched.md#the-mixed-control). Here the guard left over is allowed to be wrong on both kinds of live words. Each successful deletion finds a true subset. Each insertion into a true word produces a true superset on which $G$ is one. Thus $`A\le A'\le f\le B'\le B`$. A covered overestimate has an unchanged deletion and a covered underestimate has an unchanged insertion. Consequently

```math
f=A'\lor(B'\land\neg T). \qquad (3)
```

On dead words the outer bounds already agree. This also handles constant $T$, which needs just one corrected branch.

## Independent copies, with the full price

Remove unused inputs, leaving $`n\le s+1`$ by the output cone's wire count. The threshold and lists above are on these $n$ coordinates. For nonconstant $T$, put $`c_i=(n+1)w_i+1`$ and $`r=(n+1)t`$. Then $`T=[\sum_i c_ix_i\ge r]`$. If all weights were already positive use $`c_i=w_i,\ r=t`$ directly. Put $`D=\sum_i c_i`$, so $`1\le r\le D`$.

Take $D$ independent bits $y$ in blocks of sizes $`c_i`$, and $D$ more independent bits $z$. Write $L_i$ for AND of block $i$ and $U_i$ for OR. Use $`h=D-r`$ and the new guard $`W=[|y|+|z|\ge D]`$. Define

```math
J(y,z)=[|z|\ge h+1]\lor
\Big([|z|\ge h]\land\big(A'(U(y))\lor(B'(L(y))\land\neg W)\big)\Big).
```

The outside clipping uses [the earlier padding](https://github.com/amcnamara/research-complexity/blob/2e4fc47244c31a63beb00f4dede938c26308bf22/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/price.md#moving-the-not-to-majority-and-calibrating-the-size). At $`|z|=h`$ we have $`T(L(y))\le W\le T(U(y))`$ by summing each block. Along an increasing pair within that slice, the only possible loss is from $B'$ at the lower point to $A'$ at the upper point when $W$ rises. But $L$ at the lower point is below $U$ at the upper point. Equation (3) then identifies the two answers with the values of the increasing $f$ there. This is the ordered comparison in [the two-map lift](https://github.com/amcnamara/research-complexity/blob/c5cb1926284a80cdafcb418ef578f2e32448c413/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-sign-unfold/lift.md#L20-L54), specialized to a threshold after correction. The other padding slices have forced values. Repeating $x_i$ in its block and fixing any padding of weight $h$ recovers $f$.

A circuit for $J$ has $2D$ raw inputs and, counting generous prefix-count tables for the three comparisons, size at most

```math
u=(a+b+2)s+a+b+2D+3(2D+1)^2+10. \qquad (4)
```

There are $a+b+2$ frozen copies, $a+b$ combining gates, at most $2D$ gates for the two block maps, and a constant number for the final operations including the NOT. For a comparison on $k$ bits the recurrence for at least $j$ ones uses at most two gates per reachable positive count in each prefix, hence at most $k(k+1)$ gates. Constants and wires are free. Any positive redesign of $J$ restricts to a positive circuit for $f$ at no gate cost, yielding $`S_0(f)\le M(u)`$. The simulation is exact and nonuniform. There is no algorithmic promise about finding the lists or weights.

Thus a polynomial bound on the **sum** of the weights and the two list lengths gives the desired reduction on that class. Even if the weights have short binary descriptions, their sum may be too large. [Beimel and Weinreb, Theorem 2.5](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=5) give polynomial positive circuits for monotone weighted thresholds. Their implementation has internal gates. Those gates cannot be counted as independent raw inputs at the NOT.

## A large-weight control with cheap positive deletion

Consider $d$ pairs $`P_i=\{x_i,y_i\}`$ with $`0\le i\lt d`$, and guard

```math
G_d=\left[\sum_{i=0}^{d-1} 2^i(x_i+y_i)\ge 2^d-1\right].
```

The most significant equal pair decides, with default one when all pairs are mixed. Computing from the least significant end starts at one and takes majority of the old answer and the next pair in four binary gates. Compare the overflow function in [Chen, Oliveira and Servedio](https://arxiv.org/pdf/1508.03061#page=1), whose threshold for two numbers is one higher. Their lower bound concerns shallow monotone majority circuits. The following is a different cost.

In **every** integral threshold representation, each coefficient at position $i$ is at least $`2^i`$. Fix higher pairs to any mixed values. A winner chooses $x_i$ alone and just the $x$ bits below it. A loser chooses neither bit at $i$ and both at every lower pair. Subtraction shows the $x_i$ coefficient exceeds the sum of all lower $y$ coefficients. Interchange the two columns and induct.

Yet the following positive expression works for *every* increasing output with this guard, including when the branches read all pairs and further data:

```math
f(x)=A(x)\lor\bigvee_i
\left(B(x\setminus P_i)\land\bigwedge_{j\gt i} A(x\cup P_j)\right). \qquad (5)
```

Here $x$ denotes the whole input. For a true answer missed by $A$, the first equal pair from the top is $00$. Its deletion changes nothing. Every higher insertion forces the guard high, so monotonicity gives all required $A$ answers. If the guard is low at a false word, $B$ is already false. If the guard is high there, a proposed deletion with some higher deciding $11$ fails the insertion at that pair. Otherwise deleting that pair makes the guard low and the subset is false, so the $B$ test fails. This includes the all-mixed case. Sharing suffix conjunctions costs $`O(d(s+1))`$ gates in total. A large weight is a barrier to literal replication, even when positive deletion itself is cheap.

## Checks

[Cover.lean](Cover.lean) verifies the two bounds, exact live correction, ordered crossing and integer comparison on the padding slice. Its axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The gate counts, construction of the copies and (5) are hand proofs.

[cover.py](cover.py) checked 9,152 cases on three variables, all increasing guards and admissible ordered increasing branch pairs at each of four cutoffs for weights $`(1,2,1)`$. Correction changed the answer of the uncorrected switch in 4,340 cases, with both directions needed in 84. All 488 distinct corrected lifts passed on 124,928 independent eight-bit words. Using $L$ also for the upper branch caused a monotonicity failure in 51 lifts. Equation (5) matched all 45,792 input evaluations over admissible ordered branches on one or two pairs.

```sh
p=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-guard-prior
python3 -B "$p/cover.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$OLDPWD/$p/Cover.lean")
```
