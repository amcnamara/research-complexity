# When one report can serve a whole batch

**Candidate theorem.** Let $`\mathcal H`$ be any public family of nonempty subsets of $`[h]`$ containing all singletons. The supplier maps a word $`x\in[h]^h`$ to $h$ private bits before the request is known. The observer sees those bits, a single arbitrary table $`V\in\{0,1\}^h`$ and $`S\in\mathcal H`$. The reader gets $S$, the entries $`(x_u)_{u\in S}`$ and the report. It can then choose **any** $`u\in S`$ and must output $`V_{x_u}`$. Write $Q$ for the minimum fixed report length in bits. All maps are public, deterministic and exact, with free local computation.

For any sequence of these families as $`h\to\infty`$, we have $`Q=h/2+o(h)`$ if and only if the following holds. For each size choose a fixed set $Z$ of $z=o(h)$ rows and give each remaining row $u$ a set $`A_u`$ of exactly $`t\ge1`$ distinct labels from a common finite universe. The choices must satisfy

```math
\max_i|\{u\notin Z:i\in A_u\}|\le b=o(h),
\qquad
\max_{S\in\mathcal H}\left|\bigcup_{u\in S\setminus Z}A_u\right|\le t+r,
\qquad r\ge0,\quad r/t=o(1).
```

All parameters may vary with $h$. The same labels and the same exceptional set work simultaneously for all requests. Every original request remains in the communication problem.

## What a protocol must pay for

Fix an optimal protocol. For each nonempty cell $F$ of its supplier map let $`P_u(F)=\{x_u:x\in F\}`$. Every request satisfies

```math
\left|\bigcup_{u\in S}P_u(F)\right|\le Q.
\qquad (1)
```

Indeed, extend each binary assignment on the union by zero elsewhere. For any two differing assignments, choose one differing index, a row witnessing it and one word in the cell having that entry. Use the same word for both tables. All reader inputs apart from the report coincide, and choosing that row forces distinct outputs. Thus the reports distinguish all assignments. The witness can depend on the pair because the observer sees the word only through its cell.

In particular $`|P_u(F)|\le Q`$. A largest cell contains at least $`(h/2)^h`$ words and at most $`Q^h`$ by the product of its projections. Sending the table always works. Thus $`1/2\le d=Q/h\le1`$.

## Necessity from a tree of overlapping row sets

Assume $`d\to1/2`$. The construction below verifies the supervisor's proposal to use index paths as labels. It takes as input the [subset estimate (1) in sb-partitions](https://github.com/amcnamara/research-complexity/blob/5cdf4f4f0da97c991fefea627ad780dbf0b62a26/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-partitions/proof.md#what-the-same-protocol-implies-on-each-large-subset). For any nonempty set $W$ of $m$ rows with $`\beta=m/h`$ there is a cell of this very protocol for which, suppressing the cell argument,

```math
\begin{aligned}
L&=h\ln(2d)+7(1+\ln h),\qquad
f_i=\frac{|\{u\in W:i\in P_u\}|}{m},\\[0pt]
\sum_{u\in W}(d-|P_u|/h)&+\frac{\beta^2}{4}\sum_{i=1}^h(f_i-d)^2\le L.
\end{aligned}
\qquad (2)
```

