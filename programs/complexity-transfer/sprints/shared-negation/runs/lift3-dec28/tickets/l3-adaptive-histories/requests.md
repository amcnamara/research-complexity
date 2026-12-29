# One shared input can require both histories

Consider the [ordered split host](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds) with $P=16v$ and first-core singleton charge. Use the [actual disagreement](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/residual.md) $Z$ and the [common parity tests](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-varying-reads/chains.md#the-common-test-family). The following is an adverse test of merging two proofs of the same producer after the same NOT substitution. We ask for a high proof on the mixed mask that uses only one past history, or almost that few past doubles. We allow a completely different proof of that gate after mixing.

## Same gate, opposite requests

In the fresh copy reserve $d m$ edges of **one matching**, in $d$ groups of $m$ edges. In the old copy reserve $t d m$ distinct information leaves, $t$ per edge. Here $`d,t\ge1`$ and $`m\ge2`$. Use enough positions to fit these sets. Take all other information bits zero. For an address $`x\in[m]^d`$, only the fresh bits in the reserved matching vary. In group $i$ set the bit at $`x_i`$ to zero and all other bits to one. Both ordinary endpoints carry that bit, and the common parity is $d(m-1)$ modulo two. Start the old copy with the all-zero information word.

The history $`A_x`$ doubles precisely the old leaves for the $d$ selected addresses, at cost $td$. The old leaves remain consistent with the all-zero choice. For an edge $e$ let $`B_e`$ be the AND of the **two raw tuple ports at each of its** $t$ old leaves. Write $`p_{e,L},p_{e,R}`$ for the one-valued tuple ports at the two fresh ordinary endpoints. Use

```math
 D_L=\bigwedge_e (B_e\lor p_{e,L}),\qquad
 D_R=\bigwedge_e (B_e\lor p_{e,R}),\qquad
 D=D_L\land D_R .
```

Compute each $`B_e`$ once and use its same wire at both clauses. This costs $(2t+3)dm-1$ physical binary gates including $D$. All donors have $D=1$. At each group the two clauses at the selected address must use the **same** $`B_e`$. Both corresponding one-valued endpoint ports are absent. Every other supplier is low. There are $`m^d`$ different minimum old supports with identical top producer and identical two children. The displayed high proof uses $2d(m-1)$ ordinary leaves and $4td$ old raw leaves by occurrences. Exactly $2td$ distinct old tuple ports suffice.

Take $`D_L`$ from $x$ and $`D_R`$ from $y$. Put $`l=|\{i:x_i\ne y_i\}|`$. For every differing group, pin the left endpoint at $`x_i`$ to zero and the right endpoint at $`y_i`$ to zero. At all other fresh leaves take the union. In particular the opposite endpoints of these two edges and the two information leaves are doubled. This is the [center splice](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/splice.md#two-donors-and-one-common-equation) with the two addresses zero at the center in every differing group. Both flip sets have size $l$, the sets are disjoint, and the selected edges of the matching have separated left and right pieces. Omitted occurrences are allowed. The fresh cost on the mixed mask is $4l$, or $6l$ to take the entire union above it.

For odd $l$, summing the common equation and the $2l$ pinned equations gives an odd contradiction. Each changed information bit cancels and exactly $l$ selected pins change relative to the first donor. The [common table construction](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-total-reads/residual.md#the-negative-test) puts this mask in the negative closure even if all old leaves are doubled. For even $l$, use the center on the fresh copy and zero on the old copy to obtain a positive. All regional answers stay fixed, including the private unit obstructions, and exterior padding is unrestricted as there. These are claims about the actual residual signs.

On this mixed mask, **any** proof of $D=1$ requires the supplier at both addresses of every differing group and at the common address in every other group. Those are precisely the absent one-valued endpoint demands. Conversely these suppliers suffice. The exact minimum is

```math
 |A_x\cup A_y|=t(d+l)
```

old doubles. This remains true allowing arbitrary other old doubles. With this minimum the displayed proof again has $4td$ old raw occurrences, now on $2t(d+l)$ distinct ports, and $2d(m-1)$ ordinary occurrences. Thus for odd $d$ and two words differing everywhere the entire doubled past is necessary. Taking $t$ large makes the extra old cost arbitrarily large compared with the $4l$ fresh doubles. At a single differing group the left and right pieces ask for different shared suppliers. Replacing both by an arbitrary high proof at their common ancestor would need both just the same.

## How many labels allow a small merge?

For any rule partitioning these donors into labels, require that every odd-distance pair with the same label permit a high proof of $D$ on this splice with at most $td+t h$ old doubles, $`0\le h\lt d`$. Thus all odd distances in a label are at most $h$. Greedily retain words, deleting the ball of radius $h$ about each retained word. Among the retained words every distance is even. Encode a word by its $d$ selected edges on the $dm$-element set. The one-sided set difference is the word distance. By the [intersection argument](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-varying-reads/chains.md#density-and-iteration), one label has size at most

```math
 (1+dm)^{\lfloor d/2\rfloor}
 \sum_{j=0}^h\binom dj(m-1)^j .
```

The argument uses the diagonal product of one-sided differences minus the nonzero even roots. It permits all even distances. For $`h\le d/4`$, $d$ growing polylogarithmically and $`m=\lfloor P^{1/10}\rfloor`$, we need at least $`m^{d/4-o(d)}`$ labels. Indeed the sum is at most $`2^d m^h`$ and there are $`m^d`$ donors. This excludes any fixed polynomial number of labels in this test. For $h=0$ taking each successive pair of coordinates equal and fixing the last if needed gives $`m^{\lfloor d/2\rfloor}`$ words with only even distances. This explains the half exponent.

There is a stronger cost for a rule demanding one **past setting** for a whole class, even without mixing. With budget $td$, a past setting makes $D$ high on a singleton fresh donor only if it is exactly that donor's address history. In particular a rectangle of high pairs of fresh words and past settings contains at most one diagonal pair $`(x,A_x)`$. This explains why a count of physical root names alone cannot give a small rectangle cover.

## Activating the same input repeatedly

Take a positive integer $`h_0`$ and $`2^{h_0}-1`$ separate exterior padding ports. Along a chain turn them on in order, keeping all other test choices fixed. Let $a$ be the length of the occupied prefix. Compute the positive thresholds $`U_j=[a\ge j]`$ by successive ANDs. Obtain the complemented binary digits $`z_i`$ of $a$, most significant first, by one NOT each on the following inputs

```math
 \bigvee_{j:\,j_i=1}
 \left(U_j\land\bigwedge_{b\lt i:\,j_b=0}z_b\right).
```

Here $j$ ranges over positive ranks below $`2^{h_0}`$. At $`j\le a`$, an earlier unequal prefix first has $`j_b=0`$ and $`a_b=1`$, killing that term. With matching earlier digits $`j_i=1`$ requires $`a_i=1`$, and $j=a$ suffices when it is one. This proves the formula on the whole cube. The rank computation costs $`O(h_0 2^{h_0})`$ binary gates and $`h_0`$ NOTs.

Use two additional physical NOTs with outputs

```math
 b_1=\neg(z_{h_0}\land D),\qquad b_2=\neg b_1 .
```

At even ranks a donor has $`(b_1,b_2)=(0,1)`$. Its upstream zero requires the high proof just priced and one use of the last digit. The rank inputs require no designated ordinary reads. On an odd splice at the same even rank, removing even one required old double makes $`b_1`$ rise and $`b_2`$ drop. With all required doubles present the original word is restored. At odd ranks every donor has $(1,0)$, with no high input proof needed for $`b_1`$. On a coherent chain the same two physical gates switch at every step. Both producer identity and its ordered cofactor at any fixed active rank agree across donors. The extra exterior bits used to pad a splice are disjoint from the reserved prefix. Consecutive central weights with room for $`2td+6d+2^{h_0}`$ additions suffice. One can start each such test with any chosen prefix length using the same padding positions across all its donors.

For example choose odd $d$ of order $`\log_2 P`$, $t=d$, $m$ as above and $`2^{h_0}`$ of order $d$. Both reservations fit the prior placement with $`n=\Theta(P^{1/4})`$ ordinary positions per copy. The extra equipment uses $o(P)$ gates with $`O(\log_2\log_2 P)`$ NOTs. Even the number of distinct donor supports is superpolynomial. The common gates do not pay separately for them.

## Full-circuit control and limit

To test the supply cost on a single correct implementation, use the [reviewed full separator](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-windows/review.md) $F$ once, and return

```math
 (F\land b_1)\lor(F\land b_2).
```

This costs three further gates. The total is $`O(P^6)`$ and at most $`\lceil\log_2 P\rceil-17+h_0+2`$ NOTs in the displayed regime. It fits the literal $`P^8`$ cap. Both branches are necessary with these wires held fixed. The correct answer on the mixed negative, including when $D$ passes, comes from $F$. The same holds on the [external path negative](https://github.com/amcnamara/research-complexity/blob/ad6a8c4cac02ad1c803f3486f1c0b7098a2b740f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-varying-reads/observations.md#first-challenge-on-the-actual-masks), which can be installed disjointly and which $D$ misses on a donor with the exterior link reversed. Replacing the whole output by $F$ deletes the auxiliary computation.

This is a tight obstruction to **preserving the given high obligations** for arbitrary addressed histories by gate equality or a small label alone. It is not a lower bound on every implementation. Nor do these donors force the exponential recurrence in the earlier theorem. They are a special subset, and the histories need not be the ones chosen by an adaptive proof of progress. A lower argument must be able to select different histories or charge the demands that actually disagree.
