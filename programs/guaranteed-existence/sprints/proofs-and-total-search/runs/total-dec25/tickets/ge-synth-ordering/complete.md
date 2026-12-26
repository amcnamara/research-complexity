# Charging the side equations in the smaller lists

**Candidate extension.** [The formal calculation](formal.md) at `f48b0e622ba4a8ce648f4e118a4409546c825774` prices the reviewed balanced construction. Here I retain the [sequential list](blocks.md) at `3e4e8ae7e230ea93210275ae82afbaec265ff6cf` on $`n\ge3`$ labels and formally add at most $`10M`$ signed unit multiples of $`\delta_{ij}=x_{ij}+x_{ji}-1`$, with degree at most $2n$. Every direction is a separate formal symbol. No Boolean equation is needed. The bound applies to any ordered block sizes. In particular even counting the extra terms preserves the negative linear term in the logarithm of this scheduled list. The authors of [ICALP 2024, Remark 10](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=5) exempt such side equations.

## Direct insertion

Use [the direct recursion](../ge-primal/difference.md) at `64201003c662c7d8c5763c77323ca869dd77e937` and keep its original signed units. Write $`E_H(m),E_U(m)`$ for the additional counts in the deficit $`F(V)=1-\sum_i s_i(V)`$ and the change $`D(V,x)=F(V+x)-F(V)`$. The latter size includes $x$. For disjoint $B,R$ put

```math
 Q(B,R)=\sum_{i\in B,j\in R}s_i(B)s_j(R)\delta_{ij}.
```

The [formal block identity](formal.md#local-residuals) adds $`Q(B,R)`$ to (6). For (7), take $`B=A+x`$ and subtract the version on $`A,R`$. The old local stars change by a multiplier $`x_{ix}-1=-x_{xi}+\delta_{ix}`$. Thus the only new residuals beyond the child corrections are

```math
 Q(B,R)-Q(A,R)+\sum_{i\in A}s_i(A)\delta_{ix}D(R,i).
```

In this residual write the last change directly as the sum of stars on $R$ minus the sum of stars on $`R+i`$. This costs $`2b+1`$ per $i$ for $`b=|R|`$. Each local multiple has degree at most $`m=|B|+|R|`$, and every child guard adds at most the drop in size. No error is iterated by multiplying two side equations.

Use $`E_H(1)=0`$, $`E_H(2)=1`$ from $`F(\{i,j\})=-\delta_{ij}`$, and $`E_H(3)=6`$ by the formal two-copy rule. For the change at three add back the pair delta, so $`E_U(3)=7`$. With $`a=\lceil m/2\rceil`$, $`b=m-a`$, from four onward the counts before merging are

```math
\begin{aligned}
 E_H(m)&=E_H(b)+aE_U(b+1)+bE_H(a+1)+ab,\\[0pt]
 E_U(m)&=aE_U(b+1)+bE_U(a+1)+(2a-1)b+(a-1)(2b+1).
\end{aligned}
```

For $`m\ge3`$ the bounds are $`E_H(m)\le10H_m-4m`$ and $`E_U(m)\le10U_m-4m`$. At three, four and five the two main counts coincide at $`2,8,22`$, and the respective side pairs are $`(6,7),(31,39),(90,119)`$. Above five the local additive costs are at most $`m^2`$. There are at least $m$ child occurrences of size at least $`(m-1)/2`$. Their inductive savings total at least $`2m(m-1)\ge m^2+4m`$, proving both inequalities. In particular the direct list at degree $n$ retains its own log count up to an additive constant.

## Sequential blocks

Use the expansion with $k$ blocks of sizes $`a_i`$ and $`P=\prod_i a_i`$ winner tuples. The two decompositions into deficit and star sums are formal equalities by definition. Append the corresponding corrections with all guards. A two-label deficit has zero original cost and one side equation. Over all such local blocks, the prefix multiplicities sum to less than $P$ by doubling at each two-label block. A two-label set of selected winners costs another $P$ in that case. These exceptions together cost at most $`kP`$ for $`k\ge2`$, and vanish for $`k=1`$.

At each first-loss comparison insert $`1=x_{iu}+x_{ui}-\delta_{iu}`$ and continue only the winning branch. The cost of these side terms equals the number of loss outcomes. Their degree never exceeds the degree of the corresponding loss columns. The $`kP`$ final all-win outcomes pay for all the two-label exceptions. Combining these charges with direct insertion proves the side bound.

## Independent directed inputs

On the complete graph, treat $`x_{ij}`$ for $`i\lt j`$ and its twin as the selected formal coordinates. In [the directed encoding](pairs.md#transport-of-the-proofs), the actual reverse input is a new Boolean variable with its own twin. Each designated triangle takes at most one change and each of the $`kP`$ designated stars takes at most $`n-1`$. The [formal change rule](formal.md#total-charge) adds two pair violations and two twin side multiples per change. Keep the preceding side list on the selected coordinates. Thus at most

```math
 11M+4\big(M+(n-1)kP\big)
```

unit occurrences suffice at degree at most $`2n+1`$, counting side multiples too. For the schedule of [the size calculation](blocks.md#choosing-the-block-sizes), $`nkP=o(M)`$. This preserves the same log upper bound. Nothing here bounds the cost of expanding every negative literal in the ordinary positive monomial basis.

[complete.py](complete.py) checks formal coefficients on the original free symbols at single-block sizes 3 through 16 and nine further splits up to 20. It verifies the two numerical recurrences against side counts and tests the saving through 500. Run `python3 -B complete.py` beside the other generators. No directed-input or asymptotic conclusion rests on these finite tests.
