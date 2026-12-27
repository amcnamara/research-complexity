# One extra gate prices the misses of every weight split

**Claim.** There are increasing bits $f$ on unbounded numbers $n$ of inputs and thresholds $p$ for which $`S_0(f)/(s+C+1)`$ grows faster than every polynomial in $n$. The small witness for $C$ uses one AND with both wires from the same lower child. Its support rule is allowed to accept some proofs above the threshold. No sparse matching hypothesis is needed.

Count each binary AND, binary OR and unary NOT once, with free inputs, constants, depth, wires and reuse. All decisions are exact on the entire cube. $`S_0`$ denotes minimum positive size over unrestricted nonuniform redesigns. A proof at an OR chooses one child, at an AND both ordered children, independently even at repeated occurrences of a shared node. Zero has no proof and one needs no label. The support is the set of distinct raw labels in the proof. A producer is true exactly when it has an enabled proof, one whose support is contained in the input.

Write $`H_p=[|x|\ge p]`$, $`L=f\lor H_p`$, $`U=f\land H_p`$. Supply positive circuits for these three bits and use $`U\lor(L\land\neg H_p)`$ with one paid NOT. Their combined cost is $s$. A positive producer for $L$ of size $b$ and a support-only language $K$ qualify if $`U\lor J_K=f`$, where $`J_K`$ asks for an enabled accepted proof. At each physical node the rows are subproofs and the columns are complete proof contexts with one hole at the node, across all occurrences. Cover accepting entries of the splice matrix by all-one rectangles with arbitrary sides. Sum the minimum counts over nodes including leaves to obtain $R$. Optimize $`b+R`$ jointly to obtain $C$.

## A general condition on the false inputs

Use a family $`\mathcal Y`$ of sets of raw labels and an integer $`d\ge1`$. Suppose

```math
 Y\ne Z,\quad Y,Z\in\mathcal Y\quad\Longrightarrow\quad
 |Y\cap Z|\lt d .
```

Call a set *fitting* if some member contains it. On $n$ labels define the increasing bit

```math
 F(x)=[|x|\ge d]\,[x\text{ is not fitting}].
```

For any integers $`d\le a\lt p\le b'`$ with $`p\le n`$, take as target the clipped function

```math
 f=F_{a,b'},\qquad
 F_{i,j}(x)=[|x|\gt j]\lor([|x|\ge i]\land F(x)).
```

The two children are exactly $`L=F_{a,p-1}`$ and $`U=F_{p,b'}`$. Below $p$ the lower child gives the parent and the upper child is zero. At and above $p$ the lower child is one and the upper child gives the parent.

**Witness.** Start with *any* connected positive circuit of $m$ gates computing $L$. It has no proof on a support of size below $a$, since such a support would enable that proof at an input rejected by $L$. Add one AND of the output with itself. Accept a proof precisely if its support does not fit. Then

```math
 b=m+1,\qquad R\le(2m+1)(n+1)+1,\qquad
 C\le (2n+4)(m+1). \qquad (1)
```

For soundness, a complete support always satisfies $L$. It therefore has size at least $a$, and if it does not fit then $F$ and the parent hold on it. Monotonicity gives soundness at every enabling input. At a true input below $p$, every enabled proof of $L$ has a support below $p$ on which $L$ is true. Such a support already satisfies the parent and cannot fit. Repeat the proof on both wires. At and above $p$, $U$ covers the entire required answer. This proves $`U\lor J_K=f`$.

For the rectangle count, the outside of any hole within the original circuit contains a *complete* proof of $L$ from the other wire. Its support contains at least $d$ distinct labels. At most one member of $`\mathcal Y`$ can contain the whole outside support. Take the following rectangles at that physical node.

* All rows against columns with no fit.
* For each raw label $e$, all rows using $e$ against columns with a unique fit $Y$ such that $`e\notin Y`$.

These rectangles are contained in acceptance and cover every one. They work simultaneously for all locations of the hole. Repeated labels cost no additional rectangles. The new root needs at most one. A connected binary DAG of $m$ gates has at most $`m+1`$ leaves by its edge count. This proves (1). In fact the rule is exactly the parent answer on every produced support of weight at most $`b'`$. Above that range it can reject a fitting support covered by $U$.

