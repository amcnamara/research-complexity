# A sufficient condition for an obstruction to every repair

This is a **conditional** negative answer. The assumption is a single-block monotone size problem. It does not involve cliques, owners, shared inputs, pins or repairs. The missing part is the lower bound with the following extra restriction on positive witnesses.

## Seed condition

For $`d=4^r`$ let $`\mathcal M`$ be a family of nonempty subsets of the $d$ flag indices. Let $E$ be monotone, reject zero and have monotone size $`2^{o(d)}`$. Require linear-size Boolean verifiers of membership of a word in $`\mathcal M`$ and of $`E(U)=1`$, allowing auxiliary guesses, with fan-in two and arbitrary fan-out. View a word as a bit vector or its support. Require
```math
E(U)=0\quad\Longrightarrow\quad |\{M\in\mathcal M:|M\setminus U|\le1\}|\le 1 . \qquad (1)
```
The additional premise would be exponential monotone size $`2^{\Omega(d)}`$ for
```math
f(X)=E(X)\ \lor\ \bigvee_{M\in\mathcal M}[M\subseteq X]. \qquad (2)
```
Here and below size counts binary AND and OR gates with constants and sharing free. For example take $`E(X)=[|X|\ge h]`$. A sufficient condition for (1) is $`|M\cup M'|\ge h+2`$ for distinct words. The threshold has linear Boolean size by binary addition and polynomial monotone size. Large Hamming distance for constant-weight words can give this union bound. No hardness of that example is assumed as a known fact.

**Implication.** If such seeds exist for all sufficiently large $r$, the repeated-label repair statement is false. Every original label in the construction has at most two occurrences. If only essential labels are wanted, inessential input positions in (2) can first be set to zero. Restrict $E$ and discard all words meeting those positions. Property (1) persists. In the layout below keep the available indices with their old numbering, make no requests on discarded indices, and set their edges to zero. The number of essential labels is still linear by the monotone DNF upper bound. Infinitely many lengths suffice for a subsequence obstruction.

## Preselecting addresses

Each owner will use two occurrences of its index $i$, a primary in the [access layout](access.md) and a dispersed matching edge $`y_{b,i}=L_i R_{b\oplus i}`$ as in [the loss example](loss.md). Before defining the coloring, list the following families of words.

For any owner, allow any pins on its own pairs of occurrences and any subset of its labels to be available on a slice. Give every other live label of this owner value zero on the slice. Write $P$ for the indices of primary ones and $R$ for the primary positions that still read a variable on the slice. For a word $M$ and an index $`j\in M`$ define
```math
K=(M\setminus\{j\})\cap R .
```
List one family per such local choice, index and type below. It consists of all words containing $j$ such that $`M\setminus\{j\}\subseteq P\cup K`$ and the indicated tests hold.

| Type | Status at $j$ | Set $X$ of live labels of this owner | Condition |
|---|---|---|---|
| Zero | Primary variable on slice, dispersed fixed zero | $`K\cup\{j\}`$ | $`E(P\cup K\cup\{j\})=0`$ |
| Bypass | Primary outside $P$, dispersed fixed one | $K$ | $`E(P\cup K)=0`$ |
| Split | Primary outside $`P\cup R`$, dispersed variable on slice | $`K\cup\{j\}`$ | $`E(P\cup K)=0`$ |

The third row allows the primary to be pinned to zero. In that row supplying label $j$ does not turn on its primary. These tests do not use the coloring, the eventual global minterms or the availability of any foreign requests. All choices together give $`2^{O(d)}`$ families. By the [address lemma](color.md) one linear-size Boolean circuit $H$ maps each family of at least $`2^{C\sqrt d}`$ distinct words onto **every** triple $`(j,a,t)`$ of indices from zero to $`d-1`$, for a fixed $C$. This is where it matters that color is a function of the support itself, independent of any auxiliary witness of the membership verifier.

## Native graph

Give each of the $d$ owners the same seed, on disjoint flags. An easy certificate of $b$ guesses $U$ with $`E(U)=1`$ and reads every primary flag in $U$, using no auxiliary center except the dummy and no dispersed read. Thus on any pins these certificates realize exactly $E$ on the actual primary vector, by monotonicity.

Otherwise guess $`M\in\mathcal M`$ and compute $`H(M)=(j,a,t)`$. If $`j\notin M`$ just read the primary flags of $M$. If $`j\in M`$ allow these alternatives.

* Read the primary flags of $M$ and the dispersed occurrence at $j$.
* Read the primary flags of $M$ and the foreign primary $`x_{a,t}`$.
* Read the primary flags of $`M\setminus\{j\}`$, the dispersed occurrence at $j$ and the same foreign primary.

Either foreign alternative requires [access condition (1)](access.md) for $a,b$ and the slot of $t$. The first alternative has no foreign requirement. When the two occurrences of each flag are tied, these rules compute exactly the OR of (2), including on inputs with several passing blocks.

Use the center and leaf parts of the access layout and two dispersed parts with dummies. The owner index is guessed in binary. There is no additional variable-bearing selector. The tests, expansion of $j$ into a one-hot vector, omission at $j$ and all comparison parts use $`O(d)`$ further vertices by the same gate-row construction as in [the loss example](loss.md). The cap and padding are identical there, giving $`d=\Theta(v)`$, threshold $`\lceil v/2\rceil`$, and the full $`\binom v2`$ native input count. There are $`2d^2`$ variable edges before any optional deletion of inessential labels. The only randomness was in proving existence of $H$ before building the graph.

