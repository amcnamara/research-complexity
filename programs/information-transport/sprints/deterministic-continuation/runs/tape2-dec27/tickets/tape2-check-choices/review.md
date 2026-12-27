# Testing the paired-choice source against arbitrary accepting paths

**CHECK of [SOURCE at the pinned revision](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.md).** The verdicts apply to the statement on `tape2-check-choices`.

| Claim | Verdict | Decisive check |
|---|---|---|
| Labels in (1) and single last-bit flips | **Confirmed** | A forbidden item costs two gates. A wrong payload or final flip activates even the unselected variables before the two corner restrictions. |
| Motion in (3) | **Confirmed** | One exceptional set of seeds per fixed machine suffices for both experiments, all rows, arbitrary accepting extensions and all stated cuts. This includes every sound guessed accepting path. |

I had checked last-bit retention and the common-interval claim in this run. I knew the earlier splicing methods. The [frozen test and pin](../../results/tape2-check-choices.json) record that exposure. I tested the full label matrix at a single small threshold and rederived the motion bound by discarding whole groups of tiles where later input advances occur. This lets the replay keep the entire suffix after the cut fixed. The deterministic rejection claim in the parent is outside this review.

## Address layout and exact cost

Write $`B=SL`$, $`D=N/R`$ and $`c_0=S-2k-1`$. The lengths are

```math
\begin{aligned}
N&=2^n,\qquad S=\lfloor N^\mu\rfloor,\qquad L=\lfloor\log_2 S\rfloor,\\[0pt]
m&=\lfloor(1-\epsilon)B\rfloor,\qquad a=\lceil\log_2 m\rceil,\qquad R=2^{4k+5},\\[0pt]
d&=n-a-4k-5,\qquad b=m+(R/2)2^a .
\end{aligned}
```

Throughout, $`0\lt\mu\lt1/8`$ is fixed rational, $`0\lt\epsilon\lt1/2`$ fixed and $`1\le k\le\lfloor L/16\rfloor`$ integral. In particular $`d\ge(1-5\mu/4)n-O(\log n)`$, $`2^{d+a}=D`$ and $`R\le32 S^{1/4}`$. All estimates below hold for sufficiently large $n$ uniformly over these $k$.

Use the address order $`(Z,y,X,D_1,D_2,r_1,r_2,p)`$ with $d$ high bits in $Z$, $a$ low bits in $p$, and $`4k`$ bits in $X$ arranged in pairs of two-bit items. All remaining fields have one bit. Choose $A$ uniformly by picking one item in each pair, choose a uniform $m$-bit string $u$, and choose a fair experiment bit $`\beta`$. Take these choices and the common seed $U$ mutually independent. The columns range over all $m$-bit strings $v$ and all subsets $T$ of the $`2k`$ items. The last $`(R/2)2^a`$ bits have final $Z$ and $`y=1`$. The preceding $m$ bits have final $Z$, $`y=0`$, and all $`X,D_1,D_2,r_1,r_2`$ equal to one. This places a changed payload entirely on the slice $`D_1=D_2=1`$, even at exact power-of-two lengths.

### The protected data fit below the threshold

On $`y=1`$ set the core to zero except at final $Z$, where its value is $`E_\beta(p)`$, one except for $`\beta`$ at final $p$. At $`y=0`$ take the following disjoint cases.

| Condition on $Z$ | Core value |
|---|---|
| Leading 0 | Seed lookup described below |
| Leading 10 | Initially $`r_1`$, reserved for raising cost |
| Leading 110 | One |
| All ones | The word $u$ padded on the left with zeros to length $`2^a`$ |
| Otherwise | Zero |

Set $`t=\lfloor(\log_2(\epsilon B/8))/2\rfloor`$, $`q=2^t`$, $`d_0=\lceil4/\mu\rceil`$. Then $`\epsilon B/32\lt q^2\le\epsilon B/8`$, $`t\le a`$ and $`t/n\to\mu/2`$. In the leading-zero region split $`(Z,p)=(w,x)`$ at its last $t$ bits. Interpret $x$ and successive fixed-width coefficient blocks of $w$ in a polynomial basis of the field of size $q$, with fixed zero padding. The polynomial $`P_w`$ uniquely specifies $w$ at this width. Its degree is at most $`d_0`$ eventually since there are at most $`\lceil n/t\rceil`$ coefficients. Use the bit $`U_{x,P_w(x)}`$ of a uniform $`q^2`$-bit seed. Horner evaluation needs $`O_\mu(n^2)`$ gates by binary convolution and fixed linear reduction. XOR needs at most four basis gates.

