# Square-root controls with every observer mask

The [power bound](proof.md) must tolerate many different sets of active tiles. Here are two tasks on the **same** domain with the full set of $`2^w`$ masks and optimal separate lengths two and one. The larger chain costs have orders $`\sqrt w`$ and one. Even very large masks can carry an arbitrary table on an isolated row of the hard task. Thus a universal exponent saving cannot exceed $1/2$.

## Domain

Let $`m\ge2`$ be an integer. There are $`4m`$ cyclic rows, with positions $`z=(u,i)`$ for $`i\in[m]`$. A supplier holds an interval $B$ of $m$ consecutive rows, a word $`r\in[m]^B`$ and an independent three-entry word $`A\in[16]^3`$. Require $`P(x,z)=[u\in B,\ i=r_u]`$.

An observer holds a slot $`J\in[3]`$, proposal $`v\in[16]`$, bit $b$, arbitrary subset $G$ of the positions and a bit table $V$ on $G$. Require $`Q(y,z)=[z\in G]`$. In the observer alphabet require equal table values on every pair of cells in $G$ that a single supplier can hit. Precisely, two distinct cells can be hit together if and only if their rows are different and lie in a common interval of length $m$. This condition on $V$ is independent of the actual supplier. Every $G$ is possible.

The hard and easy outputs are respectively

```math
[A_J=v] V_z,\qquad [A_J=v] b .
```

Each is common to all active hits of the given pair. The exact sender knows the hits and can send the common answer, with a default on no hit. Varying the observer on a fixed legal question forces at least one bit.

There is a column cover of size $`4m^2`$. For the reverse bound sample the interval start uniformly, its word uniformly, and one of its $m$ legal questions uniformly. Fix the extra word. If a rectangle has positive mass, its $k$ right questions have distinct rows in a common interval. The interval contains all required rows with probability at most $1/4$, its word fits with probability $`m^{-k}`$, and the question is among them with probability $`k/m`$ conditional on fitting. Thus the mass is at most $`1/(4m^2)`$ since $`k\le m^{k-1}`$. Averaging the fractional cover constraints gives $`w=4m^2`$.

## Both first bits are needed

Use the [slot equality test](https://github.com/amcnamara/research-complexity/blob/c2666a2b0814c265d8ee36d96849d56bcbd5f7b2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/labels.md#the-label-test). Select two slots uniformly and independently color their alphabets by balanced binary colorings. Send the two colors. On a selected proposal accept color agreement, otherwise accept with probability $1/30$. The true and false acceptance rates are $61/90$ and $29/90$. Rounding the public distribution to dyadic probabilities within total variation $1/180$ keeps both guarantees. On acceptance return the indicated table value or bit.

Fix the interval, word and reader at a hit. Take both bits of interest to be one by a constant table and $`b=1`$. Any shorter first code solves slot equality with one bit. For uniform independent entries, compare the true proposal to a fresh uniform proposal at an independent uniform slot. Pointwise success requires acceptance gap at least $7/24$. On a fixed tape write the sent bit as a sign $F$. The gap is at most the mean over slots of $`\mathbb E|\mathbb E[F\mid A_j]-\mathbb EF|/2`$, by total variation. The three centered projections are orthogonal, so their squared norms sum to at most one. This gives $`1/(2\sqrt3)\lt7/24`$, also after tape mixing.

## Dense masks and conflicting labels

For each target row $u$ take the whole row and any subset of the $`2m+1`$ rows at cyclic distance at least $m$ from it, choosing cells individually in those rows. Every labeling of the target row is legal with a constant on the other chosen cells. No supplier can hit both parts. Even requiring at least half of the far cells still gives at least $`2^{(2m+1)m-1}`$ masks for this row. For any fixed such mask the target admits $`2^m`$ patterns and every pair of its positions can receive opposite labels. The same questions can participate in multiple hits under other masks. Indeed all cells in adjacent rows can be hit in pairs, so the graph of possible co-occurrences on the full grid is connected.

These masks exercise the quantifiers of the [surviving-path estimate](tails.md#returning-on-good-paths). Taking a union bound over observer masks would cost an exponential factor in the tile count. Its actual application fixes a returning pair and chooses a path separately for each observer. The number of returns tested is controlled by tiles and pairs. The [mask count comparison](https://github.com/amcnamara/research-complexity/blob/d27c79c0b89208cbdaf331e5fcb8e5c7089d81e2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/observer_masks.md) cannot distinguish the two tasks by the number of masks.

## Chain optima

The easy task passes the slot test and sends the resulting bit. In the hard task send also the interval start. On a rejected proposal report constant zero. On acceptance, look among active cells in the interval. If at least two rows occur, all these cells agree, by comparing each to one in a different row. Send the common bit. If only one row occurs, send its $m$ entries with arbitrary defaults at inactive positions. The reader indexes this list by its column. A flag distinguishes a list from a constant. Pad all responses. This gives both lengths $`O(m)`$.

Conversely fix a match and an interval, choose a uniform word and a uniform target row in the interval, independently. Use the whole target row plus all its far cells, zero on the far cells, and an independent uniform $m$-bit table on the target. The actual question is the word entry in the target row. This embeds the [square table](https://github.com/amcnamara/research-complexity/blob/eae10f8adb525e4a6c5db91cc6b6092ec32c4153/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-chain/tradeoff.md#converse-with-the-actual-conditional-index) even with dense masks. Here is a direct test that charges any redesign of both maps.

For a menu of at most $`2^d`$ scores, each an average of $m$ independent variables in $`[0,1]`$, the expected maximum exceeds the largest mean by at most

```math
\frac{d\ln2}{ms}+\frac{s}{8}
\qquad(s\gt0).
```

For each score, the exponential moment at $s$ of its centered **sum** is at most $`\exp(ms^2/8)`$, by the bound $1/4$ on the tilted variance of each summand and integration twice from zero. Sum the moments over the menu and apply Jensen. Different scores may use the same variables.

Fix a tape. For each possible supplier message, score a word by averaging success over rows and the fresh table at each row. This is an average of $m$ functions of the respective independent word entries. If the first length is at most $`m/128`$, the menu bound at $`s=1/4`$ charges at most $1/16$ for the actual message selection. At a fixed message and row it remains to average over an independent uniform column and table. Each possible report gives a fixed vector of $m$ predictions, with mean agreement $1/2$ over the table. Apply the same bound to agreement with the independent table bits. A report of at most $`m/128`$ bits adds at most $1/16$. Success is therefore at most $`5/8\lt2/3`$ on this law, also after mixing tapes. This proves the asserted lower bound against arbitrary chains.

The controls bound the possible exponent. They leave a gap between the square-root scale and the power in the general theorem.
