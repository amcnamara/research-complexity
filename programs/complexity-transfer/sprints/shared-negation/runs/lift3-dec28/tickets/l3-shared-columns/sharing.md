# What the two sides of a shared computation must both read

**Comparison candidate.** The cost below is for a final decision. The signals granting permission to use columns can include **every raw port**. They may be arbitrary monotone functions computed on the fixed host. Receivers may have linear rank, share all the signals, share their evaluations, and even share gates with the final combination. The bound needs a condition on how the *physical computation* can be split on accepting inputs. It needs no cap on the dimension of the resulting spans and no assumptions on the answers of separate receivers away from their intended ranks.

Keep the [fixed family, promise and placement](paths.md). Test all required answers on weights $`[w,w+g]`$, $`4v\le w\le12v`$, including in particular the interval starting at $w=8v$. The input has $P=16v$ ports. Fix the selected interval flags, if used. Price binary AND, binary OR and unary NOT once per physical gate, including every producer, input complement, span evaluation and combination. Inputs, constants, wires, fan-out and depth are free. The cost $s$ includes the entire circuit under discussion, regardless of where it is cut. No other tests, advice depending on the mask, or span membership oracles are free.

## The class

Use the terminal graph $J$ on $`n=\Theta(v^\alpha)`$ vertices with $`\alpha+2\lambda\lt1`$ and $`\alpha,\lambda\gt0`$ from [the path placement](paths.md#statement). Apply it after specifying any polynomial list of the guards allowed there. The final answer can be a main answer AND those guards. Taking no guards is allowed. The main answer must pass all test positives and reject every negative in the experiment, since the guards always pass. If this is a semantic factorization, use the actual charged circuit for the main answer. Any guard computations shared with it still count.

Write $`E=E(J)`$. For each $`x\in\{0,1\}^E`$ take the placed positive with the two ends of each link using the same bit of $x$. Keep all nonterminal rows fixed as in the placement. In the following definition an **evidence set** $A$ is a set of terminals. It specifies just the one present port of this positive at each terminal in $A$. A completion must include these ports. The definition only tests the placed words of the interval, including those with two ports at some terminals and different bits at the two ends.

A split of this computation at $x$ uses a cut label and two evidence sets $A,B$.

1. The label gives a set of distinct physical wires (identified by their producers) and values on them. On every completion of $A$ their actual values in the circuit equal the indicated ones.
2. On every completion of $B$ the main answer is one when all uses of those wires are set to the indicated values. All other inputs, signals and gates may still be used.

Indeed intervening at a set of wires to set their **actual** values leaves the output unchanged, by topological order. Thus a first part and second part with the same label can be used together whenever the indicated ports are present. Only this implication is needed. Both requirements allow arbitrary Boolean implementations, including NOTs, inside and outside the cut. Their evidence has to be sufficient on the stated completions. It can change completely with $x$.

Monotone computations give such splits directly. Select any accepting proof by retaining one successful child at OR and both at AND, unfolding repeated uses for the proof only. Cut out a subproof rooted at a physical gate, or several disjoint occurrences. Take $A$ from the terminal leaves inside and $B$ from those outside. The subproofs force the indicated outputs to one. Setting **all** their uses high also satisfies the remaining proof, even if it used some of the same gates elsewhere. The label needs only the distinct roots. No gate is paid for per occurrence. This argument applies also to sufficient subsets of the two sets. No syntactic separation of variables, gate cones or receiver programs is needed.

Let $R$ bound the number of available labels. Write $`S=s+P+2`$. A single high wire permits $`R\le S`$. Up to $q$ wires with arbitrary specified bits permit

```math
 R\le\sum_{i=0}^q\binom Si 2^i .
 \qquad (1)
```

If a catalogue of $b$ predetermined sets of wires suffices, each communicating at most $t$ bits, use $`R\le b2^t`$. For example one set per gate can record the boundary of its actual evaluation, including any shared permissions crossing that boundary. Membership in that catalogue is a hypothesis. It does not follow from the number of receivers alone.

## Count links instead of occurrences

Let $F$ consist of the links joining $`A\setminus B`$ to $`B\setminus A`$ whose endpoints both have degree at least two in $J$. Let $D$ bound the number of links with **both** ends in $`A\cap B`$. Suppose a fraction $p$ of the placed positives admit some split as above with at least $5m$ links in $F$ and at most $D$ such shared links. Choose a split for each of those positives. For every $`1\le k\le\min(m,\lfloor g/2\rfloor)`$,

```math
 p\binom mk\ \le\ 5R\binom{k+D}{k}.
 \qquad (2)
```

Even when linearly many vertices can appear in *both* parts, the right side charges only links internal to that overlap. A stronger version only needs **one** color per chosen split. Fix a proper coloring with at most five colors. Instead of the two numerical conditions, require at least $m$ exclusive links and at most $D$ internal shared links *in a single chosen color*. The choice can vary with the positive. This is the version proved below. With $r$ colors instead of five the same proof replaces the factor five in (2) by $r$.

**Why every positive needs every terminal.** If a split at $x$ leaves a terminal in neither set, flip its bit on any incident link there alone. All indicated ports remain present and the same label forces acceptance. This negative of weight $w$ passes every guard, a contradiction. This argument also applies to an entire monotone proof without cutting it. Thus $`A\cup B=V(J)`$. In particular if $`n/3\le |A|\le 2n/3`$ and $`|A\cap B|=o(n)`$, then $`|F|=\Omega(n)`$. Indeed use balanced expansion across $A$ and lose at most three links per shared vertex and three per low-degree vertex.

**Encoding.** Fix a proper edge coloring with at most five colors, possible greedily since each link has at most four incident competitors. For the first version choose a color with at least $m$ links in $F$ by averaging. For the stronger version use the stipulated color. Take all $k$-subsets $T$ of these links. Label the pair $`(x,T)`$ by

```math
 (\text{cut label},\ \text{color},\ z=x\mathbin\oplus{\bf 1}_T).
```

Thus at least $`p\,2^{|E|}\binom mk`$ pairs receive one of at most $`5R\,2^{|E|}`$ labels. The center $z$ is for counting only.

**One fiber.** Fix one pair $`(y,U)`$ of a given label and take any other $`(x,T)`$ of this label. They differ only on the matching $`T\mathbin\triangle U`$ of size at most $2k$. Consider the two hybrids using $`A_x,B_y`$ and $`A_y,B_x`$. In either hybrid use the union of the forced tuples at each terminal. At a missing terminal add one tuple to be chosen below. At each differing link one of the two original splits has its endpoints exclusively on opposite sides. So in either hybrid **at most one endpoint** of this link can require two tuples. All other terminal discrepancies also arise from differing links. The weights are therefore between $w$ and $`w+2k\le w+g`$. Any way of filling the missing terminals by single tuples with unused bits zero passes the guards and forces acceptance by the common cut label.

Take $`e=ij\in T\setminus U`$ with $`i\in A_x\setminus B_x`$ and $`j\in B_x\setminus A_x`$.

* Both endpoints have to be present in each hybrid before filling. If either is missing, it has another incident link and the matching leaves that other bit unchanged. Every tuple at the far end agrees on this bit. If necessary fill the far end first with this common value. Set the missing end opposite, producing a negative with the same forced acceptance. Thus $`i\in A_y`$ and $`j\in B_y`$.
* If $`i\notin B_y`$, the first hybrid forces only the bit of $x$ at $i$ and only that of $y$ at $j$. They disagree. If $`j\notin A_y`$, the other hybrid has the same problem with the roles exchanged. Both cases are impossible.

Consequently every link in $`T\setminus U`$ has both endpoints in $`A_y\cap B_y`$. The choice $T$ is contained in the union of $U$ with at most $D$ other links. It determines $x$ from $z$. There are at most $`\binom{k+D}k`$ pairs in the fiber. Counting proves (2).

## Consequences for physical size

Take $`m\ge c_0 n`$ with fixed $`c_0\gt0`$ and $`D\le n^{1-\epsilon}`$ for fixed $`0\lt\epsilon\lt1`$. If $p$ is at least inverse polynomial, **no fixed polynomial size** works in this class for $`g\to\infty`$ and bounded $q$, even along a subsequence. Indeed for $`k+D\le m`$,

```math
 R\ge \frac p5\left(\frac{m}{k+D}\right)^k.
 \qquad (3)
```

This follows by taking the product of the ratios in (2). For fixed $k$, the right side is $`p\,\Omega_k(P^{\alpha\epsilon k})`$. At the literal cap $`s\le P^8`$ and $`p\ge P^{-a}`$, take any fixed $k$ with $`\alpha\epsilon k\gt 8q+a`$. Already $`g\ge2k`$ then fails eventually for fixed positive $q$. For $`D=P^{o(1)}`$ one may replace $`\alpha\epsilon`$ by $`\alpha`$ with a strict inequality. For example $`\alpha=9/10`$, $`\lambda=1/40`$, one wire, constant $p$ and $`D=P^{o(1)}`$ exclude $g=18$ at eight. These are sufficient gaps.

More generally take $`k=\min(\lfloor g/2\rfloor,\lfloor n^{1-\epsilon}\rfloor)`$. For a polynomial catalogue and inverse-polynomial $p$, the bits across a prescribed interface satisfy

```math
 t\ \ge\ k\big(\epsilon\log_2 n-O(1)\big)-O(\log P).
```

Under any fixed polynomial size bound (1) also forces $`q=\Omega(k)`$ for growing $k$. The statements concern how many **physical signals** and how much overlapping row information must be used together. Many possible uses of a single signal need only one label. A physical implementation can still expose many signals at little cost in gates, especially raw inputs.

**A sufficient condition phrased entirely on AND/OR proofs.** Suppose on at least an inverse-polynomial fraction of the placed positives there is a proof in which each subtree with between $n/3$ and $2n/3$ different terminal rows shares at most $`n^{1-\epsilon}`$ of those rows with the rest. The root covers all rows. Descend through a child of maximum row count while above $2n/3$. The first count at most $2n/3$ is at least $n/3$, since two children cover their parent. Cut this one occurrence. Balanced expansion gives linear $`|F|`$ and maximum degree three gives $`D\le 3n^{1-\epsilon}/2`$, a harmless constant factor. Thus this class fails. One such subtree per proof actually suffices. For a condition independent of the test placement require this property on all admissible placements. For a **necessary** condition on a polynomial circuit use the good placement for its specified checks. Except on a superpolynomially small fraction of the positives, no such proof can then exist at growing gap.

**A distinction at one layer.** Without external guards a stronger bound already holds for unconditional AND/OR proofs at just $w$ when at most $b=o(n)$ rows are shared. Use a balanced cut as above. Costs here refer to a circuit on the raw ports correct on all required weight-$w$ masks. Bucket the positives by gate, size of $A$, overlap set and its tuples. Inside a bucket the first part from one word and second from another force acceptance. Retain the original nonterminal padding and only their indicated terminal tuples. There are at most $n$ such tuples since the two part sizes are fixed and all old overlap tuples coincide. If any terminal is empty, pad elsewhere to $w$ while keeping it empty. This is possible at $`w\le12v`$, and constant edge tables with the unique defect at that row cover the resulting negative. With no external guards the proof still passes, a contradiction.

It follows in both directions that the exclusive supports are identical across the bucket. Indeed an exclusive first-side row must be provided by the other first side too, and the overlap is fixed. Differing bits on any exclusive crossing link would now give opposite forced endpoints, hence a negative at weight $w$. Thus a bucket fixes $`\Omega(n)`$ of the independent bits. There are at most

```math
 S(n+1)\sum_{j\le b}\binom nj16^j = S\,2^{o(n)}
```

buckets by $`\binom nj\le(en/j)^j`$ for positive $j$. Inverse-polynomial coverage already costs $`2^{\Omega(n)}`$ gates. This last argument charges the locations of all shared rows and fails in the presence of a nonempty-row guard. In contrast (2) permits all the [specified extra checks](paths.md#which-checks-can-stay-in-the-circuit) and can tolerate linearly many common rows.

## Formal scope

[Sharing.lean](Sharing.lean) checks the one-endpoint duplication implication, the two-sided logic forcing shared endpoints once missing and conflicting rows are ruled out, and the fiber and total label bounds. For `charge` the domain consists of the pairs $`(x,T)`$, the tags contain the cut, color and center, and the shared sets are links of the chosen color. The realization in a physical circuit, routing, guard invariance, choice of pairs, graph estimates and comparisons of exponents are hand arguments.
