# The four-law question is equivalent to the one-component question

Use all sufficiently large labelled orders $v$ with $`N=\binom v2`$ input edges and clique threshold $`\lceil v/2\rceil`$. Write $`s=\lfloor N^A\rfloor`$, $`\epsilon=N^{-J}`$. At each forward comparison $`P_i,Q_i`$ use an arbitrary mixture with the same index law on both signs. At each index one common positive projection realizes perfect matching of a simple subcubic bipartite host on its whole cube of distinct essential flags. Require a directed positive gap at most $`\epsilon`$ at price $s$ in **each** such component. On each $`Q_i,P_{i+1}`$ require the same bound on the native laws for every positive test of that price. There is one law at each position. Let
```math
D_K=\mathbb E|Q_K|-\mathbb E|P_1| .
```
These assertions are equivalent, allowing changes of the constants in the exponents and logarithms.

1. For some fixed $`c,B\gt0`$, on every subcubic bipartite matching host with $m$ flags each interval of at most $`\lfloor c\log_2 m\rfloor`$ consecutive weights has one positive DAG of price at most $`m^B`$ agreeing with matching there, eventually.
2. For some fixed $`A,\gamma\gt0`$, $`J\ge1`$, all the above lists satisfy $`D_K\ge\gamma K\log_2 N`$ for every $K$.
3. For some such constants all the above lists with $`K=2`$ satisfy $`D_2\ge\gamma\log_2 N`$.
4. Statement 3 holds just for lists with one common projection throughout, without repetitions, with a single weight per law, both forward gains equal and nonnegative, and the middle coupled by raising a single fixed edge. One may require all the active graph properties of [the fixed construction](fixed.md), including deficiency one on the negatives.

Thus extra positive tests on the shared middle link do not circumvent the matching band problem even for this restricted family of ordered middle steps.

## From bands to the actual marginals

For 1 implying 2 take $`e=\lfloor c\log_2 N\rfloor`$. Pad any component with $`r\le N`$ flags to exactly $N$ by isolated forced pairs, setting them high to recover the old flags with a constant weight offset. Every interval of $e$ consecutive old weights, possibly truncated, now has its positive agreement test $`C_a`$ from the translated start $a$. The padding retains essentiality and maximum degree at most three. A component with both signs has a host perfect matching.

