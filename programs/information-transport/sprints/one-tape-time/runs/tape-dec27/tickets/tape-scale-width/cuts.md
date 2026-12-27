# Two cheap cuts can require expensive joint substitution

**SCALE · candidate obstruction to the proof in [width.md](width.md).** For a partition of a word, a rectangle is a Cartesian product of choices for the two parts. A cover of a reply consists of rectangles entirely of that reply covering every instance with the reply. They may overlap.

There is **one fixed binary oracle** with both reply covers of size at most $m$ at every prefix cut of every positive length $m$. Yet at infinitely many lengths $`m=N=2^n`$, on queries in three consecutive pieces $`X,Y,Z`$, the reply zero needs at least

```math
2^{7^r-1}\quad\text{rectangles for }XZ\text{ versus }Y,\qquad
n=(r+1)^4 6^r .
```

Here $r$ tends to infinity. In particular $`7^r/n\to\infty`$. Even the enlarged per-visit bit allowance $`O(t)`$ of [the movement proof](width.md#scope) is insufficient at $`S=256n\lceil\log n\rceil`$, where $`t=O(n(\log n)^{2/3})=o(7^r)`$.

Why this is the relevant test follows directly from substitution. If each zero word has a pair of labels at the two interruptions permitting arbitrary replacement of its middle by another middle with the same pair, each pair gives one zero rectangle for $`XZ`$ versus $Y$. A program of width $U$ for zero gives at most $`U^2`$ such pairs by a single accepting path. More generally even an arbitrary total of $`O(t)`$ bits identifying mutually substitutable classes for these three pieces gives at most $`2^{O(t)}`$ rectangles. This fails already for a single call. The conclusion concerns universal labels derived from the oracle. It leaves open the motion bound for machines using only oracles with small covers at individual cuts.

## The underlying certificates

I take the weighted projective plane construction of [Göös, thesis §§3.4–3.5, Theorem 3.3](https://ic-people.epfl.ch/~goos/thesis.pdf#page=61) to depth $r$. See also [Ben-David, Hatami and Tal, v2, Lemmas 16–18 and §4.3](https://arxiv.org/pdf/1605.07084v2#page=11). I give details to control the order of evaluation and how to retrieve a certificate across a cut.

Take a complete tree of arity seven with leaves at depth $r$. At each branching use points and lines modulo seven. Line $i$ uses points $`i,i+1,i+3`$, in that order, asking respectively for labels $`1,2,3`$. Every pair of lines meets in exactly one point, by the six distinct nonzero differences of $`\{0,1,3\}`$. At a point the three incident lines ask for different labels.

A node at depth $j$ returns either null or a string $`\beta\in\{1,2,3\}^j`$. Put $`w(\beta)=\prod_i\beta_i`$, with empty product one. A leaf has $`3^r`$ successive cells, each of $`b=\lceil\log(3^r+1)\rceil`$ bits. Decode a cell as null or a string of $r$ symbols using distinct codes for all strings and mapping zero and unused codes to null. Take the first non-null cell, say $`\alpha`$ at index $s$ starting from one. Return $`\alpha`$ if $`s\le w(\alpha)`$, and null otherwise, including if no such cell occurs.

An internal node returns $`\beta`$ if some line has its three children returning $`\beta`$ followed by the requested label at each point. Otherwise it returns null. A winning line is unique by the intersection and the differing labels. The root returns either the empty string (success) or null (failure). Write $f$ for the success bit on the $`d=b\,21^r`$ bits in leaf order.

* For success use the recursively winning lines, taking the bits through the first non-null cell of each required leaf. These are partial assignments to bit positions. Each extends only to successes, and each successful input has exactly one member of this certificate family. Indeed the lines, prefixes, and exact bits are forced recursively, even if some nulls have several possible encodings. A node returning $`\beta`$ needs at most $`b\,w(\beta)6^{r-j}`$ bits in such a certificate since the outgoing weights sum to $`6w(\beta)`$. Write $`u=b\,6^r`$ for the root bound.
* At the all-zero input any partial assignment of zeros precluding output $`\beta`$ at a node must touch at least $`w(\beta)7^{r-j}`$ bits in its subtree. At a leaf it must touch each of the first $`w(\beta)`$ cells, or one untouched cell could carry $`\beta`$ with all others null. At an internal node every line must have a child prevented from producing its requested string, by disjointness of subtrees. Assign each line to one such child. A child assigned $s$ lines rules out $s$ distinct labels, one at least $s$. Apply induction for this largest label and sum over children. The counts sum to seven. Thus at the root at least $`v=7^r`$ zero bits are necessary to force failure.
* There is a deterministic scan in this bit order returning either failure or the winning partial assignment with positions. Store completed child values and their certificates at the unfinished nodes on the current root-to-leaf path. Each completed non-null child's certificate has size at most $u$ since $`w(\beta)\le3^j`$. Discard losers when reducing a node. A partial leaf can retain even its whole block. Including positions and counters takes $`O((r+1)u\log d)`$ bits. We use this scan only in a two-party protocol for one cut.

## A lift with a large zero cover

For clarity, here is a direct counting proof of the needed lifting step. The use of communication lifting for this certificate gap is prior work, for example [Ben-David, Hatami and Tal, Theorem 6 and §4.4](https://arxiv.org/pdf/1605.07084v2#page=15). Take $M$ the least power of two at least $`(32d^3)^2`$. Let $X$ contain $d$ indices from $`[M]`$, coded without waste, and $Y$ contain $d$ binary arrays of length $M$ in order. Put

```math
a(X,Y)_i=Y_i[X_i],\qquad H(X,Y)=f(a(X,Y)).
```

I claim every zero cover of $H$ for $X$ versus $Y$ has size at least $`2^{v-1}`$. Draw indices uniformly and independently, and array bits independently with probability $`1/(2d)`$ of one, independently of the indices. On mass at least one half all selected bits are zero. It suffices to prove that a zero rectangle $`A\times B`$ covers mass at most $`2^{-v}`$ of the original law with all selected bits zero.

Suppose otherwise, and put $`\tau=2^{-v-1}`$. Use the density restoration idea of [Göös, Pitassi and Watson, §3.3 and Lemma 5](https://www.cs.memphis.edu/~twwtson1/papers/bpp.pdf#page=6) to partition $A$. While the remaining set has measure at least $`\tau`$, take a largest set $I$ of coordinates admitting a fixing $`X_I=x_I`$ of conditional probability at least $`M^{-|I|/2}`$ within that remainder. The empty fixing qualifies. Remove this piece and continue. The original probability of the entire cylinder is $`M^{-|I|}`$, so

```math
\tau M^{-|I|/2}\le M^{-|I|},\qquad |I|\le 2(v+1)/\log M\lt v.
```

Within the removed piece each further fixing on $s$ unfixed coordinates has conditional probability at most $`M^{-s/2}`$ by maximality. The loop is finite. The discarded remainder contributes less than $`\tau`$. Thus some piece has joint probability of $Y$ in $B$ and all selected bits zero, conditional on $X$ in that piece, greater than $`\tau`$. In particular the event on $Y$ alone

```math
Y\in B,\qquad Y_i[x_i]=0\quad (i\in I)
```

has probability greater than $`\tau`$. Since $`|I|\lt v`$, some assignment extending zeros on $I$ makes $f$ succeed. Call its other bits $`c_i`$.

We show that except on $Y$-mass less than $`\tau`$ there exists an $X$ in that piece selecting all $`c_i`$ off $I$. Each array cell there matches its target bit independently with probability at least $`1/(2d)`$. Let $`R=d+2`$, $`p=1/(2dR)`$. Couple the match indicators to dominate the union of $R$ independent tables of independent marks of probability $p$. This is possible cell by cell since the union probability is at most $`Rp=1/(2d)`$.

For one table let $T$ be the fraction of the piece selecting only marks off $I$. For independent $X,X'$ uniform in the piece let $J$ count agreeing indices off $I$. Each pair needs $`2(d-|I|)-J`$ distinct marks. Expanding the product of the agreement factors and using the fixing bound for each subset gives

```math
\frac{\mathbb E T^2}{(\mathbb E T)^2}
=\mathbb E\,p^{-J}
\le (1+(p^{-1}-1)M^{-1/2})^{d}
\le \exp(6/32)\lt2 .
```

Here $`p^{-1}=2d(d+2)\le6d^2`$. Cauchy–Schwarz gives $`\Pr[T\gt0]\gt1/2`$. Missing all $R$ tables has probability at most $`2^{-R}\lt\tau`$, since $`v\le d`$. Consequently some $Y$ in the displayed event and $X$ in the piece realize the successful assignment, contradicting the zero rectangle. This proves the claim, even by counting only pairs selecting all zeros.

## Making every individual cut cheap

Use a second index vector $Z$ in the same format as $X$. On the ordered word $`XYZ`$ define $G$ to be one exactly when $`a(X,Y)`$ and $`a(Z,Y)`$ satisfy the **same** success certificate from the specified family. In particular

```math
 G(X,Y,X)=H(X,Y).
```

A zero rectangle for $`XZ`$ versus $Y$ restricts along $`Z=X`$ to a zero rectangle of $H$. So the large lower bound applies. This is the partition that must allow mixing the middle of one word with the exterior of another.

Now split $`XYZ`$ at any single cut. One party holds the prefix and the other the suffix. The following deterministic protocols use $`O((r+1)u\log d+u\log M)`$ bits, with constants independent of the cut.

1. At a cut inside $X$, the suffix party has $Y,Z$. Find the unique winning certificate on $`a(Z,Y)`$ if one exists. Send its positions and get the corresponding indices from $X$ (only the missing bits are needed). Check this certificate on $`a(X,Y)`$. Failure to find a certificate means zero. The case inside $Z$ uses the reverse roles. This includes cuts between whole pieces.
2. At a cut inside $Y$, form a provisional selection using $X$ for arrays on the left and $Z$ for arrays on the right. If one array straddles the cut, use its index from $X$, exchanging an index and at most one bit as needed. The two parties can run the ordered scan of $f$ on this provisional selection with one transfer of its state. If there is a common certificate, **every** queried coordinate of the certificate is correct in the provisional selection. By uniqueness, the scan must find that certificate. If the scan finds none, output zero. If it finds one, communicate its positions and expected bits and exchange the needed indices and selected bits to check it against both full selections. Accept only upon both checks. This last check rules out a provisional success caused solely by mixing.

Each deterministic transcript with its verdict is a monochromatic rectangle, since each message restricts only the sender's input given the earlier messages. Thus both covers at every prefix cut have log size $`O((r+1)^3 6^r)`$. This is a statement about each cut separately. Different cuts may use different protocols.

For all large $r$, the payload length $`d(M+2\log M)`$ is below $`m=2^{(r+1)^4 6^r}`$. Add ignored bits to the right to reach that length and include them in the last piece. Cuts in the padding are trivial, and fixing the padding preserves the lower bound. Use constant zero at all other lengths. This gives one oracle, with both covers bounded by $m$ for every positive length $m$ and hence by $N$ throughout the range up to $N$. The empty word has one trivial rectangle. Interchanging the replies gives the same obstruction for the other color.

## What fails locally

For a small illustration, let the accepted triples of bits be exactly $`000,100,001`$. At the first cut one valid rectangle contains $`000,100`$ with suffix $`00`$. At the second one contains $`000,001`$ with prefix $`00`$. Complete these to covers with singletons. Taking the first bit from the first donor and the last from the second around the reference $`000`$ produces $`101`$, which is outside. This example concerns a poor choice of rectangles. The family above rules out **every** choice of cheap joint labels, including labels allowed to depend on the whole word. The existence of a fast exact machine for the truth-table source under the two-cover hypothesis remains open. [Mixture.lean](Mixture.lean) checks the logic of the provisional certificate and the diagonal restriction, conditional on the hypotheses stated there.