The use of a second proof to identify a possible negative is from [the earlier support argument](https://github.com/amcnamara/research-complexity/blob/ced355db59f0d970b2753fd2e0915f477cdeb8a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/explicit.md#all-one-hole-matrices-including-both-uses-of-the-shared-wire). Here the weight of *every* lower-child proof guarantees uniqueness, even if its entire circuit was redesigned. We do not have to generate a special transversal, transform upper-child proofs or decide which occurrence supplied which label.

## Selecting a parent after paying for the witness

Suppose $`F=F_{d,d+2^\ell-1}`$, with $`d+2^\ell-1\le n`$. Suppose every single-weight clip has positive size at most $`K_0`$. At level $j$ partition this whole interval into consecutive intervals of length $`2^j`$. Let $`K_j`$ for $`j\ge1`$ be the maximum of $`K_0`$ and all positive minima of the clips at level $j$. Take $`K_0\ge2`$. If $`S_0(F)\gt K_0`$, telescoping gives some $`0\le j\lt\ell`$ such that

```math
 \frac{\log K_{j+1}}{\log K_j}
 \ge \left(\frac{\log S_0(F)}{\log K_0}\right)^{1/\ell}
 =:\gamma\gt1. \qquad (2)
```

In particular $`K_{j+1}`$ is an actual minimum of some parent $f$. Its two children cost at most $`k=K_j`$ each. With $p$ the first weight of its right child, a positive threshold table costs $`O(n^2)`$ gates. Its entry for at least $i$ among the first $v$ bits is the OR of the preceding entry at $i$ and the preceding entry at $`i-1`$ AND the new bit, with constant boundary entries. Thus the source and witness for this very parent have

```math
 s\le 2k+O(n^2),\qquad C\le (2n+4)(k+1),\qquad
 S_0(f)\ge k^\gamma . \qquad (3)
```

The comparison of logarithms is [the reviewed level argument](https://github.com/amcnamara/research-complexity/blob/05f3ab61e48a1b7f2d13c730c6dfb838bf67d134/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-price/review.md#an-independent-level-comparison). Its original seed need not have the small witness (1). The point here is to use a different seed with that guarantee at **every level before selecting the jump**.

## A concrete unconditional family

Take the polynomial graphs of [the earlier construction](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/construction.md#model-and-parameters). Drop both selector coordinates. For unbounded primes $q$ put

```math
 r=\lfloor q^{1/5}\rfloor,\quad h=200r,\quad
 d=(2h+1)r,\quad M=2d\lfloor q/(2d)\rfloor,\quad n=Mq .
```

Each of $M$ distinct field points has one raw label for every field value. A negative set $`Y_P`$ consists of the graph on those points of a polynomial $P$ of degree below $d$. Distinct graphs have intersection smaller than $d$ by the root bound. Since every graph has size $M$, choose $`\ell=\lceil\log_2(M-d+1)\rceil`$. The resulting root ends at or above $M$ and below $n$ for large $q$. The full function $F$ is zero below $d$ and one above $M$.

The [marker separation estimate](https://github.com/amcnamara/research-complexity/blob/27bef279a511d7d6216bec098340791024b7ec40/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-change-language/separator.md) gives $`S_0(F)\gt q^{r/40}`$ for sufficiently large primes. To apply it, partition the points into $`2d`$ groups of equal size. On every random word selecting one label per group, $F$ accepts exactly the non-fitting words, a fraction $`1-q^{-d}`$. Indeed the first $d$ values determine the polynomial and the other $d$ are uniform independent values. On every complete graph $`Y_P`$, $F$ rejects. The cited estimate bounds acceptance by $`2q^{-r/40}`$ for any positive circuit of size at most $`q^{r/40}`$ with these rejections. Only this **two-distribution** implication is imported. The original easy one-NOT function in that construction is not the seed here.

On arbitrary inputs $F$ has polynomial ordinary circuit size. Count the labels, detect two different values at a point, and otherwise, at weight at least $d$, interpolate from the first $d$ occupied points and compare all supplied labels with the graph. All field operations have polynomial cost even by truth tables since $`q\le n`$. The selection and comparisons use polynomially many Boolean gates. For a single weight $i$, on that level $`\neg x_v`$ is certified by at least $i$ ones among the other coordinates. Run the ordinary circuit with both signs of every wire using De Morgan rules with those input rails. Gate the result by $`[|x|\ge i]`$ and OR with $`[|x|\gt i]`$. This computes the exact clip positively with polynomial size, uniformly in $i$.

Set $`K_0=2^{\lceil\log_2(n+2)\rceil^2}`$. It exceeds the single-level costs eventually and grows faster than any polynomial in $n$. Since $`\ell=\log_2 q+O(1)`$ and $`n=\Theta(q^2)`$, the right side of (2) is at least $`2^{1/5-o(1)}`$. Along the selected instances (3) gives

```math
 s+C+1\le k^{1+o(1)},\qquad
 S_0(f)\ge k^{\,2^{1/5}-o(1)},\qquad
 n=k^{o(1)} .
```

Consequently no fixed polynomial in $n$ multiplying $`s+C+1`$ suffices. Both the chosen source and the cover price are small on the **same** instances. This is an existence statement using minima to choose the level and child circuits. It permits constant-power growth in the source price and does not assert a superpolynomial separation in that price.