For a lookup of $l$ bits, with $`l=m`$ or $`l=q^2`$, pad on the left to a power of two. Use $`w_0=2^{\lceil\log_2(L^2)\rceil}`$ columns and precompute every subset OR among each group of up to $`p_0=L-4\lceil\log_2 L\rceil`$ column indicators. One gate per additional subset suffices by removing a member. Prefix trees for the high and low indicators share negated inputs. Only the last $`\lceil l/w_0\rceil`$ rows need data. For each, OR its group wires, AND with the row indicator and OR into the result. This gives the upper estimate

```math
\lceil l/w_0\rceil(\lceil w_0/p_0\rceil+1)
+\lceil w_0/p_0\rceil 2^{p_0}
+O(l/w_0+w_0+n)=l/L+o(S).
```

Indeed $`w_0=\Theta(L^2)`$ and $`2^{p_0}\le S/L^4`$. A common constant wire and branch selection fit the error term. The starting cost is at most $`(1-7\epsilon/8+o(1))S\lt c_0`$.

### Why there is an exact core for every draw

Use minimum cost with free constants. A substitution replacing one primary input everywhere by a gate of the original inputs increases minimum cost by at most one. Feed that gate to every occurrence in a minimizing circuit. This includes an output using the input directly. Substituting a constant costs nothing. Nonconstant functions have the same minimum with paid constants, by propagating constants through every gate and pruning unused wires. Extra ignored inputs cannot reduce that minimum, since fixing them recovers the original function.

Consider the region starting with 10 at $`y=0`$. At a stage $`r_1\lor F`$, substitute $`r_1\gets r_1\lor r_2`$. Build a point test on the remaining $`d-2+a`$ bits by substituting for $`r_2`$. A positive literal takes one AND. For a negative literal the successive substitutions NOT, OR with the address bit $x$, NOT yield $`\neg(\neg r_2\lor x)=r_2\land\neg x`$. Set $`r_2=1`$ to add the point to $F$. All other regions ignore both variables through every intermediate substitution. Starting from $`F=0`$, the distinct endpoints read at $`r_1=0`$ number $`2^{D/4}`$.

Even counting free constants, a description of a circuit uses at most $S$ instructions, each naming a type and up to two earlier wires, plus the output index and size. The log of the whole YES count $Y$ is $`O(SL)=o(D)`$. Some endpoint therefore costs more than $S$. On a path to it, the predecessor of the **first** cost above $`c_0`$ costs exactly $`c_0`$, since one step can raise cost by at most one. This needs no monotonicity. Choose that predecessor $G$ by a fixed rule for each $`(U,u,\beta)`$, independently of the machine. No conditioning or deletion of seeds is involved.

## Label audit

Write $`X_T`$ for the conjunction of the variables in items $T$, including the empty conjunction. The prefix consists of $`G\land X_A`$ up to the first cut. A column consists of $v$ followed by the final $`y=1`$ block of $`E_\beta(p)\land X_T`$. The last letter is $`\beta`$. Two different item sets give different blocks by setting one variable of an item in their symmetric difference to zero at a nonfinal $p$ and all other item variables to one. The leading $v$ separates different strings.

If $`v=u`$ and $`T\subseteq A`$, use

```math
G\land X_T\land (X_{A\setminus T}\lor y).
```

With $`j=|A\setminus T|\gt0`$ the extra cost is $`(2j-1)+1+(2|T|+1)=2k+1`$. This also covers $`T=\varnothing`$ without a constant. With $`T=A`$ simply AND all selected variables into $G$ in $`2k`$ gates. Earlier $`y=1`$ entries are zero, so the selection changes no earlier bit.

For a lower bound, fixing an essential input while retaining a nonconstant function saves at least one gate. A direct reader in the output cone must exist and its result simplifies to a constant or an earlier wire. Reapply this argument to the simplified circuit each time. It works for arbitrary fan-out. Nonconstancy throughout the restrictions below follows from the marker one and an earlier $`y=1`$ zero with all item bits one.

