# Disjoint sets of genuine NOs at the full scale

**Stronger intersection test · [source](../../../../../../OBLIGATIONS.md).** There are arbitrarily large fixed lists of ordinary readers such that, on the same typical planted YES, **each** reader admits exponentially many nearby genuine NOs preserving its stopped boundary records. Yet **no two** readers in the list admit even one common such NO. The obstruction holds even for different choices of boundaries and for filtered crossing lists. It rules out a fixed positive success mass for this transfer even when different machines may succeed on different draws.

Use $N,B,F,S,Z,Q,D$ and all conventions of [the field proof](sums.md#addressing). A reader is a full-domain exact deterministic decider in the [blank-start model](ports.md#the-machines-are-uniform). Both verdicts start their fresh reads at the same actual configuration for that reader. A record test uses the [crossing criterion](ports.md#statement-and-quantifiers) on the reader's data strip. Thus for constants $`c,w\gt0`$ stop at $`\lfloor cBZ\rfloor`$ post-marker work moves or halt. Require agreement of leftward crossing states filtered to two designated states, on some set of edges meeting every interval of $`\lceil wZ\rceil`$ consecutive internal edges. Write $`R_T(y,z)`$ for passing this test on reader $T$ at its assigned constants. All constants below are independent of length.

## Quantifiers

There is one countable family of fixed readers with both properties below.

1. Give every member $T$ its own arbitrary $`c_T,w_T\gt0`$. Fix $`C_0\gt0`$ and any integer $`h\ge2`$. There are $h$ fixed members including the fresh reader and one infinite arithmetic progression of exponents $n$ on which, for all large $n$, they each use exactly $2B$ read moves on every continuation of $F$. For every planted $y$ and **every** $z$ with $`0\lt\mathrm{dist}(y,z)\le C_0 Z`$,

```math
\sum_{T\ {\rm selected}} {\bf1}\{R_T(y,z)\}\le 1 . \qquad (5)
```

2. There is a choice of the individual $`c_T\gt0`$, with $`w_T=1`$ for all $T$, such that for $`C_0=33`$ the selected readers in part 1 also have the following property. Except on one set of seeds of probability $`2^{-\Omega(Z)}`$, **each** reader admits at least $`2^{16Z}-2^{8Z}`$ genuine NOs within distance $33Z$ that pass its own test. In fact, each of its witnesses preserves the full stopped port data at a grid of spacing at most $Z$, with a matching read count and at least the required number of later moves. The pool and grid can depend on the reader. The exponent constant can depend on the finite list.

In part 1 one can prescribe the fresh reader's budget and spacing, and **then** choose just one folded reader that defeats simultaneous matching for every positive fixed budget and spacing of the added reader. The particular progression on which signals have finished can be restricted to sufficiently large lengths as needed. This is consistent with [the finite-list theorem](https://github.com/amcnamara/research-complexity/blob/95949b193d4b85e9cce483cfd5368cd45d61c6cb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md#quantifiers). That theorem can decrease the first reader's budget **after** learning the whole list.

## Holding several folds on one strip

For parameter $g$ in [the sums construction](sums.md#folds-and-periods), put $`a(g)=m^p=2^{kp}`$. Every coset of every direction for $g$ stays within an aligned packet of $a(g)$ slabs. Put the consecutive slabs of a packet on that many tracks, with one cell for each $v,x$. Each cell now sees all the needed columns for that position inside the packet. For each direction it can compute the sum of the squared column weights contributed by this packet at that cell, by a function of the scanned symbol alone. Partial sums along the strip give exactly the required $p$ integers $`E_j`$. For fixed $g$ the alphabet, function and number of counters are finite and fixed. The same works for any larger power-of-two packet containing these packets. This step combines **all** the folded tests without adding a single extra fresh pass.

Index readers by finite sequences $`\sigma=(g_1,\ldots,g_{i-1})`$ of allowed powers of two. The empty sequence is the fresh reader. The reader uses

```math
a=\max\big(\{1\}\cup\{a(g):g\in\sigma\}\big)
```

tracks and computes all earlier energy tests. Repeated parameters may be retained. When a targeted length is large enough, $a$ divides $Q$. Earlier energy tests use the actual predefined bands at the current length. One such reader has a fixed finite alphabet and control, however large $a$ is. There is no length-dependent enlargement of its alphabet.

Use a lead-in of $B/a$ moves, then $B$ advances moving right, with $a-1$ returns of $D$ moves between rows in each packet. There are $`B/(aD)`$ packets. The read therefore costs exactly $2B$ moves. At $a=1$ this is the original fresh read. At the marker first send all earlier integers, each in a known fixed-length field, across the whole strip of length $B/a$. By [the folded scan calculation](ports.md#the-folded-machines) this takes $`O_\sigma(B\,\mathrm{poly}(n))=o(BZ)`$ steps. Every internal edge sees the same concatenated string, as an initial segment of its filtered crossing list.

## Each reader can also add a fresh test

On the same data the reader performs the [fresh observations](ports.md#the-fresh-strip-machine) at a new parameter $g$ that varies along lengths. This does **not** require tracks for $a(g)$. Use the following implementation.

* Compute the first-$Q$-slab calibration from its packed representation. Relative indices identify the packet, track and physical cell. The sample is a prefix of the data strip. Full scans and a fixed number of extra scratch tracks suffice with the earlier polynomial in $Q$ and $n$ and constants allowed to depend on $\sigma$. Use it for the whole fresh test, regardless of which track later supplies a logical slab.
* Process the physical strip in blocks of $gD$ cells. Each contains $g$ packets and hence $ag$ logical slabs. On each of the $a$ tracks, a logical slab occupies $D$ successive cells. Its Toeplitz product, stable splitting by argument and local sums have exactly the same physical length bounds as before. No sum in the fresh test needs two slabs. Make the necessary passes separately on each fixed track, using scratch space again after sending its marks. The prefix can install the same string of diagonal bits for each slab. Use a deterministic order of tracks and directions.
* Concatenate the transmitted strings across each such block as in [the edge procedure](ports.md#making-the-observations-visible-on-work-edges). Use the same two designated states. The earlier energies have known length. After removing them each edge in a block supplies that block's fresh observation, starting with the calibration header in the first block. Agreement there fixes the parsing of all the other blocks.

The leading term of [the cost bound (4)](ports.md#the-fresh-strip-machine) is unchanged up to a fixed factor depending on $\sigma$. There are still $B/D$ logical slabs. Each main bit travels $gD$ cells, and the work on one logical slab uses an interval of length $D$. Fixed-track access, the control for iterating the tracks, moving calibration data, and empty passes either have a factor depending only on $\sigma$ or cost $`o_{\sigma,g,\mu}(BD)`$ in total. In particular for the **fixed** reader the total steps through all its signals are bounded by

```math
K_\sigma B D\, f(g)+o_{\sigma,g,\mu}(BD),\qquad
f(g)=g^{-2}+r^{-1}+g(g^{-2}+p(k+1)/r)\ \longrightarrow\ 0 , \qquad (6)
```

where $k,p,r$ depend on the current $g$, and $`K_\sigma`$ is independent of $g$. The assumptions on size, scratch space and divisibility hold eventually for every fixed $\sigma,g$. Use the same targeted batches, parameter disablements, counted preparation and exact fallback as [before](ports.md#the-machines-are-uniform), with constant factors for the fixed packet. The number of stored bits in the fresh copy is $B$ and the number of its occupied work cells is $B/a$.

## Choosing the progression

Let $`\pi_i`$ be the prime at index $i$, starting at two. On even $n$ a reader indexed by a sequence of length $i-1$ sets

```math
g=2^{2+\nu_{\pi_i}(n/2)} .
```

Each reader uses its own fixed prime. The empty sequence uses exactly the earlier schedule. Start with that reader. At step $i$, for the already fixed reader $`T=T_\sigma`$, choose $g_i$ large enough that

```math
g_i\gt 2^{18}\max(C_0,w_T)+2,\qquad K_\sigma f(g_i)\lt c_T/2 .
```

Append this parameter to obtain the next reader. For a finite list take $h$ steps including the last choice of fresh parameter. To impose $`g_i=2^{\ell_i}`$ for every step it suffices to take

```math
n=2\left(\prod_{i=1}^h\pi_i^{\ell_i-2}\right)
\left(1+b\prod_{i=1}^h\pi_i\right),\qquad b=1,2,\ldots .
```

At all sufficiently large such lengths the observations have finished by each reader's own budget. Each block has more internal edges than the required spacing. If a word passes for readers $i$ and $j$ with $`i\lt j`$, reader $i$ supplies all fresh tests at $`g_i`$ while reader $j$ supplies all their corresponding energies. [Inequality (3)](sums.md#a-quantitative-intersection-bound) then forces equality of the words within the allowed distance. This proves (5). For just two readers only the first fresh parameter matters. After it is selected the second reader's older energies finish below any fixed positive budget, and an arbitrarily large fixed spacing still gives an edge in its strip.

## Each separate pool is large

Here is the individual choice of constants in part 2. Apply the [fixed-list proof](https://github.com/amcnamara/research-complexity/blob/95949b193d4b85e9cce483cfd5368cd45d61c6cb/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-pairs/joint.md) separately to each fixed reader. That statement was [independently checked](https://github.com/amcnamara/research-complexity/blob/5ff904a471858efdd24643c9892bfe0625bf5b65/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-shared/review.md). We specify the minor change of stop and the actual boundary consequence here.

Use $R$ for the sufficiently large **constant** list parameter of that proof covering the single reader, with $`R\gt2`$. Its alphabet and control are finite even for an arbitrarily large fixed track count. Put

```math
W=\lfloor D/R^8\rfloor,\qquad
c_T=2^{-21}R^{-20},\qquad w_T=1,\qquad
P=\lfloor c_T BZ\rfloor\le\lfloor BW/R^{12}\rfloor .
```

The inequality holds eventually since $`D\gt Z/2^{18}`$. Choose the observation to stop at $P$ moves from marker arrival **before** constructing any shifts or choosing donor words. A prefix cut of an already matched longer observation could give different crossing lists because the visits within it might have different move counts.

For clarity, the changes to the estimates in the cited proof are as follows.

* Read stops stay at $RB$. The averaging argument now chooses shifts with at most $`2P/W`$ later boundary crossings. The number of later visits is at most one more. The observation still stores the post-marker move sum for each tile used as a donor. Count full headers only for tiles touched during the read, as in [the review's accounting](https://github.com/amcnamara/research-complexity/blob/5ff904a471858efdd24643c9892bfe0625bf5b65/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-shared/review.md#L115-L129). Keep all other tile visits on the reference. The whole-tile length estimate decreases under this substitution.
* The overloaded-tile test and fresh-coordinate calculation are unchanged. The interval length is $`H=Q\lfloor W/(R^3Q)\rfloor=\Theta_R(Z)`$. The exceptional mass is $`2^{-\Omega_R(Z)}`$. The short-record argument and product still give at least $`2^{16Z}`$ different words in a common set of at most $33Z$ allowed edit positions for this reader. The catalogue of at most $`2^{8Z}`$ YES tables excludes any true early accepting halt and leaves the claimed number of genuine NOs.
* At the lengths under consideration the read uses $2B$ moves, so the read stop never applies. Replaying whole visits in the reference order preserves entry and exit states at every tile boundary. Fixed input cursors, held symbols at the ports and the agreement on all remaining inputs of the donor tiles ensure these are real trajectories on the chosen words. At the marker the concatenation has exactly $P$ moves. If its last move is followed in the replay by stationary steps, none supplies a further crossing. Thus the actual crossing lists through the specified stop agree. The grid spacing satisfies $`W\le Z`$, giving the required set of edges.

Choose these constants once for the countable family, **then** select the readers as in part 1. A union bound over just the $h$ selected members gives a simultaneous typical set. Every single reader has the large supply above. By (5) these supplies are pairwise disjoint even under the relaxed observation. No independence between readers' errors or witnesses is assumed.

## Consequence for the next proof

Suppose a law retains all the planted positives and has only genuine negatives with the same prefix and at most $`C_0 Z`$ changes. The conditional negative may itself be randomized. For every assignment of fixed positive budgets and spacings to the family, (5) gives

```math
\sum_{T\ {\rm selected}} \Pr[R_T(y,z)]\le1
```

on the progression. Thus for some fixed selected reader the probability is at most $1/h$ infinitely often. In particular

```math
\inf_T\liminf_{n\to\infty}\Pr[R_T(y,z)] = 0 .
```

This rules out even a common positive lower bound on these per-reader probabilities. A different good event for each reader does not avoid it. The same reasoning works if the test includes an escape for YES reads exceeding $AB$ at $A=2$, since none of these reads exceeds the cap on the chosen lengths.

The running-time question has a different success event. Both words may take a long time **after different boundary signals**. These exact deciders may have an expensive fallback and the construction supplies no short rejecting continuation. A viable transfer must tolerate different crossing states, omit sufficiently long stretches of edges from the match, or charge some machines directly without a matched observation. The collection here even permits distinct histories to be deliberately reported by computations that are cheap on the post-marker scale. Proving that their *first differing signal* already costs that scale would fail on these examples.
