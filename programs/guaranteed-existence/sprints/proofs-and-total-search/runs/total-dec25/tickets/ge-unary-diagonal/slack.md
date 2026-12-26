# The exponent of the extra degree allowance

**Sharpening of [the all-degree obstruction](diagonal.md).** Even for clauses of **one common width**, there is a sharp distinction between bounded and growing extra degree. Let $N$ count variables, let $`k=O(\log N)`$ be the common clause width and let $`0\le s\le k`$ be the extra degree allowed in the hypotheses. Count all variables of a term including those in its source clause. Use polynomial-size CNFs, pointwise identities, both literal signs and arbitrary replacement supports as in [the core argument](core.md). Suppose there is a polynomial-bit binary integer proof and a polynomial-mass rational proof, each of degree at most $k+s$.

1. There is always an integer proof of degree at most $2(k+s)-1$ and mass $`N^{s+O(1)}`$. In particular bounded $s$ suffices for polynomial unary size.
2. For **any** integer sequence $s=s(k)$ tending to infinity with $`s\le k`$, examples with these hypotheses have minimum unary mass, even allowing unrestricted degree, of order

```math
N^{(1+o(1))s}.
```

Here the sparse binary proof uses **only bare clauses**, at degree $k$. The rational mass stays polynomial at degree $k+s$. A competing unary construction already achieves this leading exponent at degree at most $k+s-2$. Thus allowing even an arbitrarily slowly growing number of extra literals in the rational premise can invalidate a polynomial conversion, with a cost matching the general upper bound in its leading exponent.

For statement 1, assume $`k\ge1`$ since an empty clause is immediate. With $M$ clauses there are at most $`M(1+2N)^s`$ distinct refinements in the rational list. Apply [the two-list bound](../ge-unary-ratio/ceiling.md) at `6204b221ac26a48b900125dae39ea18399075da9`. For $u$ integer terms, $l$ rational terms, and rational mass $R$, it gives mass at most $`2R+2^{k+s+2}u l`$. This proves the first statement, including when the rational proof is only known to exist. Given explicit lists the construction runs in polynomial time in their lengths, arithmetic bit costs and the expansion budget. No algorithm for locating the rational proof is assumed.

## One ordered cut per selector

For statement 2 write $h=s$, $`n=2^k`$, $m=h-1$, and take $`k\ge8`$ and $`3\le h\le k`$. Use a **new** CNF $E$ with $h$ independent cuts. Each has length $nm$, internal bits $`x_{i,t}`$ and endpoints $`x_{i,0}=1`$, $`x_{i,nm}=0`$. Slots are ordered by label and then hole. For a label $`0\le v\lt n`$ and hole $`1\le j\le m`$, the slot is $t=vm+j$. At a slot write

```math
D_{i,t}=x_{i,t-1}-x_{i,t}
=x_{i,t-1}(1-x_{i,t})-(1-x_{i,t-1})x_{i,t}.
```

For any two distinct cuts and two slots with the same **hole**, forbid each pair of changes at those slots, allowing either direction for each change. Simplify constants and omit impossible patterns. Each violation is a cube of width two to four. No other clauses are needed. All monotone cuts would give a collision, and every cut has a descent even on a nonmonotone word.

Expand $`1=\prod_{i=1}^h\sum_{t=1}^{nm}D_{i,t}`$. For each vector of slots choose the first pair of cuts in lexicographic order with equal hole. Expand their two differences as signed changes, giving a full violation. Expand each remaining difference as a difference of **single bits**, simplifying the endpoints. This is a signed unit list of length at most $`(2nm)^h`$. Each term has at most $h-2$ literals beyond its particular source. This count is why using a single cut for both indices is useful.

### A cube sees only two boundary labels per cut

Choose the $h$ labels independently and uniformly, **with replacement**, one for each cut. Give the $h$ cuts hole values by the proper-subset signed injection law of [the selector argument](diagonal.md), now on the cut indices. Namely sum over proper subsets $J$ of $[h]$ with signs $`(-1)^{h-1-|J|}`$, using uniform injective holes on $J$ and hole one elsewhere. Every proper marginal is uniform injection by pairing at an omitted index. The law has mass one and total variation less than $`2^h`$. Turn each cut into the unique monotone word descending at its chosen slot.

For any cube, the accepted descent slots in one cut form an interval. A specified one at position $i$ requires $`t\gt i`$ and a zero requires $`t\le i`$. The interval may be empty. Within a label's consecutive block of $m$ slots, membership can depend on the hole only in the blocks containing the first or last slot of that interval.

A term extending an $E$ violation has zero evaluation unless the two source changes are descents. In that case the labels in those two cuts are pinned and the holes must agree. If any other cut's interval is constant on its chosen label, the evaluation vanishes. Indeed for constant zero this is immediate, and for constant one the product sees a proper marginal, in which the two pinned holes cannot agree. The chance of nonzero evaluation under the random labels is therefore at most

```math
p_*=\frac{1}{n^2}\left(\frac{2}{n}\right)^{h-2}
=\frac{2^{h-2}}{n^h}. \qquad (9)
```

This counts the two pins even if their labels coincide. It is valid for arbitrary extra literals in any cuts. In particular $E$ alone requires at least $`1/p_*`$ terms over the reals in every degree.

## Combine with a smaller chain construction

Take $`\widehat A`$ from [core.md](core.md) at `604a353e62029a5818e4719f4b43290ac5fbd43d` with its parameter set to $`b=256k^2`$ in place of $n$, including both arms. Use disjoint variables for $E$. The shrink length is $`b^2`$, the growth length is $b$ and the low-degree test goes through $`q=b/32=8k^2`$. This smaller choice keeps the count chains from dominating the input length.