1. With $`v=u`$, fix the item variables to one. Each variable from $A$ is essential at the marker and each from $T$ at a final-block nonfinal $p$. The witnesses set every other item bit to one, so persist in any order. The residue is $G$. Thus $`T\nsubseteq A`$ costs at least $`c_0+2|A\cup T|\ge S+1`$. This includes choosing both items of a pair.
2. With $`v\ne u`$, pick a changed address. Every item variable **outside** $A$ is also essential. Changing it to zero at that address moves back into the prefix with all selected bits one and the correct bit of $u$. The marker still witnesses the variables in $A$. Thus all $`4k`$ can be charged in any order. After setting them to one the change from $G$ is nonempty and confined to $`D_1=D_2=1`$. Fix $`D_1=1`$, keeping a discrepancy, then $`D_2=0`$, restoring $G$. Both restrictions save a gate.
3. After flipping the literal last bit of a YES entry, the same test works at the very last address. An item variable outside $A$ also lies outside $T$, so setting it to zero restores $`\beta`$ for either experiment. Use the marker for the selected variables and finish with the same two restrictions.

The last two cases give the stronger lower bound $`c_0+4k+2=S+2k+1`$. For each seed the columns with one item per pair now distinguish all $`2^{m+k}`$ rows by identity. No comparison between experiments is needed.

## Motion with the same suffix after the cut

Use leading-zero $Z$, $`y=0`$, and all bits of $`(X,D_1,D_2,r_1,r_2)`$ one. These $`2^{d-1+a}=D/2`$ positions are before the cut for every row. For each fixed $w$ its $q$ consecutive addresses form one chunk. Different $w$ yield different polynomials, so by the root bound two such chunks share at most $`d_0`$ seed coordinates. Take $`K=\lfloor q/(4d_0)\rfloor`$ and $`h=\lfloor Kq/2\rfloor`$. Every set of $K$ chunks exposes at least

```math
Kq-d_0\binom K2\ge 7Kq/8\ge h
```

distinct fair bits, equally in both experiments. Thus $`q,K=\Theta(\sqrt B)`$ and $`h=\Theta(B)`$ uniformly in $k$. A given pattern on these **fixed** chunk positions has probability at most $`2^{-h}`$ over the original seed, independently of how the remaining parts of the row were selected. We must account for choosing them after seeing the path.

Fix the machine, with finite control and alphabet, one local work head and a pausable forward input, as in the assignment. The initial configuration can be any common one at this length and threshold. The scanned work cell is the only one a step can write. Both heads move at most one position per step. The machine has no other observations, feedback or clock. The cut is before inspecting the next letter or permanent marker, at any index from $`N-b`$ to $N$ advances inclusive. Write $P$ for work moves through the cut, $I$ for the edges between the extremes reached by then and $`H_e`$ for later traversals through halt. We test a violation by **any** accepting path on **any** completion of any of the rows. For a sufficiently small constant $`\eta\gt0`$ the violation reads

```math
\frac{P}{\sqrt B}+\frac1B\sum_{e\in I}\min(B,H_e) \lt \eta D.
```

Normalize an early decision by a stationary drain and a final stationary halt step. Here all deterministic verdicts must be exact. With local nondeterminism every accepting path must be sound on the full domain and every YES must have at least one. Only soundness is used below. Use $g$ bits per work symbol, $`g\ge1`$, and partition the work line into tiles of $`W=\lfloor h/(64g)\rfloor`$ cells relative to the common start. Let $C$ count pre-cut intertile crossings and $J$ sum $`\min(B,H_e)`$ over tile boundaries in $I$. Averaging their **joint** price over shifts gives a single shift with

```math
\sqrt B\, C+J \le \frac{\sqrt B\, P+\sum_{e\in I}\min(B,H_e)}{W}
\lt \eta DB/W=O(\eta D).
```

A step belongs to the tile containing the departure cell, even if it advances and crosses together. At most $C$ chunks have advancing steps split among tiles. Indeed such a chunk contains a crossing between its first and last advances, and these time intervals are disjoint. For small enough $`\eta`$ there remain $`\Omega(D/q)`$ intact chunks.

### Two kinds of disjoint substitutions

* In a tile with at least $K$ intact chunks, order those chunks by input position. Split its **local** pre-cut history after the final advance in each successive batch of $K$ chunks. Keep each complete part separately, leaving any tail to the reference. Match the work contents of the tile at both ends of each part, at cost $`2gW\le h/32`$ per part. Other tiles can intervene during this local history. There is no change to the reference continuation here.
* For all other tiles with intact chunks, group whole tiles greedily until the group has at least $K$ chunks. Each group has fewer than $`2K`$. Keep its entire local execution including later visits, subject to the exclusions below. Drop a final incomplete group.

