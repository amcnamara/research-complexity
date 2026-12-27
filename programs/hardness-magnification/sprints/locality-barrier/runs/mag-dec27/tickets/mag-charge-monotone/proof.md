# One increasing exterior bit per block

**Cost candidate.** Consider a circuit deciding whether the minimum paid De Morgan size of an input table is at most $`n^2`$. If its fixed signal lists have the sufficiency and one-bit dependence below, their joint ancestors cost at least $`(3-o(1))N`$ ordinary gates. Arbitrary interleaving, shared gates and overlap of the lists are allowed. The claim concerns this interface. Whether an efficient decision circuit must incur that cost without the interface is open here.

The [supervisor](../../reports/2026-12-27-070944-lines.md) at `384e2760d51dc202b439488e86b91ebcd7a257c2` proposed the two marked sets, the lifted lines and the comparison of exteriors after transport. The argument below checks that construction, including a common fixing, distinct copies and the inner budget. It uses a single graph charge from the previous tickets. The punctured-line idea is related to finite-field Nikodym sets. No priority claim is made.

## Exact premise and price

Let $`N=2^n`$. Let $Y$ be the set of tables of Boolean functions of $n$ address bits computed by at most $`s=n^2`$ paid gates. Each constant, NOT, binary AND or binary OR costs one, with free references, output choice and fan-out. Listing types, predecessor references and the output gives $`H=\log_2|Y|=O(n^2\log n)`$. A row is one raw table bit. Split addresses into a prefix of length $`h=n-m`$ and a suffix of length $m$, giving $`L=2^h`$ blocks of size $`B=2^m=\Theta(n^4\log n)`$.

Let $C$ be a fixed list of $`d=o(N)`$ actual signals. Except on blocks covering $`u=o(N)`$ rows, a fixed sublist for block $p$ equals $`M_p(x,z_p(y))`$ on all tables. Here $x$ denotes block $p$, $y$ its entire exterior and $z_p$ is any coordinatewise nondecreasing Boolean function of $y$. For all $`x,x',y`$ assume

```math
M_p(x,z_p(y))=M_p(x',z_p(y))
\ \Longrightarrow\ 1_Y(x,y)=1_Y(x',y).
\qquad (1)
```

The sublists, selectors and messages can differ across blocks. We do not require selector wires, a decoder, a particular order of computation or any symmetry of the messages.

In the joint ancestry of $C$, allow $Q$ exceptional gates of arbitrary arity with one Boolean answer each, even nested. Write $S$ for the number of remaining ordinary gates. For $`Q=o(Ln)`$ we get

```math
S\ge 3(N-u)-4d-O\!\left(N\sqrt{\frac{1+Q/L}{n}}\right).
\qquad (2)
```

This even holds with arbitrary binary gates and free constants in the outer graph. One unrestricted answer leaves the $`O(N/\sqrt n)`$ remainder unchanged. The inner basis defining $Y$ stays paid.

## Two families of copies

Choose

```math
r=\lceil3\log_2 n\rceil,\quad q=2^r,\quad
k=\lceil8\log_2 n\rceil,\quad g=rk,\quad
t=\lfloor n^2/32\rfloor .
```

Eventually $`q\gt H`$. Reserve two disjoint ordered groups of $g$ prefix bits each. Each group describes $`a\in\mathbb F_q^k`$ in a fixed binary basis. Use the same marked set in both groups,

```math
U=\bigcup_{c\in\mathbb F_q^\times}\{a+c a^2:a\in\mathbb F_q^k\}
```

with coordinatewise squares. For $`c\ne0`$, the binary linear map $`v\mapsto v+cv^2`$ has kernel $`\{0,c^{-1}\}`$. Thus the marked fraction is at most $`(q-1)2^{-k}\le2n^{-5}`$. Zero is marked. For each unmarked anchor $a$ the line $`a+c a^2`$ has $q$ distinct points as $c$ ranges over the field. Some coordinate of $a$ is nonzero, and every point except the anchor is marked.

Fix one cylinder of tables. Require all blocks marked only in the first group to be **ones** and all blocks marked only in the second group to be **zeros**. Doubly marked blocks can be fixed arbitrarily. Keep for recovery the blocks covered by (1) that are unmarked in both groups and have at least $g$ zeros and $g$ ones among the remaining $`h-2g`$ spare prefix bits. The number $`u_*`$ of rows omitted satisfies

```math
u_*\le u+2N(q-1)2^{-k}
 +2B\,2^{2g}\sum_{j=0}^{g-1}\binom{h-2g}{j}
\le u+O(N/n^5)+2^{O(\log^3 n)}.
\qquad (3)
```

Omission removes a recovery requirement only. Even an originally exceptional block can serve as a copy.

Fix a retained prefix $p$ and one group. Match each of its $g$ positions to a distinct spare position of opposite value in $p$. For $`c\in\mathbb F_q`$ let $`\sigma_c`$ exchange just the matched pairs indicated by the binary digits of $`ca^2`$. The pairs are disjoint. The action obeys

```math
p_c=\sigma_c p,\qquad \sigma_e\sigma_c=\sigma_{e+c},
\qquad \sigma_e p_c=p_{e+c},\qquad \sigma_e p_e=p.
\qquad (4)
```

The chosen group of $`p_c`$ reads $`a+ca^2`$. The other group is unchanged. Thus $`D=\{p_c:c\in\mathbb F_q\}`$ has size $q$, and its non-anchor blocks are marked in just the chosen group. Each permutation preserves the entire set $D$ and its complement. Neither the matching nor $D$ has to be common to different retained prefixes.

### Cost of a starting table