Before padding let an identity for $`\widehat A\land E`$ have $S$ distinct terms and mass $L$. Apply the two independent tests and the cap argument of [diagonal.md](diagonal.md) at `c1b5c9eead4ff841a4cf83155f22b105986fd2cb`. For clarity, each restricted identity has evaluated values summing to one, so the sum of their absolute values capped at one is at least one. Average over the tests. Each $E$ term contributes at most $`p_*`$ by (9). A chain term fixing more than $q$ chain bits survives with probability at most $`(3/4)^q\le 2^{-q/3}\le p_*`$. The remaining chain terms together contribute at most $`2^{h-b^2/2}L`$ by (6) of the core proof and the selector variation bound. Consequently

```math
1\le p_* S+2^{h-b^2/2}L .
```

Since $`1/p_*`$ is an integer, $`S\lt 1/p_*`$ would leave a gap of at least $`p_*`$ in the first term. For $`L\le2^{b^2/4}`$ the second term is strictly smaller than $`p_*`$, using $`h\le k`$. Thus any such real proof requires $`S\ge 1/p_*`$. Every integer proof costs at least $`1/p_*`$ since $`L\ge S`$ and $`2^{b^2/4}\ge1/p_*`$.

## Padding and resource accounting

Give the entire formula one common pool of $k$ fresh bits. For each raw violation of width $w$ append all assignments on the first $k-w$ pool bits, listing one clause per assignment. Omit unused variables. All clauses now have width $k$. Setting every padding bit to zero in any proposed proof gives a raw proof with no increase of support, mass or degree. This holds even if a term extends multiple padded sources. The lower bound therefore survives.

To lift a proof, choose its indicated source for each term and expand by that source's padding group. The terms sum back to the old cube, and their number of extra literals beyond the source is unchanged. The factor in mass and printed entries is at most $`2^k=n`$.

* The binary proof from the shrinking chain uses only bare clauses. After padding it uses $`O(nb^4)`$ terms with $`O(b^2+\log n)`$ coefficient bits apiece, and degree $k$.
* In the rational proof the growing chain uses bare clauses at mass $`O(nb^2)`$ after padding. Multiply the residual by the proof of $E$, exactly as in the previous [dense repair](diagonal.md). The residual uses at most two bits per term and at most $5b$ signed units scaled by $`2^{-b}`$. The resulting repair uses at most $h-2+2=h$ extra bits beyond its source. Its padded mass is at most $`5bn\,2^{-b}(2nm)^h=o(1)`$ since $`h\le k`$ and $`b=256k^2`$. Each denominator divides $`2^b`$. Even after merging the bit cost per coefficient is $`O(b+k+h\log(nm))`$.
* The padded proof of $E$ alone has degree at most $k+h-2$ and unary mass at most $`n(2nm)^h`$. It gives the competing upper bound without access to the rational list.
* The raw cut selector has $h(nm-1)$ variables and $`O(h^2 n^2 m)`$ clauses. Thus $`N=h(nm-1)+\Theta(b^4)+O(k)=\Theta(nh^2)`$ as $k$ grows. The padded CNF uses $`O(n(b^4+h^2 n^2 m))`$ clauses with $`O(k\log N)`$ bits per indexed clause. Each printed proof term uses $`O((k+h)\log N)`$ bits for the source and literals in addition to the coefficient. The CNF and binary proof can be generated in polynomial time. Enumerating the slot vectors, changes, residual and pads uses polynomial work per unmerged choice, at most $`O(nb^3)+5bn(2nm)^h`$ choices for the rational proof. This is a size bound in the expanded representation. There is no polynomial-length small-mass rational list for growing $s$.
* As in the [core proof](core.md), formal side terms on the upper bounds cost a factor at most $`2^{k+h}`$ at the actual degrees, polynomial in $N$. Side terms vanish in the lower bound at all degrees. For statement 1 the analogous factor $`2^{2(k+s)-1}`$ is also polynomial.

The lower and upper bounds on the optimum unary mass $U$ give

```math
kh-h+2\le\log_2 U\le kh+k+h\log_2(2m)
```

before the optional polynomial formal charge. As $`\log_2 N=k+O(\log h)`$ and $`h=s\to\infty`$, these bounds prove statement 2. This quantifies the worst-case cost of replacing the two witnesses on the same variables. No restriction to a rectangular correction or to any prescribed proof support occurs.

## Checks

[Intervals.lean](Intervals.lean) proves the interval characterization for any two finite lists of threshold tests, identifies the two possible boundary labels, and bounds their number. [Inversion.lean](Inversion.lean) proves exact recovery of arbitrary rational inclusion moments, unit total mass for normalized moments and zero weight on forbidden atoms if all supersets have zero moment. This verifies the finite inversion used for both types of signed law in [core.md](core.md). Together with [Core.lean](Core.lean) these formalize parts of the argument. Constructing the conditional laws on these particular links, relating cuts to violations, and the counting and asymptotics remain hand proofs. At trust zero the only axioms reported across these files are `propext`, `Classical.choice` and `Quot.sound`.

[intervals.py](intervals.py) checks 185,895 partial words, then exhausts the other cuts' intervals with a fixed pair of pinned labels and every common hole. The maximal hit probability is $1/32$ at $(h,n)=(3,4)$ and $4/81$ at $(4,3)$, both attaining (9). It expands the raw and padded proofs and a one-activity repair for $(h,n,k)=(3,3,5),(4,2,4)$, and recovers the raw proofs by setting padding bits to zero. These controls use small independent parameters. Run from here.

```sh
python3 -B intervals.py
dir="$PWD"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for file in Inversion Intervals Core
do
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$dir/$file.lean" || exit 1
done
```
