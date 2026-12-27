# Can every optimal width be attained by one decoder?

**MINIMALITY · [decoder](../../../../../../OBLIGATIONS.md) · candidate.** The unrestricted eventual question remains open. Two proposed repairs fail. Keeping the other projections fixed can cost a bit even at 32 labels in four axes. Allowing every axis to change but bounding the number of labels changed per step by an absolute constant also fails, even for a sequence of steps. Both failures occur at width minima admitting a full redesign with no gap. Neither is a counterexample to eventual equality.

## Model and decision

The supplier sees an arbitrary word in $[h]^t$ and sends one of $M=2^p$ labels before learning the requested coordinate. The observer receives the label, coordinate and an unrestricted table of $h$ entries of $b$ bits. The reader receives only the fixed-length report, coordinate, actual index there and requested bit number. All maps are deterministic, public and exact, with free local work. No label or other side channel reaches the reader. Use positive integral $t,h,b$ and nonnegative integral $p$.

Each supplier cell gives a box by its projections. Conversely assign each word to the first covering box. The least possible maximum side size is $K$. On an axis every report defines a word of reader answers. Varying the table forces these words to realize all patterns on every side, and such an array suffices by sending the number of a row realizing the desired side. The same report numbers can be reused on different axes. Thus $Q$ minimizes the bit ceiling for the largest common array across axes, using **one** cover for all axes. This optimization is independent of the one for $K$. The individual price is $bK$.

| Finding | Scope |
|---|---|
| [Strict projection bound](prices.md) | For $p=t+1$, $t\ge3$, put $k=2^t-1$ and $D=k^2+k+1$. The minimum continuous width satisfies $(k+1/D)/2^p\le\lambda\le k/(2^p-1)$. At the upper endpoint a cyclic profile attains $Q=bK$ for all $h$. |
| [First control](prices.md#a-small-support-costs-more) | At $p=5,t=4$, the projection interval is $[113/241,15/31]$. A persistent penalty requires $b=1$ and $469/1000\lt\lambda\lt15/31$. The lower bound and the product of halves already give equality for every even $h\le32$. |
| [Two-column rule](exchange.md) | Selecting a witness pair in each remaining demand and reversing components describes every load-preserving two-column exchange. At a maximum of the sum of squared trace sizes, every cut must satisfy (1) there. Equal trace sizes in all large groups force componentwise balance. |
| [First-coordinate obstruction](locked.md) | At $p=5,t=4,b=1,h=4$ a width-two optimum forces three bits under all first-axis changes with the other projections fixed or shrunk. The unrestricted answer is two. |
| [No constant bound on labels per step](moves.md) | For every fixed $r$ some fixed $p=t$ and $b=1$ admit an optimum at every even $h\ge14$ costing $K+1$ bits that no sequence of moves on at most $r$ labels per step can improve at the same width. One coordinated exchange on two index positions achieves $K$. |

## What still has to be decided

Use the [parent comparison](../sb-residues/result.md#exactly-what-is-left-to-force) at `f0c7acc964c13774db597485db9cf67fb87c585a`. On a proposed bad residue first extend a width minimizer to an inclusion-maximal admissible profile. In each binding axis the labels always tight and agreeing throughout the optimal face form groups. A gap must survive **every** such profile and **every** bounded list attaining the width allowance in each coordinate. In particular it must survive maximizing the trace potential on each list at fixed loads. Some axis must still have a group with at least $2q+2$ labels and $q+2$ incomparable intermediate traces for $q=2^b$. Every pair must pass the cut inequality and every pair of scalable types differing on the group must keep it connected. The obstruction may depend on the chosen layout.

For the first binary control this leaves groups of six through nine labels in the open interval above. With just one large group of size six, four incomparable traces of size three require simultaneous balance in every witness graph on each of the six pairs. This condition can already hold for the finite four-letter obstruction. A positive proof still needs a way to vary the other axes or rule out these configurations on all minimum-width residues. A negative proof needs to defeat all such redesigns on one residue.

**Decision.** Retire repairs limited to a universal constant number of labels. For the first control the next test is whether the 32nd label can improve the continuous optimum over the 31-label orbit. Ruling out that improvement settles every alphabet there. If it improves the width, test the profile and list conditions within the remaining interval. No general computation or class consequence follows.

## Evidence and verification

| First delivery | Reproducible checks |
|---|---|
| `d39c10f63b147770915135dc1126d44f11e09c46` | [Excess.lean](Excess.lean), [excess.py](excess.py) |
| `4c881b4bc8e0d27014fc894e8da93bc5df915c2b` | [Recolor.lean](Recolor.lean), [recolor.py](recolor.py), [locked.py](locked.py) |
| `7c54edf10df5c167460bf2d947b1a280d09c0b1d` | [Move.lean](Move.lean), [move.py](move.py) |

[Prior overlap and version checks](prior.md). The proofs await independent review. The eight Lean lemmas verify selected counts, a witness step and inequalities documented in the linked proofs. Each reports `propext`, `Classical.choice` and `Quot.sound`. The full geometric and decoder arguments are hand deductions. The Python checks verify finite constructions and arithmetic. No general onset bound was enumerated. From this ticket directory with Lean 4.19.0 and built mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` run

```sh
for src in *.py; do python3 -B "$src" || exit 1; done
ticket="$PWD"
cd "$(git rev-parse --show-toplevel)/lean"
export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
for src in "$ticket"/*.lean; do
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$src" || exit 1
done
```