The pinned proof tests a uniform injection on $W$ with independent uniform entries outside, selects a cell of probability at least $`2^{-h}`$ and uses [Brégman's permanent inequality](https://doi.org/10.1006/jcta.1996.2727) on its visited columns. It needs only the number of supplier messages and the singleton caps. In particular it does not require optimality for any pair problem. The choice of cell can change with $W$. Every such cell still obeys (1) for **every** permitted batch.

Put

```math
\epsilon=(L/h)^{1/4},\quad
k=\left\lceil\log_{4/3}(1/\epsilon)\right\rceil,\quad
\delta=\frac{514L}{h\epsilon^2}=514\epsilon^2,\quad
\tau=\sqrt{k\delta}.
```

Since $`L/h\to0`$, eventually $`d\le5/8`$, $`0\lt\epsilon\lt1`$ and $`0\lt\tau\lt1`$, with $`\tau\to0`$ by $`\epsilon^2\ln(1/\epsilon)\to0`$. Work at these sizes. Finitely many earlier sizes can use a single common label.

**Build the tree.** The root has all rows. Each prefix of a word in $`[h]^k`$ carries a set $W$. Its child indexed by $i$ carries a subset $`W_i`$ given by these rules.

* For $`m\le\epsilon h`$, put $`W_i=W`$ for $`i\le Q`$ and leave the other children empty. This includes empty parents.
* For $`m\gt\epsilon h`$, fix a cell from (2) and put $`W_i=\{u\in W:i\in P_u\}`$ if $`f_i\le3/4`$. Otherwise put $`W_i=\varnothing`$.

Equal sets at distinct prefixes remain separate occurrences. A row follows every child containing it. Once a path reaches a small set it stays small. Otherwise its size decreases by a factor at most $3/4$ in each step. Thus every leaf has size at most $`\epsilon h`$ since $`(3/4)^k\le\epsilon`$.

**Bound branching per request.** Fix the original $S$. A large node has at most $Q$ children meeting $S$, since their indices belong to the union in (1) for that node's cell. We need no closure of the family under taking subsets. A small node meeting $S$ has exactly $Q$ such children, and a node missing $S$ has none. Induction gives at most $`Q^j`$ prefixes meeting $S$ at depth $j$. This applies also to each singleton. It holds for all requests on the same tree, regardless of how many different cells were used.

**Bound lost incidences.** For a large node, each discarded index has $`f_i-d\gt1/8`$. By (2) there are at most $`256L/\beta^2`$ such indices. The first term of (2) controls the missing incidences before discarding. Hence

```math
\begin{aligned}
0\le Qm-\sum_i|W_i|
&=\sum_{u\in W}(Q-|P_u|)+m\sum_{i:f_i\gt3/4}f_i\\[0pt]
&\le hL+256mL/\beta^2\\[0pt]
&\le Qm\left(\frac{2L}{h\beta}+\frac{512L}{h\beta^2}\right)
\le\delta Qm .
\end{aligned}
\qquad (3)
```

Here $`Q\ge h/2`$ and $`\epsilon\lt\beta\le1`$. The loss is zero at small nodes. Let $`M_j`$ be the sum of live set sizes over **prefixes** at depth $j$. Summing (3) with multiplicity gives

```math
M_0=h,\qquad M_{j+1}\ge(1-\delta)Q M_j,\qquad
M_k\ge (1-\delta)^k h Q^k\ge (1-\tau^2)hQ^k.
\qquad (4)
```

This counts row incidences directly, so no estimate on the number of nodes is needed.

**One deletion and integer rounding.** Let $`B_u`$ consist of the full paths carrying row $u$ at their leaves and put $`N=Q^k`$. Then $`|B_u|\le N`$ by singleton branching and $`\sum_u|B_u|=M_k`$. Set

```math
Z=\{u:N-|B_u|\gt\tau N\},\qquad
t=\lceil(1-\tau)N\rceil,\qquad r=N-t .
```

The sum of nonnegative deficits is at most $`\tau^2hN`$, so $`|Z|\le\tau h`$. Every remaining row has at least $t$ paths by integrality, and $`1\le t\le N`$. Retain any $t$ of its paths as labels. Trimming and deletion only decrease each label's occurrence count and each batch's union. The former is at most $`\epsilon h`$, the latter at most $`N=t+r`$, and $`r/t\le\tau/(1-\tau)=o(1)`$. The labels describe the request family. No path or auxiliary cell is sent.

## Sufficiency with a single public decoder

We specialize the [overlapping label argument in sb-batches](https://github.com/amcnamara/research-complexity/blob/3220c18a65d2f4ee33a5ea690d46bc106a4537a6/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-batches/proof.md#a-sufficient-condition-allowing-overlap) to deterministic labels. Here we pay explicitly for the exceptional letters in the first message.

**Two counts.** Write $`U_S=\bigcup_{u\in S\setminus Z}A_u`$. Since $`t|S\setminus Z|\le b|U_S|\le b(t+r)`$, the largest request size $s$ is at most $`z+b(1+r/t)=o(h)`$. Put $`M=|\mathcal H|`$. Weighting the binomial sum by powers of $s/h$ gives

```math
M\le\sum_{j=0}^s\binom hj\le(h/s)^s(1+s/h)^h\le(eh/s)^s=\exp(o(h)).
```

The supplier reserves $`B=\lceil\log_2\binom hz\rceil=o(h)`$ bits to name one $z$-set $E$ of indices containing every $`x_u`$ for $`u\in Z`$. Use a fixed order to pad repeated letters and to name sets. The count follows from the same binomial bound, with $B=0$ for $z=0$. This leaves $`h-B`$ bits to name a product of lists for the ordinary rows $`u\notin Z`$.

**Draw an ordinary box.** Define

```math
\gamma=\frac{B\ln 2+\ln(2(1+h\ln h))}{h-z},\quad
p=1/2+\gamma,\quad a=1-(1-p)^{1/t}.
```

We have $`\gamma=o(1)`$, so eventually $`p\le3/4`$ and $`a\le-\ln(1-p)/t\le(\ln4)/t`$. Independently mark each pair of a table index and a label with probability $a$. Give row $u$ the list of indices for which at least one label of $`A_u`$ is marked. Each index is listed at each ordinary row with probability $p$. Let $`Y_S`$ be the size of the union of the ordinary lists in $S$.

Fix an arbitrary ordinary word. To test coverage under the product law $`\mu`$, process rows in fixed order. At $u$ inspect the marks of $`A_u`$ at index $`x_u`$. Only if all are absent, redraw those marks conditioned on at least one hit, using fresh randomness. This never erases a mark, so the modified law $`\nu_x`$ covers the word surely.

Each single operation $K$ takes $`\mu`$ to its conditioning on that row's hit, by independence of the other marks. Hence $`\mu K\le\mu/p`$ on all events. If the incoming law is bounded by $`C\mu`$, its image is bounded by $`C\mu K`$ by nonnegativity of transition probabilities. Induction gives

```math
\nu_x\le p^{-(h-z)}\mu.
\qquad (5)
```

The operations can overlap at a repeated letter. The comparison never assumes independence of the row hits.

**Bound the cost of coverage.** Under $`\nu_x`$ the columns remain independent since each operation uses only one column, chosen by the fixed word. For any $S$ the initial chance a given column hits $`U_S`$ is at most $`p+ra`$ by testing at most $t$ labels first, then at most $r$ more. During row $u$'s step a new hit can arise only in its own column, with probability at most $`(a/p)|A_u\cap U_S|`$, since a specified label succeeds with probability $a/p$ in the conditional draw. Therefore

```math
\mathbb E_{\nu_x}Y_S
\le h(p+ra)+\frac ap\sum_{u\notin Z}|A_u\cap U_S|
\le h(p+ra)+\frac ap b(t+r)=D_0=h/2+o(h).
```

This sum includes ordinary rows **outside** the request. It counts at most $b$ occurrences of each label in $`U_S`$ and also covers $`U_S=\varnothing`$.

Put $`D_1=\lceil D_0+\sqrt{(h/2)\ln(2M)}\rceil=h/2+o(h)`$. The upper tail at distance $`y\gt0`$ for a sum of $h$ independent indicators is at most $`\exp(-2y^2/h)`$. Indeed each centered log moment generating function has zero value and slope at zero and second derivative at most $1/4$ by the variance under exponential tilting. Integrate twice and use exponential Markov at $`4y/h`$. Thus with probability at least $1/2$ under $`\nu_x`$ all $M$ ordinary caps $`Y_S\le D_1`$ hold. By (5) the original box covers the word and meets all caps with probability at least $`P=p^{h-z}/2`$.

**Fix the supplier map.** Since $`\ln(1+2\gamma)\ge\gamma`$ eventually,

```math
\ln(2^{h-B}P)
=(z-B)\ln2+(h-z)\ln(1+2\gamma)-\ln2
\ge z\ln2+\ln(1+h\ln h).
```

Draw $`2^{h-B}`$ boxes and discard those violating any cap. The chance that some ordinary word has no retained box is at most $`h^{h-z}\exp(-2^{h-B}P)\le e^{-1}`$. Fix a successful collection and name the first covering box in the remaining bits. The total supplier length is $h$. For a request touching $Z$, add the entire named set $E$ to the ordinary union. Even a request contained in $Z$ is served. Every resulting union has at most $`D=D_1+z`$ indices and contains all needed entries.

**Fix the report map.** Put $`c=\lceil\log_2(1+h\ln3)\rceil`$. Among $`2^{D+c}`$ independent uniform binary tables, the probability of missing one prescribed partial assignment on at most $D$ indices is at most $`\exp(-2^c)`$. There are at most $`3^h`$ partial assignments. Fix one list missing none. The observer sends the number of the first table agreeing with $V$ on the whole resulting union. The reader looks up $`x_u`$ in the named table for any chosen row $u$. Neither part of the private supplier message is needed by the reader. The fixed length $`D+c=h/2+o(h)`$ together with (1) proves the converse. All random choices were used only to establish existence.
