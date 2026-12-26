# A single backward sweep handles arbitrary alternation of the two masks

Both counterexamples use one simple sufficient condition. In the [one-NOT model](switch.md#model), suppose the guard $G$ is represented by an ordered list of $m$ rules followed by a fixed default bit. The first matching rule decides. Allow these two kinds of rule, with arbitrary overlap, repetitions and order.

* **Accept** if all bits in a set $U$ are present.
* **Reject** if all bits in a set $D$ are absent.

The guard is increasing. At an acceptance rule take the OR of a positive conjunction and the suffix. At a rejection rule take the AND of a positive disjunction and the suffix. An explicit guard circuit uses at most $`\sum_U (|U|+1)+\sum_D (|D|+1)`$ binary gates. The elimination theorem needs only existence of this list for the supplied guard. It makes no claim about finding a shortest one.

For frozen branches $`A\le B`$ and increasing total output $`F=A\lor(B\land\neg G)`$, initialize $Z$ to $`A(x)`$ for default one and $`B(x)`$ for default zero. Read the rules in **reverse** order.

```math
\begin{aligned}
\text{accept on } U &: \quad Z\ \gets\ A(x\cup U)\land Z ,\\[0pt]
\text{reject on } D &: \quad Z\ \gets\ B(x\setminus D)\lor Z .
\end{aligned}
```

Then $`Z=F(x)`$ on every input. One frozen copy per rule plus the default and one binary gate per update give at most

```math
(m+1)(s-1)+m=(m+1)s-1
```

gates. This is a common substitution for all compatible branches, with gate costs charged including every frozen copy. A formula source also gives a formula by copying. The list can be much shorter than either global boundary.

## Why the order works

Consider a suffix that computes guard $H$. Denote by $`Z_H`$ the result of applying the sweep to this very suffix including the default. We prove two implications by induction on its length. Keep the **original** $`F,G`$ throughout. The two guard comparisons only refer to words above or below the particular input $x$.

* If $`H(y)\le G(y)`$ for every $`y\supseteq x`$, then $`F(x)\le Z_H(x)`$.
* If $`G(y)\le H(y)`$ for every $`y\subseteq x`$, then $`Z_H(x)\le F(x)`$.

At the default use $`A\le F\le B`$. If the default is one in the first implication, $`G(x)=1`$ and $`F(x)=A(x)`$. If it is zero in the second, $`G(x)=0`$ and $`F(x)=B(x)`$.

Let $T$ be the guard one rule later.

**First implication.** Assume $`F(x)=1`$.

* At an acceptance rule, $`T\le H`$ so the induction hypothesis gives $`Z_T(x)=1`$. The word $`x\cup U`$ passes $H$ and hence $G$. Monotonicity of $F$ forces $`A(x\cup U)=1`$.
* At a rejection rule, if $x$ misses $D$ entirely, $`B(x\setminus D)=B(x)=1`$. Otherwise every superset still meets $D$, and $`H=T`$ on those words. Apply induction to $T$.

**Second implication.** Assume $`Z_H(x)=1`$.

* At an acceptance rule that matches, $`A(x\cup U)=A(x)=1`$. If it misses, every subset misses as well. Thus $`H=T`$ on those words, and $`Z_T(x)=1`$ implies $`F(x)=1`$.
* At a rejection rule, $`H\le T`$. If $`Z_T(x)=1`$ induction applies. Otherwise $`B(x\setminus D)=1`$. That word fails $H$ and hence $G$, so $`F(x\setminus D)=1`$. Monotonicity of $F$ gives $`F(x)=1`$.

At the full list $`H=G`$ both comparisons hold automatically. [Sweep.lean](Sweep.lean) checks these implications and the final equality.

## Scope and control

For the [two-bank guard](cover.md) take the $S$ rejection rules for violating a clause of $C$, then the $S$ acceptance rules for satisfying a term of $J$, default zero. For the [one-bit split](switch.md) accept on each term of $`w\land J`$, then reject on each violated clause of $C$, default one. Thus the latter also admits a bound $`(2S+1)s-1`$ by this more general construction. The split proof explains why merely changing the order of minimization across restrictions matters.

The model specializes [Rivest, §2.6](https://people.csail.mit.edu/rivest/pubs/Riv87b.pdf#page=6). In ordinary decision lists a rule can contain literals of either sign and either answer. In [Guijarro et al., §2](https://doi.org/10.1016/S0304-3975(00)00043-8) monotone term decision lists use positive monomials for both answers. The correspondence between the direction of the test and its answer is used here. In particular the guard of the suffix need not give a compatible one-NOT source on the whole cube.

For a failed extension to mixed literals use three bits $`u,v,w`$. Reject on $`\neg u\land\neg v`$, then accept on $`\neg u\land w`$, then accept on $`v\land w`$, default zero. This computes the increasing $`G=v\land w`$. Take $`A=u\land G`$, $`B=u\lor G`$, giving $`F=u`$. At $`(1,0,1)`$ the first rejection mask asks $`B(0,0,1)=0`$. Inserting the positive part of the second rule asks $`A(1,0,1)=0`$, so the sweep rejects. Also clearing its negative position still gives zero. The required value is one. This refutes those two updates for mixed literals, without excluding a different list for the very same guard.
