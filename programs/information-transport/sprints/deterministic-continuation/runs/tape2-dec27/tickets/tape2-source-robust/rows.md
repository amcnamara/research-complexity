# Which row changes can give a genuine NO?

**SOURCE · deterministic reductions for partial replay.** Keep the $132$ readers of [the horizon result](https://github.com/amcnamara/research-complexity/blob/feb235d6c85664cdad2c4fa453a76c74fa545413/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-horizon/horizon.md#model-and-event) at the pinned revision, with its exact model, clocks and arbitrary common partitions. These reductions hold for **every** original reference. They require no probabilistic statement about the ordered graph.

## Scales and errors

Use binary logs, fixed rational $`0\lt\mu\lt1/8`$ and sufficiently large even $n$. Put

```math
\begin{aligned}
N&=2^n,\quad B=N/2,\quad F=0^B,\quad S=\lfloor N^\mu\rfloor,\quad Z=S\lceil\log S\rceil,\\[0pt]
q&=\lfloor(\log Z)/2\rfloor-8,\quad Q=2^q,\quad D=Q^2,\quad 2^{16}D\le Z\lt2^{18}D,\quad l=\lfloor\log q\rfloor,\\[0pt]
s&=2^{\lfloor(\log(ql))/4\rfloor},\quad H=Qs,\quad X=D/H=Q/s,\quad g=2^{\lfloor(\log l)/8\rfloor}.
\end{aligned}
```

The suffix of $Fy$ is the original planted field word from the $D$ independent fair bits. For a candidate $Fz$ at Hamming distance at most $33Z$, let $`m_i`$ count, separately on reader $i$,

* one per suffix position where the work cells departed on its advance belong to different tiles, and
* one per tile boundary where the ordered rightward marker-crossing lists filtered to the two dedicated states differ.

Even a whole list of different bits at one boundary costs just **one**. Put $`m=\sum_i m_i`$. Each reader has its own partition, common to its two words, of width at most $`w_iD`$ cells. The fixed $`w_i\ge1`$ and time coefficients $`c_i\gt0`$ come after the readers. Use the step horizon $`\lfloor c_i BQ/n^{1/4}\rfloor`$ from blank or earlier halt, or the corresponding move horizon from the cut, or through halt. All include the reports by [the charged schedule](https://github.com/amcnamara/research-complexity/blob/feb235d6c85664cdad2c4fa453a76c74fa545413/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-horizon/schedule.md#from-blank-through-halt), and no later work uses the two states.

Call a row changed if the two raw strings of $H$ consecutive bits differ **after** replacing the first $`\lambda`$ suffix bits by zeros on both words, as these readers do. The protected region has $`\lambda=o(Q)`$ and lies in the first row. Write $W$ for the total number of changed rows over all groups.

## Gate slack before any graph argument

**If $Fz$ is NO then $`W\gt X`$.** The [original source count](https://github.com/amcnamara/research-complexity/blob/a25fd2cd27d2204b2334b5d75a723386275c0356/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-check-trade/review.md#source-histories-and-replay) gives a circuit of at most $`S/4096+o(S)`$ gates for $Fy$. Keep binary AND and OR, unary NOT, free inputs, sharing and output selection. A constant costs at most one.

Suppose $`W\le X`$. The actual difference is supported on at most $R=W+1$ whole rows, including the possibly changed description. Their contents can be arbitrary. Since $H$ is a power of two dividing $B$, each row has a single high address and all possible low addresses of length $`\log H`$. Put $`b_0=2^{l-1}`$ so $`q/4\lt b_0\le q/2`$. Use the following circuit for the difference.

1. Test each of the $R$ high addresses with a conjunction of literals at cost $`O(Rn+n)`$. It is enough to include the rows actually available, omitting any duplicate. This also keeps the difference zero on $F$.
2. Split the low address into a block number with $`H/b_0`$ choices and an index with $`b_0`$ choices. Decode each by prefix trees, using at most $`2H/b_0+2b_0+O(n)`$ gates. Form the OR for every subset of the $`b_0`$ index indicators with at most $`2^{b_0}+1`$ gates by adding one indicator to a previous subset.
3. For each row and block, AND the block indicator with the subset OR describing its desired bits. OR these within the row, mask with the high-address test and OR across rows. This costs at most $`2RH/b_0+2R`$ gates. Combine the resulting single bit with the planted output by XOR at constant gate cost.

In particular $`RH\le D+H\le2D`$, $`Rn=o(S)`$ and $`2^{b_0}\le\sqrt Q=o(S)`$. The gates added are at most

```math
4RH/b_0+o(S)\le32D/q+o(S)\le (96/2^{16})S+o(S),
```

since $`\lceil\log S\rceil\le3q`$ eventually. The total is below $S$ for either constant convention, a contradiction. The argument counts circuits for a fixed pair and uses no test of the verdict by a reader.

## The first gap can be ignored

The description is not assumed equal. The gap attached to it can carry many differing bits at few boundaries. The following argument gives it **zero** weight.

The [installed zones](https://github.com/amcnamara/research-complexity/blob/feb235d6c85664cdad2c4fa453a76c74fa545413/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-horizon/schedule.md#preparation) have fixed order, slots, gaps and reserves including at inactive sites. Their locations in the checked strips are determined by the dimensions. Each traversal receives an instruction at every physical site. The description changes the instructions. The [counted placement](https://github.com/amcnamara/research-complexity/blob/a3330eeb4984b63c9bb9c0255b7796420b84218b/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-preparation/cost.md#pricing-the-whole-batch) reserves the mask positions, advances the frontier by the emitted cells and clears computation scratch. Thus an inactive site does not compress the strip. In particular the raw near areas at distinct physical sites are separated by at least one gap of $gD$ cells. Eventually $`g\gt w_i+2`$ for all readers. This uses the fixed padded schedule of the named readers.

In any complete group other than group zero the $H$ positions of a row are all advanced in the near area of its assigned site on each reader checking it. There is at least one such group. The assignment for every group uses the same graph and maps. For edge $`e=(t,x)`$ in copy $`i_0`$, assignment $j$ routes to the left and right sites

```math
(x,i_0+d_j(e)),\qquad (\phi_t(x),i_0+d_j(e))
```

with addition modulo $Q$. The zero map is included. If any value of $`\phi_t`$ changes, use the zero assignment on the right. If any $`d_j(e)`$ changes, use that assignment on the left. In either case the same input row is advanced at different physical sites, so one reader pays at least $H$ mismatched positions. In fact **every** copy index of that edge moves on that reader. The value of each changed letter is irrelevant.

Consequently when $`m\lt H`$ the two words use identical effective injections and map values. Distinct coefficient strings with identical effective routing need no further distinction. The moment points, padding, field bases, fixed window allocation, site order and reporting paths coincide. The first row uses the same local zeros on both sides.

## Paying for a failed site

Use the effective common assignments when $`m\lt H`$. Count a site separately by group, assignment, side and physical index including its copy. Mark it failed if any of its row or bit moments differ. The number $b$ of failed sites across **all** these uses satisfies

```math
b\le m . \qquad (1)
```

For a nonterminal checked group, a different row moment changes a piece in a [fixed window](https://github.com/amcnamara/research-complexity/blob/feb235d6c85664cdad2c4fa453a76c74fa545413/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-horizon/schedule.md#traversing-and-reporting). At the old unique far offset the other word advances on the near side. This costs at least one departure mismatch. Distinct sites on this reader use disjoint windows.

For a changed raw-bit report, or a changed terminal row report, take one internal tile boundary of the site's own gap. The rightward list there is the prescribed concatenation, with fixed lengths, and all unrelated crossings are neutral. Different check values give different lists, whatever their internal Hamming distance. Gaps of distinct sites are disjoint. Use only one charge even if both reports at the site fail. These charges are disjoint on each reader, and (1) follows by summing counts. No assumption is made about the number of trips that differ within a list.

By the [two moment tests](https://github.com/amcnamara/research-complexity/blob/feb235d6c85664cdad2c4fa453a76c74fa545413/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source-horizon/horizon.md#what-agreement-forces), every unfailed site incident to a changed row has at least $p+1$ changed rows and $a+1$ changed bits, where $p=64P$, $`P=\Theta(\sqrt{q/l})`$ is the rank floor in exponential units and $`a=\lfloor Q/q^{12}\rfloor`$. Indeed an equal list of the first $k$ moments on distinct field points precludes a nonzero difference on at most $k$ positions by the square Vandermonde matrix. Apply this first to a differing column and then to the individual raw bits. No change to a check or to a reader is required.
