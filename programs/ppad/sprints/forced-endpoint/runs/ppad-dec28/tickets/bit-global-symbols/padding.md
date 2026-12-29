# Extra positions in the counting argument

For $`n\ge10^6`$ the exact adaptive cost in the [cycle game](adaptive.md#the-finite-game-at-any-length) satisfies

```math
A_n(k+p,p)=C_n(k)
\qquad\left(0\le k\le n+\left\lfloor\frac{\sqrt n}{50}\right\rfloor,\quad p\ge0\right).
```

This improves the [growing offset](offset.md) and gives an explicit sufficient cutoff. No zero-error guarantee or witness condition changes. Padding here adds positions to a comparison **inside the proof**. The decoder gets no additional symbol or input. The key point is that a digit meeting at most two rows can save at most one position.

We prove a more general lower bound for the same alphabets. Write $`Q=\lfloor\sqrt n\log n/3\rfloor`$, with natural logarithms. Then

```math
A_n(k+p,p)\ge \min\{C_n(k),k+Q+1\}
\qquad(n\le k\le 2n-Q).
```

## A list shorter than an ordinary cover

Suppose $`m\lt C_n(k)`$ and $`m\le k+Q`$. We will show $`s=|X(P)|\lt n^k`$ for every list $P$ with $m$ rows in any dimension, using the [whole-box test](capacity.md#a-necessary-covering-by-lists). As in the [surplus proof](surplus.md#setup-and-large-multiplicities), strip the constant positions and write $d$ for the number left, $H$ for their largest digit multiplicity if there are any and $q=m-k$. We have $`Q\le n/20`$ since $`\log n/\sqrt n`$ decreases here and $`\log(10^6)\lt14`$.

* At $`m\le k`$ the count is at most $`n^{k-1}`$. At $`d\le k`$ it is at most $`n^k-(n-1)^k\le (15/16)n^k`$, since $`k\le2n`$ and $`(1-1/n)^n\ge1/4`$.
* If $`H\ge q+1`$, the [large-multiplicity reduction](surplus.md#setup-and-large-multiplicities) costs at most $`n^{k-1}`$ in the count and reduces the list length. All such steps together cost at most $`Q n^{k-1}\le n^k/20`$.
* If $`H\le q`$ and $`d\ge m`$, the [minimal sublist bound](surplus.md#too-many-positions-for-the-rows) gives at most $`\sum_{j=1}^q\binom mj n^{j-1}\le n^{3q+1}\le n^{k-1}`$, using $`m\le2n\le n^2`$.

Thus assume $`1\le h=d-k\lt q`$ and $`H\le q`$. Remove the words at distance at most $2q$ from a row, numbering at most

```math
m\sum_{j=0}^{2q}\binom dj(n-1)^j\le n^{6q+4}\le n^{k-1}.
```

Here $`d\le2n`$. Let $W$ be the remaining words in $X(P)$.

Fix $`w\in W`$. A group of $g\ge2$ rows agreeing in one position on a digit different from the entry of $w$ there earns $g-1$ units of surplus. No choice of at most $q$ such groups on distinct positions and disjoint rows can earn $q-h$ or more. Indeed, if there are $b$ groups, meeting all their rows at those positions leaves at most $`m-b-(q-h)=d-b`$ rows. Match each remaining row to a different unused position where it differs from $w$. Failure of Hall's condition on $j$ rows means fewer than $j$ such positions in their union. Some unused position then agrees with $w$ on every one of these rows, whence $`j\le H\le q`$. Any of these rows has distance at most $`b+j-1\lt2q`$ from $w$, impossible. A successful matching gives an index avoiding $w$ and meeting every row, also impossible by the definition of $X(P)$.

## Twice the excess plus one

Suppose $b$ distinct entries of $w$ have been prescribed, with $`0\le b\le2h`$. Set $`a=\max(0,b-h)`$. Choose $k-a$ real positions avoiding all the prescriptions, possible since $`d-b=k+h-b\ge k-a`$. Append $a$ artificial columns, each with no digit occurring more than twice. This is possible because $`m\le2n`$.

On the resulting $k$ positions there is an index meeting every row, since $`m\lt C_n(k)`$. Assign each row to one meeting using all $k$ positions. For an empty position, move one row there from a group of size at least two and change the index there to meet that row. The position was empty of assigned rows, so no other assignment is disturbed. This gives $q$ units of surplus, with a group of size $g$ contributing $g-1$ copies of its position and digit. At most $a$ units are artificial.

For every $`w\in W`$ respecting the prescriptions, at least $`h+1-a`$ **real** units agree with $w$. Otherwise at least $`q-a-(h-a)=q-h`$ real units disagree, earned by at most $q$ disjoint groups as excluded above. Each agreeing real unit prescribes a fresh entry. The number of extensions at a node times $`h+1-a`$ is thus at most the sum of its child counts over at most $q$ units, with multiplicity.

At $`b=0,\ldots,h`$ the multiplier is $h+1$. At $`b=h+1,\ldots,2h`$ the multipliers are $`h,h-1,\ldots,1`$. Each final prescription has at most $`n^{d-(2h+1)}=n^{k-h-1}`$ extensions. Repeated counting gives

```math
\frac{|W|}{n^k}
\le \frac{q}{n}\frac{(q^2/n)^h}{(h+1)^{h+1}h!}.
```

The $h$ extra rounds beyond [the original sampling bound](surplus.md#sampling-the-surplus) are important when $q$ is large. The artificial columns allow the proof to keep forcing new entries after fewer than $k$ real positions are available.

## Bounding the fraction

Let $`u=\log n\ge12`$. For $h=1$ the bound is at most $`u^3 e^{-u/2}/108\lt1/2`$ by evaluating at 12 and monotonicity. For $h\ge2$ put $`x=q/\sqrt n`$. The factorial estimate $`h!\ge(h/e)^h`$ follows by integrating the logarithm. Thus

```math
\frac{|W|}{n^k}
\le\frac{q}{3n}\left(\frac{e x^2}{h^2}\right)^h
\le\frac{q}{3n}\exp(2x/\sqrt e)
\le\frac{u}{9}\exp(-u/12)\le\frac{4}{3e}\lt\frac12.
```

The second inequality maximizes over positive real $h$ at $`x/\sqrt e`$. The third uses $`x\le u/3`$ and $`\sqrt e\gt8/5`$. Restoring the removed words gives a fraction at most $`1/2+1/n`$, below $15/16$. Even after all large-multiplicity reductions the fraction stays below one. This proves the lower bound by the necessary count on fixed witnesses.

## A matching upper estimate in the shorter range

Take $`v=\lfloor\sqrt n/50\rfloor\ge20`$, $`k=n+j`$ and $`0\le j\le v`$. Use $n-v$ constant words for the digits outside a chosen set of $v$ digits. An index meeting all those words has at most $`a=v+j\le2v`$ entries in the chosen alphabet. We only have to avoid these entries. This is the skirting array reduction of Adriaensen et al., [v1, Proposition 8](https://arxiv.org/pdf/2602.01080v1#page=5).

For $a$ positions and prescribed digits there, one independent uniform row on the $v$ symbols avoids them with probability at least $`(1-1/v)^{2v}\gt1/8`$. Indeed $`\log(1-1/v)\ge -1/v-1/(2v(v-1))`$ by the logarithm series and $`2+1/19\lt\log 8`$. The number of prescriptions is at most

```math
\binom ka v^a\le(ekv/a)^a\le(ek/2)^{2v}\le(3n/2)^{2v}.
```

The middle inequality uses that $`z\log(ekv/z)`$ increases for $`0\lt z\le2v`$. The last uses $`k\le21n/20`$ and $`e\lt11/4`$. Shorter prescriptions extend to $a$ positions. Taking $`\lceil8(2v\log(3n/2)+1)\rceil`$ independent rows gives expected misses at most $`e^{-1}`$. Fix one array with none.

The total number of rows minus $k$ is at most

```math
16v\log n+7v+9
\le\left(\frac{16}{50}\log n+\frac{7}{50}+\frac9{1000}\right)\sqrt n
\le\frac{\sqrt n\log n}{3},
```

since $`\log(3/2)\lt1/2`$ and $`\log n\ge12`$. Consequently $`C_n(k)\le k+Q`$. Apply the lower bound and the local upper strategy. For $`k\lt n`$ use [the shorter lengths](capacity.md#general-short-lengths). The proof uses randomness only for existence of a fixed ordinary array.

## Verification

[Surplus.lean](Surplus.lean) checks the unit inequality `prescribed`, the variable double count `weighted` and the two phases `two_phases`. The reversed successor list has entries $`h,\ldots,1`$ and its product is $h!$. Lean 4.19.0 with `--trust=0` reports `propext` and `Quot.sound` for all three. The list construction, distance argument and real inequalities are by hand. Replay from the root with

```sh
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true ../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-global-symbols/Surplus.lean)
```
