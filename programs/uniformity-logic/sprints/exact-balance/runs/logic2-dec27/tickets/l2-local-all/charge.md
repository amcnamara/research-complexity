# Charging the all-spare lateral case

LOCAL · [definitions](reduction.md#the-profile) · [regions](regions.md) · [finite controls](charge.py) · [arithmetic](Packing.lean) · candidate

**Result.** The two outstanding profiles can be taken to be `NP-GS` and `PQ-GS`. In particular the ordinary rank-five problem in the full assigned graph class has an effective periodicity proof when only `Q-GS` among the three hard profiles differs from the nine baseline answers. The smaller profiles may vote arbitrarily. There is no bound on the number of degree-two vertices.

Work in a [region](regions.md#all-profiles-are-intrinsic-to-the-regions) of order $n$ above 46. A **mark** in this proof means a site with profile `Q-GS`. Thus *every* third site is cubic with precisely one lateral edge, and at least one fourth site is saturated. These requirements on all third sites, especially uniqueness of the lateral edge, are important below.

Let $m$ count marks and $d$ count the sites reserved for [tiny profiles](regions.md#tiny-sites-cost-less-than-half). There are at most $d/3$ tiny sites. We prove

```math
 n-2(m+d/3)\ge n/255 . \qquad (1)
```

## Sending charges

For each mark $q$ choose one saturated site $y$ in its fourth layer. Send one unit to each neighbour of $q$ starting a shortest path to $y$. These paths use distinct first branches, one per neighbour of $y$. They lie on eight-cycles in the region. Write $p$ for the number of marks choosing a cubic $y$. Total charge sent is $2m+p$.

**No recipient is a mark.** Let $s$ be one such neighbour. Relative to $s$, the point $y$ is in layer three. If $s$ is a mark, $y$ must have a lateral partner $x$. This must be the third site of a different path from $q$ to $y$, since the path via $s$ gives a second site of $s$. But then the parent of $x$ in the tree from $q$ is also a third site of $s$, reached through $q$ and the other branch. Thus $x$ has two lateral neighbours relative to $s$, impossible.

**At most two units arrive at a site.** Here is a local proof. Suppose $o$ receives three, hence has three marked neighbours $u_i$ indexed by the three branches $i$. Relative to $o$ denote the second and third sets in that branch by $B_i,C_i$. Every site of $B_j$ is cubic, being a third site of $u_i$ for $i$ distinct from $j$.

Each parent in $B_j$ has exactly one child touching $C_i$, for every other $i$. Indeed it needs exactly one lateral neighbour relative to $u_i$. The children at distance three from $u_i$ are precisely those touching $C_i$. A path of length three to such a child must go via $B_i,C_i$, since the child is at distance three from $o$. The edges across two third sets form a matching by girth. Consequently the three numbers $`|B_i|`$ are equal to a common $`b\in\{1,2\}`$. Each $C_i$ has $2b$ members.

Call a third site with two lateral edges a double, relative to $o$. Each sibling pair either consists of two sites with one lateral edge each or consists of a double and a site with none. Every site with a lateral edge is cubic since it is a third site of another marked neighbour of $o$. Two doubles cannot be adjacent. If they were, each would touch the remaining branch and be a third site of its marked neighbour. Their mutual edge and their respective parents already in that layer give two lateral neighbours apiece. In particular, if one branch has two doubles, both other branches have none. Indeed on either matching all $b=2$ edges already have a double at one end.

Let $D_i$ consist of the fourth sites of $o$ reached from $C_i$. The third layer of $u_i$ consists of the other two second sets, the sites in the other third sets touching $C_i$, and $D_i$. The first two groups are already paired to each other laterally. Consequently $D_i$ consists of cubic sites paired to each other by lateral edges for $u_i$. Each takes one incidence from $C_i$ by girth. If $l_i$ members of $C_i$ have degree two, then

```math
 |D_i|=2b-l_i .
```

In fact the $2b$ third sites provide $`4b-l_i`$ forward slots, of which $2b$ are lateral. Thus $l_i$ is even, and if positive then it equals two and the branch has two doubles.

A site shared between $D_i,D_j$ needs two incident edges from the respective third sets. Its last edge must therefore supply its pairing in **both** sets. Thus the intersection consists of shared pairs of two adjacent sites, each having one neighbour in each of $C_i,C_j$. No site can lie in three sets. There are at most two shared pairs in total. Three pairs would exhaust all the sets, each of size at most four. Then every fourth site has all three edges accounted for, closing the whole component within the four-ball.

For $u_i$ to send to $o$, the selected saturated site must be a point $y$ of $C_j$ for some other branch $j$, on a path through $o,u_j$ and a parent in $B_j$. It cannot touch $C_i$, or it would be at distance three from $u_i$. It has at most one lateral neighbour, and if it has one then it is cubic. Thus it uses at least one edge into $D_j$. Each such edge must go into $`D_i\cap D_j`$ because its other endpoint must be at distance three from $u_i$. We have proved that the sending choice needs a shared pair between $i,j$.

Under the supposition of three senders we may exclude any degree-two third site. For if there is one in branch $j$, that branch has two doubles and the others have none. A target for $u_j$ in either other branch must then have one lateral edge, going to the remaining branch since it cannot touch $C_j$. The partner would have to touch $C_j$ to be a third site of $u_j$, requiring a double in that remaining branch. This is impossible.

The three choices require two distinct branch pairs, since one pair could only serve its two branches. With at most two shared pairs there is exactly one for each required branch pair. Three choices on two edges of a three-vertex path must use one edge in both directions. Say $u_i$ targets $C_j$ and $u_j$ targets $C_i$. Each target is cubic and can touch just one endpoint of the unique shared pair, by girth. Thus each also needs a lateral edge to a double in the third branch $k$, by the same partner argument. If these doubles coincide, the targets are joined both by a two-step path and by a path of at most three through the shared pair, impossible. Two distinct doubles in branch $k$ preclude a sending choice for $u_k$ as above. This finishes the contradiction.

## Finding the strict margin

Call an unmarked site deficient if it has at most one marked neighbour. Let $z$ count such sites in the region. Every reserved site is unmarked and has **zero** marked neighbours. In a long string of five or six degree-two sites, each site and each cubic end has a degree-two vertex at distance three, except possibly the middle of a five-string, which is itself tiny when the string is reserved. For the cubic tiny reservation the centre is tiny, and each of its first and second sites has a degree-two site at distance three via another arm. These are all the neighbours that matter for the reservations. Thus $`z\ge d`$, with one further unit of unused capacity at each reserved site. Counting all receipts gives

```math
 2m+p\le2(n-m)-z-d. \qquad (2)
```

We next show that every mark $q$ with a chosen degree-two $y$ has a deficient site at distance two, three or four in the same region.

First consider two adjacent marks $v,s$. As in the three-sender proof, relative to $v$ each second site outside the branch via $s$ is cubic, and exactly one of its two children touches the third set in the branch via $s$. The remaining child needs a lateral partner, so there have to be two other branches. Thus $v$ and by symmetry $s$ are cubic. Those two other branches have the same number $b$ of second sites, since their remaining children pair across. The third set through $s$ has size $2b$, by counting its matching partners outside that branch. In particular, if one of the two second sites through $s$ has degree two, this size is less than four. Then $b=1$ and both neighbours of $v$ other than $s$ have degree two.

Write one of the paths to the chosen degree-two site as $`q,a,w,x,y`$. At **any** vertex at distance two from $y$ only the neighbour toward $y$ can be a mark, since all other neighbours see degree two at distance three. If $w$ is unmarked we have the desired deficient site. If $w$ is marked, then $x$ cannot also be marked. Otherwise apply the adjacent-mark observation at $w,x$ with $y$ at distance two through $x$. It forces $w$ cubic with both other neighbours of degree two. But besides $a,x$ it has another child at distance three from $q$, necessarily cubic.

Apply this on both paths. If neither has yet supplied a deficient site, the two neighbours of $y$ are unmarked. Thus $y$ itself suffices unless it is marked. In that last case let $t$ be the lateral partner of $x$ relative to $q$. It is cubic. It cannot be marked, since otherwise the three neighbours $`w,t,y`$ of $x$ are marks and the equal branch sizes in the three-neighbour calculation force their degrees equal. But $y$ has degree two and $t$ is cubic. Now $t$ is unmarked at distance two from $y$, hence deficient. It lies on a seven-cycle through $q$.

At most $`6+12+24=42`$ different marks could charge the same deficient site this way. Thus $`m\le p+42z`$. Putting $`u=m+d/3`$, the bounds give

```math
 2(n-2u)\ge p+z-d/3\ge p+2z/3,\qquad
 u\le p+127z/3 .
```

Hence $`127(n-2u)\ge u`$, proving (1).

## Decisions and remaining cost

Orient the answers by `N-G` as in [the order proof](reduction.md#a-strict-majority-at-the-prescribed-order). Whenever there is dissent on another of the nine profiles that proof already applies. Otherwise let $e$ count dissenting sites among `NP-GS` and `PQ-GS` in the region. Every other dissenter is tiny or `Q-GS`. Thus the true negative count $w$ satisfies

```math
 n-2w\ge n/255-2e . \qquad (3)
```

In particular if $e=0$ throughout in the strata still in question, test regions through 510. A negative one supplies the [strict majority and corrections](regions.md#the-budget-and-the-decision). If none exists then every region above 510 has score greater than two and cannot occur in a balanced graph after [handling isolates](reduction.md#a-strict-majority-at-the-prescribed-order). The [bounded component construction](regions.md#a-bounded-component-construction-at-exactly-the-old-order) gives an effective Presburger decision. The same argument with a bound based on $e$ gives a linear same-order replacement bound in one plus the total such $e$ on large regions, by summing (3) after the test through 46. The constant accounts for the strict majority alternative.

**Uniform host extension.** For all votes at once count both profiles toward $e$ irrespective of the answer. For fixed rational $`0\lt\lambda\le1`$ and $`K\ge0`$, permit each region above 46 to satisfy **either** [the earlier weighted budget](regions.md#the-budget-and-the-decision) **or** the condition

```math
 2e\le (1-\lambda)n/255+K.
```

The choice can vary by region. On either side the score is at least $`\lambda n/255-K`$ when the nine answers agree. Test through $`\max(46,\lfloor255(2+K)/\lambda\rfloor)`$. All smaller correction graphs used in the region proof have regions of order at most 46. Both conditions are intrinsic. The entire proof there works within this union of permitted regions. One can also take just the second test and admit all regions through 46. The [width criterion](support.md#a-host-condition-with-a-complete-decision) contains these inputs for a sufficiently large computable grid size by applying (3) with all exceptional sites dissenting.

There is no proof here that the remaining two profiles together with the already charged sites always leave positive margin. In particular, when a third site may have two lateral partners, the argument that no charge goes to another mark fails.

## Verification

The proof above uses no exhaustive computation. In [the replay](charge.py), `layers_at_three` independently tabulates the necessary sibling matchings at a putative recipient of three charges. At each parent the child touching the first other branch may be fixed by swapping siblings. Choose the same or the other child for the second other branch and both matching permutations where applicable. Reject adjacent doubles. For $b=1,2$ this leaves 4 and 136 labelled choices respectively. The remaining tests permit any even number of degree-two isolated terminals and any counts of shared pairs within the capacities, excluding complete exhaustion. A cubic target with no lateral needs two different pairs. A lateral target needs a double as partner. Two opposite choices cannot use the same double across a single shared pair. These overestimates admit at most two senders. Separately the replay checks the charge and deficiency tests on the mixed degree-two example of order 32 and 1,848 presentations obtained by [the local enumeration](packing.md#finite-proof-of-the-local-step) using exactly one lateral per terminal, with missing fourth-layer degrees capped. Run `python3 -B charge.py` with assertions enabled.

[AllVotes.charge](Packing.lean) checks the numerical implication through (3), with propositional extensionality and quotient soundness. The nonnegative integer hypotheses are the receipt, deficiency, reservation and vote inequalities. This does not formalize the graph proof.