Membership in $D$ tests the unchanged prefix positions by a conjunction of literals and tests the other $2g$ positions by affine equations. Indeed the matched positions of $`p_c`$ are the original bits translated by two copies of the bit vector of $`ca^2`$, an injective binary linear function of $c$. At most $2g$ parity equations on at most $2g$ inputs suffice by taking a basis of the annihilator. One binary XOR costs at most four paid gates. The line test costs $`O(n+g^2)`$. There is no need to compute $U$ in this circuit.

Any suffix word $x$ of weight at most $t$ costs at most $`20n+5t+1`$. As in the [previous suffix construction](../mag-charge-weight/balanced.md#separation-on-the-balanced-tables) at `a41a6cc458a42897779bd5652ada834bae574ec4`, split the $`4\log_2 n+\log_2\log_2 n+O(1)`$ bits into at most five chunks of width at most $`\lfloor\log_2 n\rfloor`$. Shared negations and a tree of partial conjunctions build all indicators on a chunk of width $j$ for at most $`j+\sum_{i=2}^j2^i\le4n`$ gates. Conjoin the relevant indicators for each chosen row and OR the results, using one constant for the empty set.

Consequently the table with $x$ on every block of $D$ and the constant $b$ elsewhere is in $Y$ for either bit $b$ and large $n$. Use AND with the line test for zero background or OR with its negation for one background. The total $`20n+5t+O(n+g^2)`$ is below $`n^2`$.

## Why every setting reached on the cylinder separates

For every retained $p$, every exterior $y$ in the cylinder and $`b=z_p(y)`$, we have

```math
|x|\le t,\quad x'\ne x\quad\Longrightarrow\quad M_p(x,b)\ne M_p(x',b).
\qquad (5)
```

Here $`x'`$ is unrestricted. Suppose the two messages coincide. Take $D$ from the first group if $`b=0`$ and from the second if $`b=1`$. Begin with the accepted table just constructed. After replacing $x$ by $`x'`$ on any subset of $D$, take a still unchanged copy $`p_e`$ and relabel the prefix inputs by $`\sigma_e`$. The decision is invariant under this invertible relabeling of inner input references. The suffix does not move.

In these coordinates the copy to change is at $p$. Every other copy, changed or unchanged, lies in $`D\setminus\{p\}`$ by (4). There the actual exterior $y$ is constant $`1-b`$. Off $D$ the transported table is constant $b$. Thus its exterior $`y'`$ at $p$ obeys

```math
b=0\ \Longrightarrow\ y'\le y,\qquad
b=1\ \Longrightarrow\ y'\ge y .
```

Monotonicity forces $`z_p(y')=b`$. Use (1) with this **same** exterior before and after the change, then undo the permutation. Each change preserves acceptance. Distinct subsets give distinct tables because the copies are distinct and $`x'\ne x`$. This gives $`2^q\gt |Y|`$ accepted tables, a contradiction. The constructed tables used in this proof need not satisfy the cylinder restrictions. Only the comparison exterior $y$ must do so.

## A single charge for the shared graph

For any set $I$ of $P$ positions in retained blocks, at most $t$ in each, fix everything else to zero except the required ones of the cylinder. On the whole resulting face, $C$ together with at most $L$ selector values determines every local pattern by (5). Hence for this one fixing $v$,

```math
|C(\{0,1\}^{I},v)|\ge 2^{P-L}.
\qquad (6)
```

This counts all assignments, including rejected ones. No decoder needs to evaluate the selectors. We have charged their possible values as side information.

We use the [one-batch cut lemma and capped induction](../mag-charge-weight/cost.md#extracting-one-cut) at `a41a6cc458a42897779bd5652ada834bae574ec4`, with [the graph proof](../mag-charge-semantic/cost.md#one-batch-on-a-specified-set-of-eligible-inputs) at `6a77fd1c472b5dbd5d38664a2181e9cd90818d19` adapting [Zhang v1, §4.4](https://zenodo.org/records/25438060/files/paper_cc_journal_zenodo.pdf#page=12). Disconnect the $Q$ exceptional gates, retaining their outputs as formal constant pins and all outgoing wires. For $`\ell\ge2`$ integral put $`R=9\ell\le t`$. Given $A$ eligible raw inputs in this binary topology, if $`3A-S-4d-1\ge nN/(\ell-1)`$, then some nonempty batch of at most $R$ eligible inputs has a path cut to the outputs of size strictly less than the batch size. This is a cut in the original binary topology, with even the ineligible inputs and their wires present.

We claim

```math
S\gt 3(N-u_*)-4d-1-\frac{nN}{\ell-1}
 -\frac{3BR(L+Q)}{t-R+1}.
\qquad (7)
```

Otherwise take $`K=L+Q+1`$ batches. After $j$ batches exclude the omitted rows, used inputs and entire blocks with fewer than $R$ free slots under the cap. At most $`u_*+BRj/(t-R+1)`$ rows are excluded. A retained block with $i$ used rows loses at most $`Bi/(t-R+1)`$ eligible rows since full exclusion requires $`i\ge t-R+1`$. Thus for each $`j\lt K`$ the cut lemma applies. The union $I$ respects the cap. Its $P$ sources are disjoint across batches, so the union of their cuts has at most $`P-K`$ vertices even if cuts overlap.

With any outside fixing, the cut bits and the $Q$ true answers determine $C$. Trace a differing output backwards in the binary topology to see this. These same cuts work for every answer sequence, including nested gates. The image has size at most $`2^{P-K+Q}\lt 2^{P-L}`$, contradicting (6). Finally, $`\ell=1+\lceil\sqrt{nt/(1+Q/L)}\rceil`$ gives $`R=o(t)`$ and (2) by (3) and (7). All gates were counted once in the union of the ancestors.
