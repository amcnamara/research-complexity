# Even arbitrary weights on conjunctions do not repair necessity

Could one replace the single boundary by an [ordered list](sweep.md) before measuring disagreement? The following example defeats a yet cheaper price, even after fractional subdivision. It uses the [pivot formula](https://github.com/amcnamara/research-complexity/blob/58cd61a82e92c7b8fd6cdb6340984c971c6802fe/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-guard/core.md#an-exact-criterion-on-the-full-cube) with the parity test from [BAND's dense example](https://github.com/amcnamara/research-complexity/blob/58cd61a82e92c7b8fd6cdb6340984c971c6802fe/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-guard/dense.md). One full conjunction replaces all filler inputs so that every bit matters.

## A stronger adverse test

On a face $Q$ with $f$ free inputs take

```math
W(G|_Q)=\min_{H\ \mathrm{increasing}}
\max\left\{1+c(H),\sum_{j=0}^{t(G|_Q,H)}\binom f j\right\} .
```

Use the [same directed heights](price.md). Here $`c(H)`$ is the fewest nonconstant conjunctions of arbitrary literals whose real linear combination with a free constant is strictly positive on ones and strictly negative on zeros of $H$. No bound is put on coefficient precision. The cost is at most the price from ordinary term decision lists with default, since each rule may vote for its answer with weight twice the next, ending with weight two and a default of weight one. The earliest matching answer dominates the rest. In particular $`W\le P`$ by the two boundary lists. No positive elimination theorem for arbitrary real weights is assumed.

**Claim.** For every $`m\ge2`$ there is a positive guard on $`n=3m+1`$ inputs with a positive rewrite of size at most $`(3m+4)s-2m-1`$ for every size $s$ source in the [one-NOT model](switch.md#model). Yet for every fractional cover of the cube by coordinate faces,

```math
\sum_Q\lambda_Q W(G|_Q)\ge (3/2)^m .
```

The [concurrent first-hit report](https://github.com/amcnamara/research-complexity/blob/9e1ff9ee9feadfcd97c3138f6466411e0c0a3bb8/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/reports/2026-12-26-080558-first-hit.md) already defeats the maximum of list length and the height factor on a read-once guard. I first checked parity with a product charge. Both cases of the proof work without change for the cheaper maximum in that report. The comparison here covers arbitrary real coefficients and gives an exponential lower bound in the actual bit count. The parity implementation uses sharing and carries no read-once claim.

## The guard and the circuit

Use $m$ data pairs and a separate set $Y$ of $`m+1`$ bits. Call the two ports of a pair zero and one. Accept if a pair has both ports, or all of $Y$ is present, or there is a choice of one present port in every pair with an even number of one ports. Thus the last test on single-port orientations is even parity. Maintain even and odd indicators starting from one and zero. At pair $`u,v`$ update both by

```math
(E,O)\gets ((E\land u)\lor(O\land v), (O\land u)\lor(E\land v)).
```

This costs $6m$ gates, the collision and full-set tests use $`2m-1`$ and $m$, and the last two ORs give $`9m+1`$ gates for $G$. A single full pair or $Y$ by itself is minimal high, so every input matters.

For ordered frozen branches $`A,B`$ let $L$ consist of data positions $i$ with $`B(x\setminus\{i\})=0`$. Let $`\mathcal D`$ list the $m$ pairs and $Y$. Then

```math
F(x)=B(x)\land\left(A(x)\lor\neg G(L)\right)
          \land\bigwedge_{D\in\mathcal D}A(x\cup D).
```

A true word passes $B$, so $`L\subseteq x`$. If $`G(L)=1`$ then $`A(x)=1`$. Every insertion produces a high superset, so all inserted words pass $A$. Conversely a false word passing $B$ must be high with $`A(x)=0`$. Containing any $D$ forces failure at an unchanged insertion. Otherwise exactly one port is present in each pair, with even parity. Deleting any of these ports makes the guard low. The resulting word is false by total monotonicity, so $B$ rejects there. Hence $L$ contains that even orientation and the middle factor fails.

Use the dual of the supplied positive guard on the deletion replies and constant ones in the $Y$ positions to obtain $`\neg G(L)`$ positively. Charge $`2m+1`$ copies of $B$, $`m+2`$ of $A$, one dual guard, all at most $`s-1`$ gates each, and $`m+3`$ binary gates for the outer expression. This gives the claimed bound.

For a nonvacuous source let $`u,v`$ be the first pair, $`q=\neg G`$, $`h=m+\lfloor m/2\rfloor`$ and $`T_j=[|x|\ge j]`$. Use

```math
T_{h+1}\lor(q\land(T_h\land u))\lor(q\land(T_h\land v)).
```

This costs $`9m+1+n(n+1)+7`$ gates with the full threshold table. Only layer $h$ can depend on $q$, ensuring monotonicity. Holding either first port alone and taking one per remaining pair, we can achieve either parity by varying the last pair. Fill to weight $h$ in $Y$. Thus both pins at either consumer can change the answer. Each bit occurs in some such accepted word and deleting it loses acceptance.

## A restriction count for parity

We use [Basu, Bhatnagar, Gopalan and Lipton, arXiv version, Lemma 6.4 and Theorem 6.5](https://arxiv.org/pdf/math/0702773#page=17). A strict sign representation of parity or its complement on $r$ variables needs at least $`(3/2)^r`$ conjunctions, counting a possible constant. Here is a direct count in this convention.

On each of the $`3^r`$ coordinate subcubes, multiply the representing expression by the desired sign and sum over the subcube. The result is positive, so some conjunction contributes a nonzero sum. It must be consistent with the fixed bits and mention **every free variable**, since a missing free bit would pair opposite signs. Discard contradictory terms. For each of the variables used by a particular conjunction there are just two possibilities, free or fixed to its required value. Each unused variable must be fixed, in either direction. Hence each summand can contribute on only $`2^r`$ subcubes. This proves the count.

## Heights and face weights

Put the uniform product distribution $`\mu`$ on orientations of all data pairs and on the last $m$ bits of $Y$, fixing the first bit of $Y$ to zero. For any face $Q$ meeting this support, write $r$ for the number of data pairs with both ports free and $`\ell`$ for the number of free bits among the last $m$ of $Y$. Every other pair has a forced orientation on this support. Thus

```math
\mu(Q)=2^{-(m-r)-(m-\ell)}.
```

Set $`k=\min(r,\ell)`$. Consider any representative $H$ at height $t$ on $Q$.

* For $`t\le\lfloor\ell/2\rfloor`$, keep the first bit of $Y$ zero and fill exactly $`\lfloor\ell/2\rfloor`$ of the $`\ell`$ free positions among its last $m$ bits. For every orientation, $G$ stays constant under at least $t$ successive additions and also under at least $t$ successive deletions there. If $`G=1,H=0`$ at the chosen word, deletion gives $`t+1`$ errors by monotonicity of $H$. If $`G=0,H=1`$, addition does the same. Thus $H$ agrees on all $`2^r`$ orientations. Substituting a variable and its complement for each free pair turns every term into a conjunction of literals or a constant. The count just proved gives $`1+c(H)\ge(3/2)^r`$.
* For $`t\gt\lfloor\ell/2\rfloor`$, the binomial sum alone is at least $`2^k`$. For $`k=0`$ this is immediate. Otherwise there are at least $`2r+\ell\ge k+1`$ free bits. On $k$ of these choose any subset of size at most $`\lfloor k/2\rfloor`$, giving at least $`2^{k-1}`$ choices by complementation. Independently include or omit one more free bit. These sizes are all at most $t$.

In either case $`W(G|_Q)\ge(3/2)^k\ge (3/2)^m\mu(Q)`$, since the probability is at most $`2^{-(m-k)}`$. Multiply by $`\lambda_Q`$ and sum. Unit coverage on just the support suffices. This lower bound allows all signs and all real weights in the representation cost. It leaves unrestricted positive DAGs free to use the cheap pivot expression above.

## Compatibility with composition

The same positive circuit satisfies [BAND's two implications (2)](https://github.com/amcnamara/research-complexity/blob/79f27bdecbe61a5f5f93246c304a7689834af499/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band-readonce/compose.md#a-stronger-interface-that-composes-through-a-growing-tree) for arbitrary reply vectors. Use $`m+2`$ insertion slots (empty, pairs, $Y$) and $`2m+1`$ deletion slots (empty and singleton data positions). In place of each call to $A$ or $B$ above put the corresponding reply. The sole dual guard and the outer gates cost at most $`10m+4`$ with the displayed guard circuit.

* For a required one, all nonempty insertions answer one since each mask alone is high. The empty deletion answers one. Deleting an absent bit must answer one, so $`L\subseteq x`$. If $`G(L)=1`$, the empty insertion answers one as well.
* For a required zero, the empty insertion answers zero. At a low word the empty deletion answers zero. Containing a full mask makes its insertion answer zero. At every other high word the deletions of the selected data ports must answer zero, forcing $`G(L)=1`$.

Thus this guard may be used as a single part in that composition rule. [Pivot.lean](Pivot.lean) checks both implications for an increasing guard given that every insertion mask other than the default forces it high, and every high word either contains such a mask or stays high on its critical deletion coordinates alone. The parity argument above checks these premises by hand.
