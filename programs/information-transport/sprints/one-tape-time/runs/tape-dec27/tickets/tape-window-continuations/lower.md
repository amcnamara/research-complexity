# Every continuation of a promised prefix

Let $`M=\lfloor m^{1/3}\rfloor`$. Give one fixed local table $m$ and a binary description depending on an $M$-element set $`A\subseteq\{0,1\}^m`$. Put these data, including delimiters, in consecutive work cells starting at zero. All other cells are blank. The work head starts at zero. The tape has a fixed finite alphabet and extends in both directions. The separate input is $xy$ with halves of length $m$, read left to right with pauses and a persistent end marker. Each step inspects the current two symbols, can write just the current work cell and can move each head by at most one. Charge every step through the single final decision, including initialization. Only the description can depend on $A$. Count the bits of any varying format as well as the data.

On every $`x\in A`$ require acceptance of $`xP_m(x)`$ and rejection of every $xy$ with $`y\ne P_m(x)`$. No condition is needed on other prefixes.

**Claim.** For each fixed table there are positive constants $`a,b`$ such that for all sufficiently large $m$, outside a fraction $`2^{-\Omega(mM)}`$ of uniform catalogues, the following hold simultaneously.

* Every correct preparation of at most $`a mM`$ bits requires more than $`b m^2`$ work-head moves on at least half the positive words.
* Even with unlimited preparation, at least half the positive words require $`\Omega(mM)`$ work-head moves.

Thus $`o(mM)`$ bits cannot suffice for $`o(m^2)`$ time on every catalogue. The full-storage construction matches the second order in **steps**. Either fraction one half in the claim can be replaced by any fixed fraction below one by reducing the constants.

The argument allows a nondeterministic table when one accepting path suffices on each positive and **no** path accepts a forbidden continuation. Count the cheapest accepting path. No resource bound on rejecting paths is used. A stronger version of both assertions requires rejection only at distances from one to $`\lfloor\rho m\rfloor`$ from the correct continuation, for any fixed $`0\lt\rho\le1`$. The constants can depend on $`\rho`$.

## The order being tested

