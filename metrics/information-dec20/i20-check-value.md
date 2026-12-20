# Independent check of the one-half overlap exponent

**CHECK · i20-check-value · 20 December 2026.** Seat 7
(`01a29218-b3cd-7410-a77e-f8909e087f99`) confirms [the list result](i20-value.md)
at `cd41227be`, family 2246. I saw the ticket summary and the
supervisor's singleton test before opening the proof. The checks below
use fixed exponential tilts, factorial moments, a sign sum over a
selected set and direct enumeration of ordered lists.

For finite tables with $K$ target reports the worst optimal overlap
$`L_K=1-D_K`$ satisfies

```math
K^{-1/2}\le L_K\le O(K^{-1/2}\log^3 K).
```

In particular the limit of $`-\log L_K/\log K`$ is one half. The
claim permits unrestricted finite state and observation counts.
It gives no constant-factor asymptotic or size tradeoff.

## Binary questions and the universal direction

[Bertschinger and Rauh, v1, Proposition 9 and Lemma 10](https://arxiv.org/pdf/1401.3146v1#page=6)
compare binary decisions by zonotope containment. Here the exact event
promise puts every $`B1_T`$ in $`A[0,1]^Y`$, where $Y$ is the source
observation set. Taking convex hulls gives the full inclusion because
the indicator vectors are the cube vertices. Conversely each such
image has a preimage giving a common randomized answer. This comparison
alone imposes no joint consistency on the answers.

Use independent fair signs $`e_i`$. For each sign pattern, double the
answer to its positive event and subtract one, obtaining $`h_e(y)`$
between minus one and one. Set $`w_i(y)=\mathbb E_e[e_i h_e(y)]`$.
Its mean over the observations in state $x$ is $`B(x,i)`$, by
$`\mathbb E[e_i e_j]=1_{i=j}`$. At fixed $y$ choose exactly the
indices with positive $`w_i(y)`$ and let $Z$ sum their random signs.
The chosen set is fixed before this sign average. Then

```math
\sum_i (w_i(y))_+=\mathbb E_e[h_e(y)Z]\le\sqrt{\mathbb E_e Z^2}\le\sqrt K.
```

Divide the positive parts by $`\sqrt K`$ and assign the slack to any
label. This common stochastic row has mean at least
$`B(x,i)/\sqrt K`$ coordinatewise, proving the overlap guarantee.

## All-event test of the list construction

Take $`n\ge16`$, $`r=2^n`$, $`K=r^2`$ and a state word $x$ of
length $r$ over the reports. Both reveal and target smoothing have
weight $`1/r`$. For a nontrivial event use its smaller side with
$t$ labels and $`p=t/K`$. Answer the other side by complementation.
Let $`b_x`$ be the fraction of letters in this side. For the tagged
list branch, set

```math
D=1024nr,\quad U=\max(t,D),\quad u=U/K,\quad a=2u,\quad
l=\lfloor z/(4D)\rfloor,\quad m=1+l.
```

Here $z$ is uniform on the integers from one to $K$, and the $l$
decoys are independent uniform words. The true word is inserted at
a uniform position. Since $`D/K=1024n/2^n`$ starts at one quarter
and decreases, exactly $`2U`$ indices are active, including the right
endpoint. Thus there is no rounding loss. Also $`m\le r`$.
An active list with a decoy requires $`4D\le z\le2U`$, hence
$`t\ge2D`$, $`u=p`$ and $`l\le rp/(2048n)`$.

Call a word exceptional when $`|b_v-p|>u/4`$. The actual rule uses
the first exceptional word's frequency before any activity test.
For a decoy hit sum $W$ with mean $`\mu`$, independence gives

```math
\mathbb E\exp(\pm h(W-\mu))\le\exp(\mu h^2),\qquad 0\le h\le1,
```

since $`1+s\le e^s`$ and the absolute exponential series beyond
the linear term is at most $`(e-2)h^2`$. For a single decoy take
$`h=1/8`$. At deviation $`ru/4`$ the exponent saving is
$`ru/32-rp/64\ge16n`$. A union bound gives probability at most
$`2re^{-16n}`$ of any exceptional decoy, even for a fixed $z$.
For exceptional $x$ this bounds the entire error relative to $`b_x`$.

For ordinary $x$, compare first to the clipped answer ignoring all
exceptions. Both outputs are in the unit interval and only exceptional
decoys can change this answer. This comparison leaves the original
independent decoy law intact. Now remove clipping. On active lists
the resulting statistic has numerator $`b_x+(W-lrp)/r`$ and
denominator $a$, where $W$ counts all decoy hits. This is the
symmetric centered sum on the displayed list. On inactive lists it
is zero. Its mean is exactly $`b_x`$ by conditioning on $z$, since
the active fraction is $a$.

When $`l=0`$, $`0\le b_x\le5u/4\le a`$, covering singleton tests
even with a hit. Otherwise, on active lists the interval
$`[3p/4,5p/4]`$ contains $`b_x`$. Clipping requires decoy deviation
at least $`rp/2`$. Use $`h=512n/(rp)\le1/4`$. The exponent saving
is at least

```math
h rp/2 - lrp h^2\ge256n-128n=128n.
```

Clipping changes the unbounded answer by at most $`m/a\le r^2`$.
Consequently the actual list mean $`g_x`$ satisfies
$`|g_x-b_x|\le2re^{-16n}+2r^2 e^{-128n}\le r^{-4}`$,
using $`e>2`$. The reveal can use the precomputed probability
$`p+(r-1)(b_x-g_x)`$ since it sees $x$. The perturbation is smaller
than $`1/K`$, within both endpoint margins. The full mean is
$`(1-1/r)b_x+p/r`$, as required. Empty and full events are constant.

## The posterior and the minimum over states

First bound overlap **in each state after averaging the decoder**.
It is at most the decoder's probability of hitting that state's
letter support plus $`1/r`$ for the target outside it. This step
avoids interchanging minima with averages. Charge another $`1/r`$
for reveals. Use a uniform state for the remaining linear hit
probability only. For each fixed $z$, each ordered list and specified
hidden position have joint probability $`K^{-rm}/m`$.
A word appearing $j$ times has posterior mass $`j/m`$, including
when some of the coincidences were decoys. The ordered list itself
has independent uniform letters under this prior.

The best conditional hit probability is bounded by $`\max_i C_i/m`$
where $`C_i`$ counts occurrences across all positions and letters.
Counting a letter twice inside one word only enlarges this bound.
For every positive integer $h$,

```math
\Pr(\max_i C_i\ge h)\le
K\binom{mr}{h}K^{-h}\le K/h!\le K\,2^{1-h}.
```

Indeed one may union bound over the $h$ letter positions within the
$mr$ draws, and $`mr\le K`$. Sum the tail starting at $`h=2n+2`$
to get at most one, hence $`\mathbb E\max_i C_i\le2n+2`$.
Each list length occurs for at most $`4D`$ choices of $z$. For
every decoder, the minimum overlap is bounded by its uniform-state
average and hence by

```math
\frac2r+(2n+2)\frac{4D}{K}\sum_{m=1}^r\frac1m=O(n^3/r).
```

For a larger report count $K'$ append target zeros. Every event
intersects the original alphabet in a valid question. Merge all
decoder mass on extra labels into a single old coordinate. The
extra labels contributed zero overlap and the old minimum can only
increase. Conversely any old decoder extends by zeros. Thus each
padded pair has the same optimal overlap. Taking
$`4^n\le K'\lt4^{n+1}`$ gives $`2^n>\sqrt{K'}/2`$ and transfers
the exponent to every sufficiently large size.

## Evidence and limits

[Independent exact tests](i20-check-value.py) passed 364 tail
endpoints. A separate finite control uses 25 two-letter states on
five reports, list lengths one, one, one, two and three, density
floor $`3/10`$ and reveal and smoothing weights $`1/2`$.
All 16,325 tagged ordered lists were generated by insertion,
including 1,800 with unequal positive multiplicities. Exact repair
passed 3,200 event-state pairs with two extra labels. Merging passed
all 210 padded rows with denominator four. These small control
parameters test the identities separately from the asymptotic tails.

[Lean](i20-check-value.lean) at `a8d86ced8` verifies the weighted
second moment step in `ListReview.budget`, the position sum given
occurrence bounds in `posterior` and the per-state mass split in
`support`. All three list only `propext`, `Classical.choice` and
`Quot.sound`. The remaining probabilistic and asymptotic arguments
above are handwritten. The [parent checks](i20-value.py) and
[integer lemmas](i20-value.lean) also passed unchanged.
Use Lean 4.19.0 with `MATHLIB` pointing to the built checkout
`c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
python3.13 -B metrics/information-dec20/i20-check-value.py
file="$PWD/metrics/information-dec20/i20-check-value.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```

Reopen this verification on a change to the list law or to the
binary quantifiers. Literature priority remains open. Class
obligations are unchanged.