For each cut $`1\le t\le r+e`$ put $`a=\max(0,t-e)`$ on the old flags. Apply the forward gap on the original component to
```math
[|x|\ge t]\lor([|x|\ge a]\land C_a(x)).
```
Its price is at most $`N^B+2N^2+2`$ by unary prefix counts and one representative native wire per flag. On the old yes law this tests weight plus $e$ against $t$, and on the old no law just weight against $t$. The old laws are the same across all tests. The [rotation of decreasing quantiles, (14)–(15)](https://github.com/amcnamara/research-complexity/blob/2f96ed89f1c5a3b22b2af637fe89772e3ea0d565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/native.md#a-coupling-with-one-error-charge) therefore gives active gain at least $`e(1-\epsilon)-r\epsilon`$. In detail, couple the yes weight at decreasing quantile $u$ to the no weight at $`u-\epsilon`$ modulo one. At $`u\gt\epsilon`$ the no tail at the yes weight plus $e$ has mass at least $`u-\epsilon`$. On the remaining mass the loss is at most $r$. Sampling the old words at these weights keeps both marginals.

Extra occurrences cost at most $`(N-r)\epsilon`$ by the individual wire inequalities. Common pins cancel in the component. Average over the common index at each forward comparison, then charge $`N\epsilon`$ on each intervening link by its wire tests. This yields
```math
D_K\ge Ke(1-\epsilon)-(2K-1)N\epsilon . \qquad (10)
```
Take any $`A\gt\max(B,2)`$ and $`J\ge1`$. This proves 2. Restriction gives 3 and 4.
## Recovering positive separators

Here is a finite implication for any given subcubic host on $m$ essential flags with side $h$, writing $`a,a+d`$ for the two weights with $`0\le d\le m-a`$. Fix the output construction and $K$ first. Its $N$ depends only on host counts and $K$, so the price $s$ and the tolerance $`\epsilon`$ are known before choosing the input laws. Suppose at that length, price and tolerance the asserted lower bound on $`D_K`$ is **strictly greater** than $`Kd+K-1`$.

* For [the selector construction](switch.md) use input price $`s_0=s`$ and gap $`\epsilon_0=\epsilon`$. This needs the assertion for mixtures.
* For [the fixed projection](fixed.md) put
```math
R=\lceil 8\epsilon^{-2}\ln(h+1)\rceil,\qquad s_0=h(Rs+2R^2+1),\qquad \epsilon_0=\epsilon/2 .
```
Then (7) costs at most $`\epsilon/2`$ extra, and only the assertion in this restricted class is needed.

For either choice there cannot exist a pair of laws supported on yes words at $a$ and no words at $`a+d`$ with $`\Delta_{s_0}\le\epsilon_0`$. It would produce the forbidden list, with no penalty for the number of middle tests. Thus there is one positive separator on the two sets of price at most
```math
T=Ls_0+2L^2,\qquad L=\lceil 8(2m+1)\epsilon_0^{-2}\rceil . \qquad (11)
```
Indeed if either set is empty a constant suffices. Otherwise minimax on point pairs against tests gives a mixture with expected drop greater than $`\epsilon_0`$ on every point pair. Independent sampling of $L$ tests misses strict vote separation on a given pair with probability at most $`\exp(-L\epsilon_0^2/2)`$ by Hoeffding. A union bound over at most $`2^{2m}`$ pairs gives one successful list. Threshold it between the largest no count and smallest yes count. This proves (11), as in the [finite cell converse](https://github.com/amcnamara/research-complexity/blob/6bd0adae4a0e566d5e123e3033f4e860345c0b7e/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-links/layers.md#two-close-weights-across-almost-the-whole-list).

Under 4 take $`K=2`$ and $`d\le(\gamma/4)\log_2 m`$. Then $`2d+1\lt\gamma\log_2 N`$ eventually, since $`N\ge m`$. Already the elementary fixed construction has $`N=O(m^4)`$. Every charge in (11) is therefore polynomial in $m$ at one fixed degree. For the direct four-law assertion 3 one can instead use (3) with $`N=\binom{8(m+2)}2`$ and no price adjustment before (11).

A heavier yes than no is handled by a weight threshold of size $`2m^2`$. For every yes weight in the desired interval AND its separators against all no weights there, then OR across yes weights. With at most $`(m+1)^2`$ pairs this is polynomial. All yes and no weights of that interval receive the proper answers under one DAG. To include hosts with inessential flags, first use the [one-copy cubic restriction](https://github.com/amcnamara/research-complexity/blob/2f96ed89f1c5a3b22b2af637fe89772e3ea0d565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/lift.md#a-pair-of-weights-already-covers-a-band) using at most $`189m`$ essential flags. An unmatchable host needs only a constant. This proves 1.

## Growing lengths

For any fixed $`0\lt\alpha\lt1`$, statement 3 can also be replaced by the assertion $`D_K\ge\gamma K\log_2 N`$ just at a specified length $`2\le K(N)\le N^{1-\alpha}`$, using the mixture model. Indeed choose the native order $`v=\lceil m^{1/\alpha}\rceil`$ in (4). Eventually $`v\ge8(m+1)`$ and $`N^\alpha\ge32(m+1)`$, so the entire length fits. If $`d\le(\gamma/3)\log_2 m`$, (4) violates that lower bound for any hard pair. Apply (11) with $`N=m^{O_\alpha(1)}`$. The implication from bands already holds for every length.

Consequently failure of the band assertion would supply, at arbitrarily high fixed price degrees and arbitrarily small inverse polynomial tolerances, lists of those lengths with $`D_K/K=o(\log N)`$ along a subsequence. To see the quantifiers, fix the price and tolerance exponents. For each positive proposed coefficient there must be arbitrarily large violating orders by the equivalence. Diagonalize over coefficients tending to zero. The forward and intervening wire tests bound any negative drift per pair below by $`-2N\epsilon`$.

Even a length $`N^{1-\alpha}`$ leaves a power gap to $`N/\log N`$. This implication neither constructs hard pairs at sublogarithmic separation unconditionally nor excludes a global argument that only works for much longer lists.