Each tile of the first kind provides at least its chunk count divided by $`2K`$ parts. Thus there are $`\Omega(D/B)`$ groups in total, counting each part as one group. Among whole-tile groups discard any touching an extreme tile of the prefix span, the head at the cut or halt, a tile with any post-cut input advance, or a tile incident to a boundary in $I$ with $`H_e\ge B`$. At most

```math
4+b+2J/B = o(D/B)+O(\eta D/B)
```

are lost. Indeed $`R\le32S^{1/4}`$, $`b=O(RB)`$ and $`R^2B^2/N=o(1)`$. Each remaining whole tile has both boundary edges in $I$ because the head moves at most one cell. All its later visits are stationary on the input and enter and leave at work boundaries. A tile containing many chunks at the cut or halt can still contribute parts of the first kind.

### Short descriptions

Record each retained group separately. Include the shift, cut index, group type, tile identities, a list of $K$ designated chunk indices, and the ordered pre-cut visits per owned tile or part. A visit is a maximal consecutive sequence of steps assigned to that tile within the portion under consideration. Split at tile crossings, part endpoints and cut. For each visit give the starting and ending work position relative to the common origin, control state, input cursor and held letter including marker, and boundary flags. Give counts before lists. These fields cost $`O_M(n)`$ bits each, since $`P\le N\sqrt B`$. A cut immediately upon landing writes nothing at the destination. For whole tiles record later visits in local order by entry and exit sides, states and held letters. Each such visit costs $`O_M(1)`$ bits, with counts of visits per tile using $`O(n)`$ bits. Neither duration nor absolute post-cut cursor is needed.

Write $`J_0`$ for the retained group count. The total number of pre-cut visits is at most $`C+1+J_0`$, since completed parts account for all extra cuts. Later visits recorded number at most $`2J`$, by incidence and the saturation exclusion. The total description length is at most

```math
J_0h/32 + O_M\big(n(C+1+J_0+KJ_0)+J\big).
```

Here $`nK=o(h)`$, $`nC=o(D)`$ and $`J_0h=\Omega(D)`$ with a fixed lower constant once $`\eta`$ is small enough. Decreasing $`\eta`$ again, at least half the groups have descriptions of length at most $`\lfloor h/4\rfloor`$. Call these selected.

### Replay and seed count

For a description $r$ let $`E_r`$ consist of the different patterns on its $K$ designated chunks across all occurrences at this length and $k$ for this machine. Range over both experiments, all rows, all extensions, all accepting paths and all permitted cuts. For each selected group on the reference path independently choose any such pattern and one donor occurrence supplying it. Replace visits in reference order. On a tile of the first kind, each donated part starts and ends with the specified tape contents. On a whole tile the donated history starts from the common initialization and stays in donor order throughout. Other steps cannot change those cells. Across a join, the control and landing position agree, including an interior split or a cut. On the later whole-tile visits, direction determines the landing position. Each donor visit is locally legal, even under different elapsed times and local guesses.

Form the input from the letters of advancing steps. All pre-cut cursor endpoints are preserved, and no replaced post-cut visit advances. A held symbol in a string of pauses agrees throughout, since the ports match, up to the next advance or permanent marker. This also handles the cut after all $N$ advances. Hence the substituted execution accepts the resulting length-$N$ word. Its suffix can be kept fixed after the cut. Its designated chunk patterns identify the independent choices. Soundness on arbitrary inputs gives

```math
\prod_{\text{selected groups }j}|E_{r_j}|\le Y.
```

For $`p_*=2^{\lfloor h/2\rfloor}`$, a choice of $`p_*`$ patterns in every selected group would give at least $`p_*^{J_0/2}=2^{\Omega(D)}\gt Y`$ distinct words. Every violating seed thus supplies some short description with fewer than $`p_*`$ patterns. Fewer than $`2^{\lfloor h/4\rfloor+1}`$ bit strings are this short. Summing the fixed-pattern probabilities over just these descriptions and patterns bounds the exceptional mass by $`2^{1-h/4}`$. The cut and chosen chunks are already encoded. No factor counts rows, extensions or paths. This proves the required constants uniformly in $k$.

## Scope and replay

