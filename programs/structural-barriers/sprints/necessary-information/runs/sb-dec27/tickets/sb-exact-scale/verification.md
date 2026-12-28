# Checks for the padding counterexample

The [theorem](proof.md) is a candidate. A proof assistant checks the central bound on outside effects. The other steps, including the [additional price comparison](report.md), are mathematical arguments with finite tests. The first independent check should examine the order of choosing the decoder, observing the placement and sampling the reader's question. A verdict on the earlier upper bound gives no verdict on this example.

From the repository root run

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-exact-scale
sh "$d/verify.sh"
python3 -B "$d/replay.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Formal statement and limits

The isolated [Lean replay](verify.sh) uses Lean 4.19.0 and Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Use `MATH_PACKAGES` for a different location of the package directory. All modules passed with `--trust=0` and warnings as errors. All eight `#print axioms` checks gave only `propext`, `Classical.choice` and `Quot.sound`.

* [Masks.lean](Masks.lean) proves `Padding.level_one` by projecting on coordinate signs and `Padding.inside_le` by flipping a single bit. In particular it gives the bound four for every fixed padding set and reader function bounded by one.
* [Omissions.lean](Omissions.lean) proves `Padding.omitted_bound` and `Padding.reflect`. Each squared difference becomes a product over two independent views with a factor four for omission by both. At fixed views, flipping an unseen coordinate negates one summand and preserves the others. For a seen coordinate the summand is zero and the identity suffices.
* [Menu.lean](Menu.lean) proves `Padding.moment` by induction with these involutions and the hyperbolic cosine bound. `Padding.menu` charges an arbitrary selector by summing the exponential moments over all reports and using the tangent inequality for the exponential.
* [Outside.lean](Outside.lean) proves `Padding.linear_bound` and `Padding.outside_bound`. For a finite nonempty coordinate type of size $n$ and a fixed menu of at most $`2^q`$ reader functions bounded by one, any selector depending on the entire fair set $D$ has expected outside sum at most $`4+16\sqrt{2nq\ln2}`$. Choosing a maximizer at each $D$ gives (2) of [the lemma](effects.md#the-outside-effects). In particular the proof includes the price of adaptation to $D$.

The formal statement uses unconditioned fair sets. It ends before truncating $D$ by size, sampling an injection and bounding the first message. It imposes no distribution on the reports. In applying it, one fixed tape gives one decoder family, and only the selected member of that family varies with the inputs.

## Explicit sufficient size

The proof is asymptotic. Here is a conservative sufficient value for (5) of [the proof](proof.md#an-obstruction-for-arbitrary-chains). For $`a\ge512`$, $`m=2^a`$, $`t=am`$, $`n=4tm`$ and $`p,q\le t/256`$,

```math
\begin{aligned}
\sqrt{2p\ln2/t}&\lt3/32,\\[0pt]
\frac{(12+48\sqrt{2nq\ln2})m^{1/4}}{n}
 &\le 4m^{-1/4},\\[0pt]
2^{m(11/8-a/256)}&\le 2^{-5m/8}\le 1/m.
\end{aligned}
```

For the middle inequality the first summand costs at most $`m^{-1/4}`$ and $`48\sqrt{2q/n}\le3/\sqrt m`$. Thus total correlation is bounded above by

```math
6/32+4m^{-1/4}+1/m+1/\sqrt m\lt 1/5.
```

The last expression decreases with $m$. These slack bounds allow a test using integer inequalities alone.

## Finite replay

[replay.py](replay.py) uses the standard library. These are exact counts.

| Test | Count | What was exercised |
|---|---|---|
| Small placement domain | 240 placements, 2,764,800 legal triples | Two rows and two columns in a five-point universe, every injection, both choices for its unused point, all words and tables |
| Equal placements | 11,520 triples | 3,840 with nonempty padding, always the required column |
| Mismatches | 1,376,640 vulnerable triples | A positive answer if colors collide despite a negative target. All unequal colors force the correct answer |
| Two independent views | 6,144 identities | Every Boolean decoder on three points, every padding set and every coordinate |
| Report moment | 8,192 checks | Two specified pairings per decoder on three points and every selector on four possible tables |
| Prefix rounding | 32,896 checks | Largest budget in each unsaturated prefix class at every exponent from one through 256 |

The small placement test changes the size relation to make enumeration possible. It checks the legal maps and cyclic rectangle obstruction. The separate arithmetic check handles the large parameters.

An adverse test shows why one cannot carry the bound four from inside to outside after choosing a report. On a three-point universe the largest average outside sum for one fixed Boolean function is $5/2$. For a menu of two, exhaustive maximization gives $121/32$, still below four. For three functions use the three tests that return positive on meeting a particular pair. Choosing the best after seeing $D$ gives $35/8$. Indeed the maxima at padding sizes zero through three are $8,8,1,0$. A menu of all functions gives six. These values concern the quantifiers of the lemma alone.