## Why any proposed hard group provides a large prelisted family

Suppose arbitrary additional pins and regrouping yield at least $`\alpha d`$ disjoint hard groups, each needing $`2^{\beta d}`$ monotone gates and each with a vertex set of size $`o(d)`$ meeting the remaining occurrences of its labels. As before the groups must reject zero. Even if the coverage requirement concerns only essential labels, drop inessential ones from the groups by evaluating at zero. All chosen global minterms are unchanged.

On a group slice the easy certificates together have monotone cost $`2^{o(d)}`$. So at least $`2^{\beta d/2}`$ minterms there must lack an easy certificate, for large $d$. Otherwise adding their DNFs suffices. Choose one successful word certificate per such minterm. The number of these minterms involving fewer than $`\eta d`$ live **primary** flags of their chosen owner is bounded by
```math
d^{O(1)}\sum_{i\le\eta d}\binom di .
```
Indeed there is at most one extra dispersed label and one foreign label per certificate, and a minterm is exactly the live support of its successful certificate. For small fixed $`\eta\gt0`$ this count is below $`2^{\beta d/3}`$. Hence some owner $b$ of certificates in this group supplies exponentially many remaining minterms, with exponentially many distinct underlying words. Each word can give at most three live supports for a fixed owner.

Use $P,R$ for that owner and group, and take any such minterm $D$ with word $M$. Let $`V=P\cup(M\cap R)`$. All but at most one position of $M$ have their primaries on at $D$. The actual primary set there loses for $E$, since $D$ has no easy certificate.

* If some position of $M$ has its primary off at $D$, it must be the omitted index in the third alternative. Its dispersed read succeeds. When fixed one this is the bypass row. When live the label belongs to the slice and its primary must be pinned zero, giving the split row. The primary input for these rows is exactly $`P\cup K`$.
* Otherwise $`E(V)=0`$. At least $`\eta d`$ primary positions of $M$ are live in the group. At most $`o(d)`$ of those positions have a live dispersed copy because those pairs form a matching. Pick one of the others as $j$, regardless of the actual color of $M$. A fixed zero gives the zero row. A fixed one gives the bypass row, using monotonicity of $E$ upon removing $j$.

Consequently for one type and index the prelisted family has exponentially many distinct words. It is important that **membership** in the family is determined by the local statuses alone. The large set of words originally chosen from minterms merely proves the cardinality bound. We may now use any word in the larger prelisted family of that type and index, including one that did not supply any of the chosen minterms.

Keep this owner for the group and specify at least $`\eta d`$ of its primary flags in one of those large minterms. They are in the group and each singleton loses globally. Each owner can represent at most $`1/\eta`$ groups. Choose distinct representatives for at least $`\alpha\eta d`$ groups by keeping one group per represented owner.

## A mixed minterm cannot be avoided

By the [access lemma](access.md) there are two representatives $a,b$ in different hard groups with $b$ able to read a specified primary flag $`x_{a,t}`$ of $a$. Use the prelisted large family of $b$ with its index $j$. Choose a word in it with color $`(j,a,t)`$. Supply its row's set $X$ on the group of $b$ and no other labels. Every label in $X$ belongs to that group. The actual primary input of $b$ is a losing input $U$ for $E$, and $`|M\setminus U|\le1`$. By (1) the only potentially successful word of $b$ is $M$, **even allowing one omitted primary**.

For the zero row the ordinary alternative fails on the dispersed zero. For the other two rows it fails on the missing primary. Neither mixed alternative succeeds yet. Adding just $`x_{a,t}`$ permits the second alternative for the zero row and the third for the other rows.

There is one subtlety. Another owner could in principle win already on a singleton of $X$ if that primary was used as a helper for a certificate whose other demands are all fixed to one. To exclude this, remove from the slice of $b$ all labels whose singleton wins, **before** selecting the large family. This is one of the allowed subsets in the prelisting. It removes none of the counted large minterms, since any minterm containing a winning singleton is that singleton. Equivalently, the entire preceding counting argument uses that restriction for its large minterms, while the singletons themselves cost only a polynomial number of gates to restore. Thus on $X$ every other owner sees at most one live true flag with a losing singleton or no true flag at all. No such owner can win. The added flag's singleton also loses by its choice in a large minterm.

We have a losing set in one group and a losing singleton in another whose union wins. This contradicts the exact OR on disjoint groups, or equivalently forces a minterm crossing the groups. The small vertex sets were chosen by the proposed repair. No fixed sets entered the contradiction.

**Status.** This reduces the obstruction to (1) and hardness of (2) with the stated short verifiers. Conversely a general positive repair theorem would rule out that combination. Sparse matching hardness by itself gives no such conclusion. For instance on a graph with two independent alternating cycles, many completions can induce the same support after pinning their edges to one. The address lemma alone produces a word of a chosen color among those completions, whereas the test on $X$ needs to exclude every other accepting word. Condition (1) is precisely the extra step used here.
