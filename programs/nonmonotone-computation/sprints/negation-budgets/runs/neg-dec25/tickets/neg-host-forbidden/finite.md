# Hard cofactors and a finite AND with different factors

Both estimates use the same Boolean circuit model. A test means a one-output DAG of binary AND and OR gates and constants with no NOT gates. Size counts all gates, with inputs free and unrestricted sharing. A test of budget $R$ has size at most $R$ and computes its target exactly. All cubes in this note are full, including any dummy inputs.

## Fixing prescribed positions

Let $g$ be monotone on $e$ bits, with the property that every test of budget $k$ for $g$ satisfies $`2^{2v}\lt e+k+2`$. Let $H$ be any set of $`h\le v`$ coordinates. For $`1\le R`$ with $`e+R+2\le 2^v`$, some assignment on $H$ leaves a cofactor that accepts all ones and has no test of budget $R$.

To see this, keep the fixed positions as ignored inputs to every cofactor. At a split on coordinate $i$ use

```math
g(x)=g_{i=0}(x)\lor\big(x_i\land g_{i=1}(x)\big).
```

For $`x_i=1`$ the identity uses monotonicity. If every leaf after $h$ splits has a test of budget $R$, two more gates at each internal node give a test at the root with size $k$ satisfying

```math
e+k+2\le e+2^h(R+2)\le 2^v(e+R+2)\le 2^{2v}.
```

This contradicts hardness. The surviving cofactor is monotone and nonconstant since a constant costs one gate. It therefore accepts the all-ones input. The argument chooses values separately in different copies. It gives no guarantee about an assignment specified in advance.

[Cofactor.lean](Cofactor.lean) checks `expand` by building the two binary gates in the actual circuit model and `avoid` with this exact numerical loss.

## Spending negative votes from above

Let $F$ be the conjunction of $b$ predicates $`g_i`$ on disjoint blocks of $e$ bits each, where each $`g_i`$ accepts all ones. Allow arbitrary differences among the $`g_i`$. Write $m'=be$. A finite input-independent distribution of circuits with at most $s'$ gates and $q'$ NOTs per outcome agrees with $F$ with probability at least $2/3$ **at each input**. Define

```math
M=1024(m'+1),\quad Q=2^{q'},\quad J=MQ,\qquad
R=J(s'+q'+1)+40(J+1)^3+6 .
```

If **each** $`g_i`$ has no test of budget $R$, then $`b\le 6(Q-1)`$.

Use [the simultaneous sample](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SignedSampling.lean#L145-L149) of $M$ outcomes with acceptance count $W$. For every yes input $y$ and no input $z$,

```math
M+6W(z)\le 6W(y).
```

The [signed decomposition](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SignedTranscript.lean#L321-L325) on each sampled circuit gives $P=W+T$. Here $P$ counts $J$ positive tests of budget $s'+q'+1$, and $T$ counts $M(Q-1)$ negative tests. Both counts are monotone.

Start at the all-ones string and maintain acceptance. At any fresh block $i$, keep all other blocks fixed at their current strings. There are an accepting replacement $`y_i`$ and a rejecting replacement $`z_i`$ giving whole strings $y,z$ with $`P(y)\le P(z)`$. Otherwise every accepted local string outscores every rejected one. The cutoff accepting a score when it exceeds every rejecting score on this slice computes $`g_i`$ exactly. Build this [monotone vote](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/SignedMargin.lean#L196-L198) on all inputs at cost $R-2$ and then fix the other blocks with at most two shared constants, contradicting hardness of $`g_i`$.

Commit to $y$. The unused block was all ones, so $z$ lies below the previous string $x$. There is no order requirement between $y$ and $z$. The gap and the reversed positive scores give

```math
M+6T(y)\le 6T(z)\le 6T(x).
```

After $b$ steps this forces $`bM\le 6M(Q-1)`$. The argument uses one sample for the entire cube, even though each replacement can depend on that sample.

[Descending.lean](Descending.lean) checks the potential argument `descent` and the randomized theorem `mixed_and`. Compare [the pinned rising OR proof](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/PackedNegations.lean#L113-L210), which states its packing with one repeated predicate. Descending directly on an AND keeps the vote cost and accommodates different cofactors. This is a local extension of that proof. It does not require a cover preserving every lift of a seed.

## Replay

Use the [pinned scratch environment](https://github.com/amcnamara/research-complexity/blob/9534a85d2038bda605f03e82ecfe7a342c7d805b/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host-induced/gap.md#checks) with cslib-frontier at `377e003c2f0a2316cacab66131eab604dc40ad76` and Lean 4.38.0-rc2. Starting in this directory with `scratch` an absolute path, run

```sh
work=$(mktemp -d)
cp Cofactor.lean Descending.lean "$work/"
export ELAN_HOME="$`scratch/elan" LAKE_CACHE_DIR="`$scratch/lakecache"
export LEAN_NUM_THREADS=3 MATHLIB_CACHE_DIR="$scratch/mathcache"
cd "$scratch/frontier"
for mod in Cofactor Descending; do
  LEAN_PATH="$work" lake env lean -R "$work" -o "$work/$mod.olean" "$work/$mod.lean" || exit 1
done
```

Both printed axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. These finite lemmas assume the stated hardness and packing. They supply no graph construction.