Use [the prescribed order](../tape-reuse-order/order.md#the-permutation) at `7537ff71260e96a50c3e106df94b4b73373e31ee`. Write $`k=\lfloor\sqrt{m/5}\rfloor`$ and $`p=k^2`$. The first $`5p`$ coordinates are five ports per vertex of the square grid modulo $k$, in row order. The bit at $`(v,j)`$ goes to $`(T_jv,j)`$ in the second half. Any tail is fixed. Use identity if $`k=0`$. For $`v=(u,v')`$ the five destinations are

```math
(u,v'),\quad (u+2v',v'),\quad (u+2v'+1,v'),\quad
(u,v'+2u),\quad (u,v'+2u+1).
```

We use the parent's order inequality. Give each physical input position one label, with at most $`\lfloor p/2\rfloor`$ positions per label. For each coordinate $i$ let $`a_i`$ be its first label and $`b_i`$ the label at its destination in the continuation. Write $R$ for the number of adjacent changes inside the five-port bundles of the two halves and $F$ for the number of $i$ with $`a_i\ne b_i`$. Then

```math
R+F\gt p/20. \qquad (1)
```

For clarity, color each vertex by the label of its first identity port. At most $`p/2`$ vertices have any one color. The four nonidentity forward maps and their reverses form the degree-eight multigraph in [Hoory, Linial and Wigderson, Construction 8.1, Theorem 8.2](https://webusers.imj-prg.fr/~julien.marche/Ref_GL_GT/LinialHooryWigderson_expander_survey.pdf#page=65). Its second eigenvalue is at most $`5\sqrt 2`$. By subtracting the mean of each color indicator, the directed boundary of a class of size $z$ has at least $`(8-5\sqrt2)z(1-z/p)`$ edges. Sum over classes and halve to get more than $`p/5`$ forward edges with differently colored endpoints. Trace a forward edge from the source identity port to its source port, to its destination, to the second identity port there and back to the first identity port there. In this accounting an internal change or a split pair is used at most four times. This proves (1), including multiplicities. Only the two halves enter this argument.

## A record of a moving head

Fix a common initialization. Take any collection of prefixes for which the required continuation is accepted quickly and the specified wrong continuations are forbidden. They need not all come from one catalogue. Keep one fast accepting path per prefix. If necessary extend that path after the verdict to drain the remaining input with the work head still and the answer saved. The drain has fixed finite control, changes no work bits and preserves which inputs were accepted. A pasted drain also corresponds to a genuine earlier verdict.

Adapt the [chronological record](../tape-reuse-order/order.md#what-a-short-run-reveals) from the pinned revision. Put

```math
n=2m,\quad H=\min\{\lfloor p/2\rfloor,\lfloor\rho m\rfloor\},
\quad s=\lfloor n/H\rfloor,\quad r=c+s .
```

For large $m$ we have $`H\ge1`$ and $`s=O_\rho(1)`$. Divide the work line into tiles of width $w$. If the path makes at most $wc$ work moves, some translate gives at most $c$ crossings, by averaging over the $w$ translates. Fix one such translate for each path. Each step belongs to its departure tile. Count real input advances separately on each tile across every return. Mark every $H$-th such advance there. The label of a step is its tile together with the number of earlier marks in that tile. Label a consumed position by the step advancing past it. No label consumes more than $H$ positions.

A crossing or mark is an event, including a simultaneous crossing and mark as one event. Record the translate and list these events in order. At each save the type, post-state, number of real input positions consumed so far and the newly exposed symbol, possibly the marker. At marks also record the updated contents of the departure tile and, if there is no crossing, the new head offset in it. A crossing specifies the landing cell. With $q$ states including the drain and work alphabet size $g$ there are at most

```math
U=w(r+1)\binom{n+r}{r}(15q)^r(wg^w)^s \qquad (2)
```

records. The at most $r$ event cursors are weakly increasing. For length $l$ they cost at most $`\binom{n+l}{l}`$ possibilities. There are five types and three exposed symbols. Only the at most $s$ marks need contents and offsets. Durations are absent.

One visit consists of the steps after the preceding event up to and **including** the next event. Start at time zero and include the possibly empty last visit through acceptance. The record specifies the label of each visit and the interval of input positions it consumes. Thus $`R\le r`$ even with empty consumptions. Labels, their input projections and the order of their repeated visits are common within each record.

## Which substitutions preserve the promise?

Take the paths of a single record, with prefix set $S$. Choose one donor per label for all visits of that label. From this donor take both the first bits and the continuation bits advanced over in its visits. The resulting input has an accepting run.

Indeed concatenate the visits. During a visit from cursor $i$ to cursor $j$ the reads are of consumed positions and possibly the symbol at $j$. Donors agree on that symbol by the event record or the final marker. This includes stalls with $`i=j`$, and the initial input symbol either belongs to the first consumption or is fixed by a stalled event. The first visit starts at zero on the common tape. When a tile is active its contents match its donor. All other tiles are idle during this visit in every donor. At a mark the post-write snapshot permits a new donor on the old tile, including when the marking step crosses. A crossing fixes the next head location and the control state is recorded. The final visit needs only to accept. This is an actual computation on the mixed input, possibly with a different duration. No external clock participates in a transition.

For each label $l$ put

```math
D_l=\{i:a_i=l\},\qquad E_l=\{i:b_i=l\}.
```

The sets $`E_l`$ index the continuation in **source** coordinates, so the physical bit at the destination of $i$ should equal $`x_i`$. For $`x,z\in S`$ suppose $`x|_{D_l}=z|_{D_l}`$. Use $z$ on label $l$ and $x$ everywhere else. The input prefix remains **exactly** $x$. The continuation can differ from $`P_m(x)`$ only on destinations of $`E_l`$, at most $H$ positions. Therefore

```math
x|_{D_l}=z|_{D_l}\quad\Longrightarrow\quad
x|_{E_l}=z|_{E_l}. \qquad (3)
```

Only rejection at that prefix was used. The switch may involve many disconnected visits, some before the end of the first half. The rest of the computation need not run with the donor's original timings. Determinism on a shared input prefix is unnecessary.

## Recovering a record class

Order the labels arbitrarily. Save the coordinates $i$ for which $`a_i`$ comes before or equals $`b_i`$. Process the labels in order. All bits in $`D_l`$ are known when $l$ is processed. An unsaved bit of $`D_l`$ already belonged to $`E_j`$ for a preceding label $j$. By (3), $`D_l`$ determines $`E_l`$ on this class. Thus the saved coordinates distinguish all prefixes in the class. Reverse the order. Every split coordinate is saved just once across the two orders. Use the cheaper order to get

```math
|S|\le 2^{m-F/2}. \qquad (4)
```

This need not fix any particular split bit. With two labels and two crossed coordinates, $`D_1=E_2=\{1\}`$, $`D_2=E_1=\{2\}`$, the two words $`00,11`$ obey (3) and attain equality. Independent choices from the two words can break agreement only with a prefix outside this set. Disjoint such pairs also attain equality. This checks the loss in the two-order argument at the level of the projection constraint.

If **every incorrect pair** is rejected, including outside the promise, any split bit varying across donors can instead be broken by using different donors at its two labels. No other bit can repair it. The stronger bound is then $`|S|\le2^{m-F}`$, as in the parent. Global rejection alone need not imply acceptance on unpromised correct pairs.

## Accounting once for the paths and once for the descriptions

Choose $`w=\lfloor\alpha p\rfloor`$ and $`c=\lfloor\beta p\rfloor`$ with small positive constants. For $`k\ge2`$ we have $`5p\le m\lt20p`$. With any fixed upper bound $`s_0`$ on $s$, equation (2) and $`\binom{n+r}{r}\le(e(n+r)/r)^r`$ give

```math
\limsup_{m\to\infty}\frac{\log_2 U+r}{p}
\le s_0\alpha\log_2 g+\beta\log_2\!\big(30qe(1+40/\beta)\big).
```

Choose $`\alpha,\beta`$ so this is strictly below $`1/80`$. By (1) we have $`F\gt p/20-r`$. Using (4), for a fixed initial tape the fraction of the entire prefix cube covered by these correct fast prefixes is at most

```math
U\,2^{-p/40+r/2}\le 2^{-p/80}\le 2^{-m/1600}. \qquad (5)
```

Choose a constant $`b\gt0`$ with $`bm^2\le wc`$ eventually. This is a statement about the **union** of the fast promised prefixes across all catalogues served by the same tape. For each prefix take any one of its qualifying paths. Pasting back into that prefix uses its own rejection guarantee even if the second donor was promised only in another catalogue.

For a fixed description take this union $B$. A uniform ordered sample of $M$ distinct words has probability at most $`(|B|/2^m)^t`$ that $t$ designated positions are all in $B$, by sampling without replacement. Set $`t=\lceil M/2\rceil`$. Union over the subsets of positions and the fewer than $`2^{L+1}`$ binary descriptions of length at most $L$ to bound the probability that **some** such preparation serves the catalogue and has at least $t$ fast positives by

```math
2^{L+1+M-mt/1600}. \qquad (6)
```

For example take $`L=\lfloor mM/10000\rfloor`$. This is exponentially small in $mM$. Any fixed delimiters can be included in the binary format, adjusting the constant if needed. The value $m$ is common and contributes no choices. For all $M$ paths to be fast the $`2^M`$ factor can be dropped and $t$ replaced by $M$.

**Even arbitrary preparation costs movement.** Group descriptions by the first $`u+1`$ physical cells at positions zero through $u$, with at most $`g^{u+1}`$ possibilities. Negative positions are initially blank. For prefixes with an accepting path of at most $u$ moves, take such a path from any qualifying preparation in the group. Replace all other initial cells by blanks in the analysis. No such path can distinguish this replacement. Every pasted visit is at its original absolute work positions, so **even if the pasted path takes longer**, it never reads any additional initial cell. It is therefore valid on the original preparation for the prefix being held fixed. This justifies (3) under the truncation without any bound on the rejection time. Now take $`u=\lfloor\eta mM\rfloor\le wc`$ with $`\eta\gt0`$ small enough that $`\eta\log_2 g\lt1/10000`$. Repeat (6) with $`(u+1)\log_2 g`$ replacing $`L+1`$. This proves the second assertion. Taking a smaller fixed proportion of designated positions in both estimates gives the stated fraction variant.

## A list of allowed continuations

There is another weakening of exactness. Require acceptance of the correct continuation but allow up to $K$ distinct accepted continuations per promised prefix, including the correct one, anywhere in the cube. Count a suffix if **any** run accepts. Take $`\rho=1`$ for the record. For $`x\in S`$, let $`t_l(x)`$ count distinct projections on $`E_l`$ among donors agreeing with $x$ on $`D_l`$. All combinations over labels give distinct accepted continuations of that same prefix. Therefore

```math
\prod_l t_l(x)\le K,\qquad |S|\le K\,2^{m-F/2}. \qquad (7)
```

For the second inequality use the cheaper label order from (4). Given the saved bits, let a decoder sample uniformly among the $`t_l`$ alternatives at each label, as determined by its now known $`D_l`$. Fail if a choice is inconsistent or unavailable. A particular consistent word has probability at least $`1/K`$ of being recovered by following its own projections. These events are disjoint because the final word is determined. This costs just one factor $K$ for the full reconstruction. The argument works also under the truncation above because every combination stays in the common physical region.

Equation (5) therefore still gives an exponentially small fraction after multiplying by $K$ when, for example, $`K\le 2^{m/3200}`$. Both lower bounds survive with adjusted constants. The small-list and small-radius conditions are separate sufficient conditions. A radius condition allows arbitrarily many acceptances far away.
