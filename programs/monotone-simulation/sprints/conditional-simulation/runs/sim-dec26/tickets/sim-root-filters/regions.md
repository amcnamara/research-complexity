# A common supplier, context and pair of distributions

Use [the supplier and fixed K3 parameters](patch.md#model-and-fixed-seed). For every sufficiently large length, **before** choosing any filter or distribution of tests, fix one polynomial supplier and one pair of laws per start in $`[\lceil m/32\rceil,\lfloor m/24\rfloor]`$. The supplier is conditional on an original polynomial supplier. Its price is explicit below. This extends [the single false region](patch.md#three-positive-guards) to many overlapping regions, with one common positive word at the terminal.

## Essential positions and the price of avoiding names

Fix $`0\lt\eta\lt1/2`$. Write

```math
 d_0=\lfloor\eta k/32\rfloor,\qquad D=3r,\qquad t_*=\lfloor d_0/16\rfloor,\qquad\space
 p_t=\binom{d_0-t}{D}\big/\binom{d_0}{D}\quad (0\le t\le t_*).
 \qquad (1)
```

Use the [distance crossing](patch.md#a-protected-set-of-false-inputs) at deficit $`d_0`$ to take a set $`Q_*`$ of size $`\lfloor m/16\rfloor`$, a missing set $`B_*`$ of size $`d_0`$ and a minimal witness $`I\subseteq Q_*\cup B_*`$ of size $l$. Then $`I\setminus Q_*=B_*`$.

In $`Q_*\setminus I`$ reserve $s$ disjoint stocks $`R_0,\ldots,R_{s-1}`$. Take $`|R_0|=\lfloor\eta m/256\rfloor`$ and $`|R_j|=\lfloor\eta m/(256s)\rfloor`$ for $j$ positive. Let $`R=\bigcup_j R_j`$. Take

```math
 N=\lceil m^5 2^{D+6}\rceil
```

independent entries in a list. Each entry $i$ takes a uniform $D$-subset $`B_i`$ of $`B_*`$ and a uniform $`(D+1)`$-subset $`C_i`$ of $`R_0`$. Also take one uniform point $`z_{ij}`$ of each $`R_j`$ for $`j\ge1`$. All these choices are independent. Put

```math
 E_i=C_i\cup\{z_{ij}:1\le j\lt s\},\qquad\space
 J_i=(I\setminus B_i)\cup E_i,\qquad Q_i=(Q_*\setminus R)\cup J_i.
 \qquad (2)
```

Thus $`|J_i|=l+s`$ and $`\delta(J_i)=\delta(Q_i)=D`$. Indeed $`Q_i\subseteq Q_*\cup(B_*\setminus B_i)`$ adds only $`d_0-D`$ positions outside $`Q_*`$, and $I$ supplies the reverse bound.

Fix a list with both properties below.

1. For distinct $`i,h`$, $`|C_i\cap C_h|\lt r`$.
2. For **every** fixed set $S$ of $`t\le t_*`$ named positions in the entire cube, the fraction of entries with $`S\cap(B_i\cup E_i)=\varnothing`$ is at least
   $`(1-1/m)(1-O_\eta(rt/m))p_t`$. For $`S\subseteq B_*`$ the fraction is between $`(1-1/m)p_t`$ and $`(1+1/m)p_t`$. The fraction is exactly one at zero names.

For the first property, conditional on one entry the probability of a bad second one is at most

```math
 \binom{D+1}{r}\left(\frac{D+1}{|R_0|}\right)^r\space
 = 2^{-\Omega(r\log(m/r))}.
```

This beats $`N^2`$ by a diverging factor. For the second property, avoiding the names in $`B_*`$ has probability at least $`p_t`$, with equality when all names are there. Each individual name in the stocks has probability $`O_\eta(r/m)`$ to be drawn. Their union bound costs at most $`O_\eta(rt/m)=o(1)`$ since $`t_*=O(k)`$ and $`rk/m=O(\ell^{-3/2})`$. The stock choices are independent of $`B_i`$. Eventually $`D\le d_0/2`$, so $`p_t\ge(1-2t/d_0)^D\ge 2^{-D}`$. The expected number of avoided entries exceeds $`16m^5`$. A multiplicative Chernoff bound at relative error $`1/m`$ fails with probability at most $`2\exp(-16m^3/3)`$ per set. Sum over at most $`2^m`$ sets and combine the two estimates. No test of these properties is a gate in the circuit.

## Simultaneous supplier validity

Use (1) of [the patch](patch.md#three-positive-guards), keeping its true guard $T$. In $G$ replace the first factor by the AND of $`[|x\setminus Q_i|\gt r]`$ over the list. Use one $`H_i`$ per entry with $`Q_i,J_i`$ as the two sets. OR all the guarded outputs as before.

At a true low input all $`H_i`$ vanish and all the new outside tests pass. The former proof applies. On a false upper input any active $`H_i`$ requires $`|x\setminus Q_i|\le r`$ and $`|x\cap J_i|\ge l`$. For $`h\ne i`$,

```math
 |J_h\cap Q_i|\le (l-D)+(r-1)+(s-1)\lt l-r .
 \qquad (3)
```

The first summand counts original witness positions, the second the common first stock, the third all remaining stocks. Consequently $`|x\cap J_h|\lt l`$. At most one new branch can fire, and when it fires $G$ is off. Otherwise the old false answer or the zero head suffices. This checks **every** local test, including potential interference between different entries. The retained bits and unary addresses remain valid on arbitrary inputs by the same OR argument. If the original supplier costs $S$, the new cost is at most

```math
 S+O\big((m+r)^3+N(m+r)^2\big)=S+n^{O(1)} .
 \qquad (4)
```

Use shared counts for the original guards, separate positive counts and masks at each entry and the final binary ORs. All entries have the same constant output address when active. On the special rows in [the single-region table](patch.md#the-entire-lower-family-under-one-upper-execution) use filler positions outside $`I\cup R`$, including the reserved extra bit. Equation (3) excludes the other branches on every listed false row of total at most $`m+r`$. The true root row is a required test. At the true terminal $I$ no $`H_i`$ can fire since $`|I\cap J_i|=l-D`$. For a proper terminal subword the size alone excludes them all. Thus both replays and [every downward terminal probe](patch.md#all-downward-terminal-probes) retain their exact meanings.

## Fixed distributions in one restricted context

Let $`a=\lfloor\eta l/(16s)\rfloor`$. Choose $`s-1`$ disjoint groups $`P_j`$ of $a$ positions each in $`I\cap Q_*`$. At a start $p$ choose one fixed extra point $e$, a fixed filler of size $`p-l-u`$ and $`2u`$ more filler positions, where $`u=\lfloor\eta(p-l)/8\rfloor`$. All these sets are disjoint in $`Q_*\setminus(I\cup R)`$. They fit since $`p\le m/24`$ and $`|R|\le\eta m/128`$. Add a uniform $u$-subset of the $`2u`$ positions to the fixed filler, giving $A$.

Use the positive law on $`A\cup I`$. Use the negative law on $`A\cup J_i\cup\{e\}`$ with $i$ uniform independent of $A$. This gives a coupling sharing the whole filler, with $`\binom{2u}{u}=2^{\Theta_\eta(m)}`$ possible fillers. Both laws use the complete executions of the same supplier, with common input address $`m-p`$, first large loss at zero, replays of length $`r+1`$, terminal weights $`l,l+s`$ and the same output addresses. Each positive is pivotal at all positions in $`B_*`$, and each upper row has deficit $`3r`$, within the original sparse false tolerance eventually. The third row of the patch is also available for **every** $l$-subset of the particular $`J_i`$.

Use the following blocks for the [joint restriction](https://github.com/amcnamara/research-complexity/blob/42becc400310cd7209de1919515f3b62efac8b49/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-boundary/transport.md#price-of-observing-all-increasing-column-tests).

* Block zero contains $`B_*`$, $`R_0`$, $e$ and the $`2u`$ variable filler positions.
* For $`1\le j\lt s`$ use $`P_j\cup R_j`$.
* On the remaining positions use stable blocks. Write $`t_0=7|\mathcal F|r`$, with $`\mathcal F`$ the fixed set of nonconstant upward column tests. Take $`B_s\ge 4t_0/\eta`$ stable blocks, increasing the constant in the original $`O_\eta(r)`$ partition size if necessary. Distribute the remaining positions of $I$, the fixed filler and all other remaining positions separately as evenly as possible over those blocks. Empty blocks are allowed.

In block zero the full-column count increases from $`d_0`$ to $`d_0+1`$. There is one additional column with only the original and pre-loss words present. The $u$ variable filler ones have this latter type on both sides. In every other changing block the full-column count increases from $a$ to $`a+1`$. Every nonconstant positive column test gains at least one in each changing block. Its global gap is $s$ or $r$. Outside these blocks all bits are fixed identically. The changing blocks have total size $`d_0+|R|+1+2u+(s-1)a\le\eta m/4`$ eventually, since $`p\le m/24`$ and $`k=o(m)`$. They contain at most $`d_0+(s-1)a\le\eta l/8`$ positive terminal ones and $`u\le\eta(p-l)/8`$ positive losses.

The assignment tests apply to **every** union of at most $`t_0`$ blocks. For the universe, positive terminal and positive loss sets of sizes $`w=m,l,p-l`$ respectively, the stable blocks in such a union contribute at most $`t_0w/B_s+3t_0\le\eta w/4+3t_0`$ positions by the three roundings. Since $`t_0=o(\min(l,p-l))`$, even adding all changing blocks stays below $`\eta w`$. This bound holds uniformly over the variable filler. So the same partition passes all three tests of [the first restriction](https://github.com/amcnamara/research-complexity/blob/8606f12bff613c6f268d48384bcc45fb7fce2e10/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-root-shift/shift.md#fixing-the-joint-pattern-and-charging-the-wires) for every positive. It can be placed first in the covering list. The weights, addresses and count labels of this restriction are constant per side across both laws.

This exhibits **one** admissible context, with actual positive and negative rows of that context. We impose no smaller promise when defining which filters serve the full context. Any guarantee on all of it must in particular serve these laws. They are explicit test distributions and have no asserted hardness against arbitrary positive circuits.

## Checks

[Regions.lean](Regions.lean) checks the sparse overlap inequality, uniqueness of the active region under the stated hypothesis, low and high arithmetic, the use of essential positions and the count increment. [regions.py](regions.py) uses a small single-witness control with $`r=4`$, $`D=12`$ and 14 essential positions. It exhausts 91 possible removed sets, using an explicit list with some overlapping stocks. It checks 8,190 ordered comparisons of different regions, 4,368 lower choices with replay and 273 upper choices. Over 1,686,102 ordered pairs of distinct named positions the smallest number of untouched entries is one. With one name the minimum is 13, and with zero it is 91. The test includes two names for illustration independently of the asymptotic cutoff $`t_*`$. It also checks 2,002 counts for the regular blocks used below. The existence of the common list at the stated large parameters is by the probability proof above.
