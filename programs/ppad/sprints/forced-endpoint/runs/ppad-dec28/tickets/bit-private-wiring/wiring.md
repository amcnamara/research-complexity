# Private names suffice at locality two

**Candidate.** In the [whole-record partition](https://github.com/amcnamara/research-complexity/blob/6579feed7ae7e5db0e347673b9cee6129c5e1043/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-partition/partition.md), the deterministic exact interactive cost of the common bit for $`K=2`$ is at least $`\Omega(m\log\log m)`$ for every sufficiently large vertex length $m$. This holds with all tables and arities fixed publicly and even if correctness is required only on descriptions with exactly one other genuine endpoint. Both directions cost bits. The lower bound uses a partial domain.

## Convention and plan

Alice receives the entire successor description $S$ and Bob the entire predecessor description $P$. Only public parameters, format and family are shared in advance. Every record has two arity bits, two one-based input names of $`\ell=\lceil\log_2(m+1)\rceil`$ bits each and four table bits in lexicographic order, with unused fields zero. Total length $`N=2m(6+2\ell)`$. This excludes an optional public header of $`O(\log m)`$ bits. A deterministic binary tree fixes the speaker or the common output at each transcript. Charge maximum transmitted bits, no randomness, timing channel or input-dependent advice. Local computation is free in this measure. A lower bound on promised paths applies also to maximum depth on all inputs.

Use the [program convention](https://github.com/amcnamara/research-complexity/blob/ca0aa9ca53c04272e536e068cd5583031e4e2cd7/programs/ppad/CONTROL.md). An edge $`v\to u`$ requires $`S(v)=u`$ and $`P(u)=v`$. Count a nonzero vertex just when exactly one of incoming and outgoing edges exists. If all such endpoints agree in their first bit, return that bit. Every mixed answer is free. Our entire product has a valid source $`s=0^m`$.

Take words $`X_1,\ldots,X_p`$ and $`Y_1,\ldots,Y_p`$ of $n$ bits each as in the [equality boundary lemma](prefix.md). Put $`E_j=[X_j=Y_j]`$ with $`E_0=1`$ and $`E_{p+1}=0`$. We will give $S$ using only $X$ and $P$ using only $Y$. For each $j$ a two-edge segment exists exactly when $`E_j=1`$. The endpoints between segments will have alternating colours.

## Forcing the clock and the named controls

Put $`L=2p+1`$. Reserve $L$ clock bits, $`2^L`$ control bits, $`4n`$ payload bits and any remaining bits as zero padding. The clock at time $k$ is $`T(k)_i=[i\le k]`$ for $`1\le i\le L`$. On arbitrary clock input $t$ the successor outputs one, then $`t_1`$, then $`t_{i-1}\land t_{i-2}`$ at each $`i\ge3`$. The predecessor shifts in the reverse direction, outputting $`t_2,\ldots,t_L,0`$.

Composing the two in this order forces a mutual tail to have $`t_L=0`$ and $`t_i\Rightarrow t_{i-1}`$ for $`2\le i\lt L`$. Conversely each $`T(k)`$ with $`0\le k\lt L`$ has exactly the mutual next clock $`T(k+1)`$. An unguarded shift with leading one would also allow every malformed tail ending in zero, for example $`010`$ at $`L=3`$.

For each subset $`H\subseteq\{1,\ldots,L\}`$ use one bit $`r_H`$ whose intended value at time $k$ is $`[k\in H]`$. They all vanish at zero. Give the first vertex coordinate to $`r_{H_*}`$ where $`H_*=\{2j+1:0\le j\le p,\ j\text{ odd}\}`$. The other coordinates have any fixed public order. In [the check](check.py), the zero-based index of $`r_H`$ is its subset mask XOR the mask of $`H_*`$, with time $i$ in bit $`i-1`$.

Here are the actual records. Each reads at most two coordinates of the input vertex. There is no access to intermediate gate values within a map evaluation.

* The empty subset and padding output zero on both sides.
* For $`H=\{i\}`$, the successor outputs $`\neg t_1`$ if $`i=1`$ and $`t_{i-1}\land\neg t_i`$ otherwise. The predecessor outputs $`t_{i+1}\land\neg t_{i+2}`$, treating indices past $L$ as constants zero.
* For larger $H$, split off the singleton containing its least element. For each of the two parts $J$, shift every member down by one for the successor or up by one for the predecessor, dropping indices outside $`1,\ldots,L`$. Read the bit for the shifted subset. In the successor only, replace the contribution of the part $`\{1\}`$ by $`\neg t_1`$. Output the OR of the two contributions, folding any negation into the table.

On canonical inputs these rules test membership at the next or previous time, respectively, on each clock edge. In particular the special negation accounts for time zero on the successor side. Under mutuality, first both clocks are forced. Then both sets of control bits are forced by simultaneous induction on subset size, since every control dependency reads a strictly smaller subset at the other end. Thus no noncanonical control assignment can support an edge. The predecessor also outputs all-zero controls on the all-zero vertex.

## Two tests, one reusable payload

For each bit position $i$ and literal $`h\in\{0,1\}`$ use two bits $`z_{i,h},w_{i,h}`$. Write $`\lambda(x)_{i,h}=[x_i=h]`$ and $`\bar\lambda(x)=\neg\lambda(x)`$. All operations on payloads are coordinatewise.

Define four masks as functions of clock time. Entries unspecified below are zero. For $`1\le j\le p`$ put

```math
\begin{aligned}
 a(2j-1)&=\lambda(X_j), & d(2j)&=\bar\lambda(X_j),\\[0pt]
 b(2j)&=\bar\lambda(Y_j), & f(2j+1)&=\lambda(Y_j).
\end{aligned}
```

For **each scalar** of each mask, use the single input name $`r_H`$ where $H$ is the set of times that scalar is one. At time zero all masks are zero. The successor and predecessor payloads, with primed bits denoting the head, are

```math
 (z',w')=(d\land w,\ a\land\neg z),\qquad
 (z,w)=(b\land w',\ f\land\neg z').
```

Each right-hand output has exactly one name for a control and one for a payload bit. The control is read at the tail for $`a,d`$ and at the head for $`b,f`$. Only these control names vary privately. No table or arity varies.

Substitution gives $`z=(a\land b)\land\neg z`$ and $`z'=(d\land f)\land\neg z'`$. An overlap of either pair of masks in any coordinate forbids the entire edge. Otherwise there is exactly one solution

```math
 (z,w)=(0,f),\qquad (z',w')=(0,a).
```

Write $`C_j`$ for time $`2j+1`$ with zero payload, $`0\le j\le p`$, and $`D_j`$ for time $`2j`$ with payload $`(0,\lambda(X_j))`$, $`1\le j\le p`$. All these vertices have canonical clocks, controls and padding.

1. At times zero to one all masks in the edge equations vanish. This gives $`s\to C_0`$. In addition $`P(s)=s`$ by the rules at zero, and $`C_0\ne s`$, so the source is valid and has no incoming edge.
2. At times $`2j-1`$ to $`2j`$, the only possible conflict is $`\lambda(X_j)\land\bar\lambda(Y_j)`$. It vanishes precisely on equality, giving $`C_{j-1}\to D_j`$.
3. At times $`2j`$ to $`2j+1`$, the conflict is $`\bar\lambda(X_j)\land\lambda(Y_j)`$. It vanishes on exactly the same condition. In that case $`\lambda(Y_j)=\lambda(X_j)`$ so the tail is the **same** $`D_j`$ and the head is $`C_j`$.

This exhausts the clocks and all mutual payloads. Mismatches leave no half-segment. Vertices outside the displayed edges are isolated. Thus the other genuine endpoints are **exactly** the $`C_j`$ with $`E_j\ne E_{j+1}`$, each of colour $`j\bmod 2`$. This includes starts of disconnected paths.

## Transfer and scale

When $`E=1^t0^{p-t}`$, just $`C_t`$ qualifies. Every protocol for the graph bit therefore induces a protocol for the equality boundary, with the very same transcripts, costs and answer. No tests of the promise are needed. This weakens the required domain for the lower bound only. Some other inputs are mixed, for example $`E=01`$. Others, such as $`E=0011`$ with changes at $`0,2,4`$, still force a bit. The proof never sets a mixed value.

For each large $m$ take the largest power of two $`p=2^r`$ with $`6\cdot 2^{2p+1}\le m`$, and $`n=\lfloor(m-2^L-L)/4\rfloor`$. There are zero to three padding bits. Then $`n=\Theta(m)`$ and $`p=\Theta(\log m)`$ since doubling $p$ fails the size test. In particular $`1+p\log_2(2n)=O((\log m)^2)\le\lfloor n/4\rfloor`$ eventually. The [lemma](prefix.md) yields

```math
 D_2(m)\ \ge\ \lfloor n/4\rfloor r+1
 =\Omega(m\log\log m)
 =\Omega\!\left(N\frac{\log\log N}{\log N}\right).
```

On this family the bound is tight up to constants. The two-way midpoint protocol in the lemma finds some change from one to zero for **any** $E$. Every such change has the correct colour whenever the common bit is promised. It uses at most $`(n+1)(r+1)`$ bits, including all replies. In contrast, a request selecting one wire may settle a single probe, but arbitrary sequences of requests and replies are already covered by the transcript lower bound.

**Local costs.** Reading a name uses $`\ell`$ bits. From the name used in the $w$ output at literal one for each $i$, undo the public XOR. Read times $`2j-1`$ on the successor side or $`2j+1`$ on the predecessor side to recover every private bit. There are $`np`$ independent bits per party. In private input order grouped by $i$, build the masks by one sequential pass costing $`O(np)`$ bit work, then form and print each name in $`O(\ell)`$. Shift, split, number and print each public control in $`O(L+\ell)`$ bit work by enumerating masks in output order. Thus printing or decoding a full half takes $`O(N)`$ bit work in this order, charging even the name bits. If the words instead arrive grouped by $j$, even allowing $`O(\log N)`$ bit work per indexed bit access to transpose gives $`O(N+np\log N)`$. For the transcript upper bound one can rescan the half at most $`r+1`$ times, comparing $n$ bits per round. The common answer is one bit.

For unrestricted descriptions sending one complete half and one reply gives $`D_2(m)\le N/2+1`$. If **all** input names and arities were public, sending only the tables and reply would cost at most $`4m+1`$. Here the lower bound comes from private names even with fixed tables. It gives no superlinear cost in printed length. A central comparison of recovered words already suffices on this family.