Equation (3) follows with $`c=\eta`$ and some $`\delta\gt0`$ depending only on the machine, $`\mu`$ and $`\epsilon`$. With $`P=O(N)`$ the prefix contribution is negligible, since $`R/\sqrt B=o(1)`$, and at least $`\Omega(NSL/R)`$ later moves cross the original span. An investment of order $`N\sqrt{SL}/R`$ through the cut can already meet the inequality. No bound is added over alternative executions or cuts. Full-domain soundness places every mixed word in the catalogue. A machine restricted to the displayed matrix could ignore most of the input. Neither efficient production of the exact cores nor a deterministic advantage over guessed verification follows.

Run [the checks](replay.py) from this ticket directory in the checkout with its Lean 4.19.0 toolchain. The script reads the shared-circuit definitions from the pinned Git object.

```sh
python3 -B replay.py
```

* [Two-pair audit](labels.py). A finite analogue uses 14 inputs, two pairs, two payload bits, one auxiliary bit and threshold 11. The marker need only have one nonzero location. Eight explicit four-input cores each cost six gates. The lower check enumerates jointly available signals through five gates, allowing sharing. Full witnesses or cofactor chains certify all 2,048 entries, including 1,920 NOs. All 128 YES entries reject a last-bit flip. This tests the restriction method without enumerating all 14-input circuits. Twelve further checks use $`L=4096`$, $`\mu`$ equal to $`1/9`$ or $`1/17`$, three slack fractions, non-power-of-two thresholds and both endpoints of the $k$ range.
* [Replay](visits.py). All 448 mixtures preserve the toy execution, including 224 unequal waits, 64 shifted later cursors and 64 marker cuts. Omitting a snapshot or a held-letter check gives invalid joins. These diagnostics exercise local substitution independently of MCSP.
* [Exact cost](Raise.lean). In the parent’s free-constant trace model, `ChoiceCheck.substitute` reuses one optional gate for all transformed primary wires. `ChoiceCheck.exactCore` proves that a chain staying within a prescribed condition and crossing a target contains an exact-cost witness. Apply this with the condition that all protected addresses retain their values. The concrete substitutions, initial budget and endpoint count are supplied by hand.
* [Finite counting](Cover.lean). `ChoiceCheck.adaptiveBound` takes a list of distinct bad seeds, arbitrary witnesses, the projection fiber bound and the product bound on enough selected groups. Use $`f=2^{q^2-h}`$ seeds per fixed pattern. The lemma bounds the number of bad seeds by the number of codes times the pattern limit times $f$. Its witness type has no finiteness assumption. The product bound, geometry, choice of essential variables and asymptotic estimates are handwritten.
* I replayed [the parent tests](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/late.py) and [Lean build](https://github.com/amcnamara/research-complexity/blob/c84c83f65b2f928ee26f1b5ff192483c34b193fa/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-source/proofs.py) from the pinned bytes. The 16 entries and four flips, 256 substitution endpoints and 12 size checks passed. The eight reported declarations include `pathLower` and `cornerLoss` for the specified restrictions. All printed axioms in both builds are among `propext`, `Classical.choice` and `Quot.sound`.

### Relation to earlier arguments

The [supervisor's earlier clipped crossing argument](https://github.com/amcnamara/research-complexity/blob/433714846563795d56a6ec797a863a6516b18706/programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/reports/2026-12-27-144842-crossings.md) motivates the shift and product test. I separated time intervals on a single tile from groups of whole tiles. The short suffix lets me discard the whole-tile groups with any later advances. The stronger corner test above explains why a one-gate edit cannot fit.

[Li, v3, section 4, Lemma 5](https://zenodo.org/records/24054558) extracts identity via an equality graph at a balanced cut. Here the common late columns and their labels follow directly from the restrictions. [Thistlethwaite, Theorem 1 and the splicing section](https://github.com/cubicexpression/one-tape-mcsp-lean/blob/d180ebbdd7ab4cb47267519ec069c0de32581879/paper.tex#L868-L937) uses simultaneous substitutions for a total-time bound. [Khanukov, v1.0.1, universalSource](https://github.com/khanukov/mcsp-adaptive-splicing/blob/v1.0.1/Distribution.lean#L277-L287) counts seeds with a fast accepting run on the generated word. These comparisons supply context. The proof above derives its own bounds. The local search used the programs index, partial S2AG CS v2 of November 10 and arXiv metadata through December 25, 2026. The recent deposits lack complete citation coverage there. Priority remains open.
