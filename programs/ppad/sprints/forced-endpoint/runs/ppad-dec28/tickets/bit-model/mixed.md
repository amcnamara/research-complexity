# Both witness languages can be hard for reasons outside the promise

At $`K=2`$ the languages $`L_R,L_B`$ and the mixed set $`M=L_R\cap L_B`$ of the [decision model](proof.md) are each $`\mathrm{NP}`$-complete under polynomial-time many-one reductions. **Every promised input produced below has its answer printed in the first bit of the successor of zero.** Even the two directed crossing counts are independent of satisfiability. This supplies a control for the inference from a hard total extension to a hard promised decision.

## One fixed edge and optional disjoint edges

Take $n$ Boolean variables and $q$ clauses with three signed literals each. Write $`\ell_{jk}(x)`$ for the truth value of literal $k$ in clause $j$. Short nonempty clauses can repeat a literal. Map malformed formulas and formulas with an empty clause to a fixed contradictory pair. Renumber used variables so the dimension is polynomial in the source length. Choose a fixed colour $`a\in\{0,1\}`$.

Use $`m=3+n+4q`$ bits, ordered as colour $r$, tag $t$, phase $h$, data $x$, and flags $`z_{j,0},\ldots,z_{j,3}`$ for each clause. Define a simultaneous flag update by

```math
G_{j,0}=t\land\neg z_{j,3},\qquad
G_{j,k}=z_{j,k-1}\land\neg\ell_{jk}(x)\quad (1\le k\le 3).
```

The maps are

```math
\begin{aligned}
S(r,t,h,x,z)&=(a\oplus t,\ t,\ 1,\ x,\ z),\\[0pt]
P(r,t,h,x,z)&=(t\land\neg a,\ t,\ 0,\ (t\land x_i)_i,\ G(t,x,z)).
\end{aligned}
```

Each output reads at most two **input** coordinates. The negation signs and $a$ belong to the truth tables. The update never reads another output of the same map. Names and tables take $`O(m\log(m+1))`$ bits in total and can be printed in polynomial time. There is no bound on reuse of one input.

**Audit every tail.** A vertex $u$ starts an edge exactly when $`P(S(u))=u`$. This forces phase zero, colour $`t\land\neg a`$, data $`x_i=t\land x_i`$ and flags $`z=G(t,x,z)`$.

* With tag zero, all data vanish. The zeroth flag of every block is zero and the remaining flags vanish successively. The only tail is the origin $s$. Direct substitution gives $`P(s)=s`$ and $`P(S(s))=s`$. The head $`S(s)`$ has phase one and colour $a$.
* With tag one, each block with a true literal has a forced zero at that literal. All later flags vanish, forcing the zeroth flag to one, which fixes the entire block uniquely. If every literal is false, the last three flags copy their predecessors and the zeroth must equal its own complement. Thus precisely the satisfying assignments give tails, with one flag choice per assignment. Their heads have the same data, flags, tag and colour $`1-a`$, and phase one.

All heads have phase one, all tails phase zero. Distinct tails have distinct heads by mutuality. Every other vertex is isolated because any incoming edge must have one of the listed tails. This excludes spurious endpoints even among inconsistent flags. [Switch.lean](Switch.lean) proves the source checks and the full tail characterization with arbitrary index types.

## Consequence and boundary

Let $T$ count satisfying assignments. The numbers of non-origin endpoints of colours $a$ and $`1-a`$ are respectively $1$ and $`2T`$. The crossing counts $`(\#E(B,R),\#E(R,B))=(a,0)`$ and the parity of red endpoints are independent of $T$.

* When $`T=0`$, the input is promised with bit $a$.
* When $`T\gt 0`$, both witness languages accept and the input is mixed.

Choosing $`a=0`$ reduces three-literal satisfiability to $`L_R`$, and $`a=1`$ reduces it to $`L_B`$. Either choice reduces it to $M$. Membership follows from the [verifiers](proof.md), using a pair of witnesses for $M$. The only external premise for completeness is the established [Karp main theorem, item 11](https://www.cs.umd.edu/~gasarch/BLOGPAPERS/Karp.pdf#page=15) on clauses of at most three literals. The same construction works at every fixed $`K\ge2`$ by formatting the records accordingly. The two promised sides as **total sets** are consequently $`\mathrm{coNP}`$-complete as well. Their complements are the union of invalid inputs with the opposite witness language, and each side receives unsatisfiable formulas with its own choice of $a$.

The reductions never require two different answers at the same choice of $a$. A separator is free to answer $a$ on every image, including all mixed images. The two choices of $a$ give both promised colours with the same visible rule. Thus even simultaneous hardness of both witness languages, both exact sides and mixed recognition supplies no opposite promised images in this construction. A promised lower bound would need a different argument. No separation of complexity classes or upper bound for general promised inputs follows.
