# How far the probability estimates can go

The [previous (13) and (14)](https://github.com/amcnamara/research-complexity/blob/48d53f07b999a61fd8c664b6237402c3bf741ce0/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-common-box/distribution.md#rare-exceptions-for-every-list) alone lose a factor essentially linear in $t$ on the product term. This is a quantitative obstruction to using just those estimates. We compare three cases on [the same promise (11)](tags.md#which-points-and-prices).

1. There are affordable genuine unit-gap lists at the stated source charge.
2. With that budget, each of $t$ graphs can satisfy both probability estimates, admit cheap corrections and have a free ordering wire, yet together leave only cheap eligible products.
3. Actually causing the indicated exceptions by any collection of unit-gap lists costs much more. The distinction persists if each prescribed graph is given an inexpensive circuit testing its pairs in the second construction below.

The graphs in item 2 **replace** the rule $`B_i\le b g_i`$. No such replacement is permitted in the ticket inequality itself.

## Parameters and a genuine price for comparison

Use the notation of [the tagged bit](tags.md). Take a sequence with $`M/a`$ growing faster than every polynomial in $d$, with $`a=S_1(H)+1`$. The [earlier interval argument](https://github.com/amcnamara/research-complexity/blob/a33ddcf932b8f380013be616967ee01561fd107b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse/tags.md#a-sequence-on-which-the-losses-diverge) supplies such a sequence using the [dense matching lower bound, Theorem 1](https://arxiv.org/pdf/2507.16105v2#page=1) and polynomial ordinary circuits. In brief, split the ordered weight layers of matching into halves down to single layers. A clipped parent is computable at one NOT for the sum of the two child positive sizes plus polynomial overhead, by masking the lower child below the split. A single layer admits polynomial positive size using the other bits to recover opposite literals there. Adding a common polynomial floor to the sizes and following the larger child, some parent-child ratio is superpolynomial by telescoping over logarithmic depth. That parent gives the required $h$ because the two child sizes bound its one-NOT cost. Adding the tags costs $`O(d)`$. This use of the dense theorem gives a **ratio**, with no polynomial upper bound required on the one-NOT price itself.

Set $`b=1`$, $`N=L/2=|U|=|V|`$ and

```math
r=\lfloor(M/a)^{1/8}\rfloor,\qquad
t=2kr .
```

Take as budget per graph $P$ the actual price of the [list in (12) of the earlier tag experiment](https://github.com/amcnamara/research-complexity/blob/7c6110c78ed9f30bf3b3d58cc8c5a6253526890b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-reverse-box/tags.md#a-cheap-unit-solution-on-the-split). That construction applies to **any** balanced signs. It uses the two rails for signed Walsh characters and row selection. There is a unit gap on (11), and the extra uniform character with a fair sign gives $`B\ge\sqrt{L/I}/4`$ throughout, where $I$ is the largest power of two at most $a$. This exceeds one eventually. Thus $t$ repetitions are genuine affordable lists with no exceptions and $`R=M`$. Including all source charges, their price satisfies

```math
P=O(d^{7/2}\sqrt{a(M+1)}),\qquad
T=2tP=O(d^{9/2}M/r^3)=o(M/t^2).
\qquad (17)
```

In particular these prices are below the direct $`2^n`$ threshold on the tagged raw length. The count $t$ grows faster than every polynomial in $n$.

## Matchings as a test of the estimates

Choose $r$ perfect matchings from $U$ to $V$. Split each into $`2k`$ partial matchings according to one rail high at the winning tag and low at the losing tag, choosing the first such rail. Reserve empty parts too. A graph in this test joins the **entire** block of each tag pair in its partial matching. All graphs are fixed before selecting a product. Call the largest separator price over products avoiding all these edges $`\widehat R`$.

Here is what each graph permits with the indicated budget.

* The designated rail strictly orders its edges. Direct edges toward winners, for example. At a losing center, its matched winning tag can be recognized by an AND of $k$ high rails. This accepts all its neighbors and rejects all losers. At an unmatched center take zero. Reversing directions uses the clause excluding a matched losing tag. These are genuine one-sided positive corrections on (11), with no shared preparation needed.
* For any set $S$ of centers on one side the opposite mass reached is at most $`|S|/N`$ on the distributions of [the tagged estimate](tags.md#the-previous-distribution-estimates-on-the-same-table). Independence and uniform tags give union probability at most $`r/N`$. These satisfy the previous (13) and (14) with room to spare, since $`N\ge M+1`$ and $`P\ge1`$. The distributions also satisfy the directed circuit comparison proved there.
* The lower bound in (18) below holds for **every** choice of these matchings. In [the bounded degree argument (3)](bound.md#separating-with-bounded-degree-on-just-one-side), put whole winning tags into bins and colors. Each losing tag has at most $r$ neighboring tags. In (4) use only the tag rails, since the unique possible neighboring tag always differs on some high rail. Each query is for the full base sets at the indicated tags, hence costs at most $`\widehat R`$. The completed circuit works on (11).

One can choose the matchings so that

```math
\frac{M}{O(d^4 r)}\le \widehat R+1,\qquad
\widehat R\le O(d^7 M/r).
\qquad (18)
```

Indeed choose the matchings uniformly and independently. For two specified $q$-sets of tags the probability of no edge between them in all matchings is at most $`\exp(-rq^2/N)`$, by sampling without replacement in each matching. With natural logarithm and $`q=\lceil 6N\log(r)/r\rceil`$, the union bound

```math
\binom Nq^2\exp(-rq^2/N)
\le\exp\left(q(2\log(eN/q)-rq/N)\right)\lt1
```

holds for large $r$. Thus on any avoiding product one tag projection has fewer than $q$ tags. List these by their tag minterms on the winning side or exclusion clauses on the losing side for $`O(kq)`$ gates. This proves the upper bound using $`N=O(d^5 M)`$ and $`\log r=O(d)`$. See [Axenovich, Sereni, Snyder and Weber, Theorem 1.2](https://arxiv.org/pdf/2002.10930#page=2) for the related bipartite independence bound. Here we use a union of matchings to control each list separately.

Consequently even $`M\le\mathrm{poly}(d)(T+t^{1-\epsilon}\widehat R)`$ fails for any fixed $`\epsilon\gt0`$ in this relaxation. The linear factor on $R$ in [the real bound (2)](bound.md#model-and-estimate) is sharp up to length factors **for arguments using these graph properties alone**.

## Keeping a short description of the pairs

There is a second test that also admits a cheap relation on two words. On all $L$ valid words viewed as a binary vector space, take $r$ shifts $`s_j`$. For each shift use the partial matching $`u\in U`$ to $`u+s_j`$ when this lies in $V$. Split by rail as before. Given a nonzero shift the differing positions are fixed. On a fixed first differing position use the rail high at $u$. For a specified part the relation on (11) can be tested with $`O(k)`$ gates on the two tags by checking all coordinates for the specified equalities or differences and the designated rail. A zero shift gives empty parts. Both literals are available on valid tags, even if the second input consists of formal complements. This tests just the prescribed forward graph. It has no obligation to vanish on reversed pairs.

Choose the shifts so every nonconstant character $`\chi`$ has $`|r^{-1}\sum_j\chi(s_j)|\le\delta=\sqrt{6\log(L)/r}`$. Uniform independent shifts suffice by Hoeffding and a union bound. This is the elementary binary case of [Alon and Roichman's random Cayley graph method](https://doi.org/10.1002/rsa.3240050203). Averaging translates preserves constants and acts by the indicated scalars on the other orthogonal characters. For any two tag sets of densities $`\alpha,\beta`$ among all tags, the fraction of hits from a uniform starting tag and a uniform shift index is at least

```math
\alpha\beta-\delta\sqrt{\alpha\beta},
```

by separating the constant terms and applying Cauchy–Schwarz. Thus a product avoiding all edges has one tag projection of size at most $`\delta L`$, giving $`\widehat R=O(k\delta L)`$. This still loses a superpolynomial factor. The short circuit for membership in the graph alone does not remedy the probability argument.

## The cost of actually causing these exceptions

For either construction, any family of actual lists whose exception union contains all the prescribed blocks costs

```math
(1+b)\sum_i T_i\ge\Omega(M/d^6).
\qquad (19)
```

Indeed otherwise [the actual block estimate](tags.md#the-result-for-actual-lists) would leave at least $`3L/8`$ tags of each sign and no fully covered block among those tags. For the first experiment even one perfect matching contradicts this. For the second use $`\delta\lt3/8`$ and the hit estimate. This allows many new lists, changes of every gate, and different lists witnessing different points of a single block. The low budget (17) cannot pay (19).

For comparison, one can realize each indicated graph exactly with a higher price at $`b=1`$. Assign a common key to each matched pair and a private key to each unmatched tag. Use the exact positive $H$ with weight one. For every key bit include both signs with weight two each, computed by positive lookup on the paired rails and the same validity wrapper as $H$. On (11) the gap is one and $B$ is twice the Hamming distance of the keys. Computing one sign by listing its tags costs $`O(kL)`$ gates, so the price per list is at most $`a+S_0(H)+O(k(a+kL))`$. The exact atom alone costs at least $M$. The high-price construction gives no violation.

Thus the probability test fails quantitatively even in the intermediate regime with the original source charged in the comparison price. The obstruction is to **forgetting how exceptions are realized**. It leaves the full question open when exception patterns can vary inside a block or a full total bit has no such tag structure.
