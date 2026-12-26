# Every adjacent size separation would give one for the last NOT

**Candidate for [extract](../../../../../../OBLIGATIONS.md).** In the [single-output comparison](../../../../SPRINT.md), polynomial removal of the last NOT implies polynomial removal of **one** NOT at *every* budget, with a uniform exponent. In fact it suffices to handle increasing bits with one NOT and at most as many gates as inputs. The converse is immediate. The existence of either simulation is open.

## A finite reduction with additive costs

Use exact Boolean DAGs on the full cube, binary AND and OR, unary NOT including at inputs, free constants, wires and fan-out. Write $`S_b`$ for minimum total gates at most $b$ NOTs. Let a size $s$ circuit on $n$ bits with exactly $q$ NOTs compute an increasing bit $f$. For **every** $`0\le k\le q`$ there is one total increasing bit $F$ on $`n+k`$ independent inputs satisfying simultaneously

```math
S_{q-k}(F)\le s+3k,\qquad
S_{b+k}(f)\le s+S_b(F)\quad\text{for every }b\ge0.                 \qquad (1)
```

There is no promise on the new inputs. The second inequality covers every redesign of $F$, including new guards. The input length changes only in the reduction. The recovered circuit computes the original $f$ on the original inputs.

**Construction.** Take the first NOT in a topological order. Its input $G$ is increasing. Replace its output at every use by one fresh bit $y$, obtaining the answer $`H(x,y)`$. Append

```math
(G\land y)\lor((G\lor y)\land H(x,y))
=\mathrm{Maj}(G,y,f(x)).                                         \qquad (2)
```

When $`y=G`$ the first two votes decide. Otherwise the altered circuit computes $f$. The right hand side proves monotonicity on the entire enlarged cube even if $H$ falls. Four binary gates replace one unary gate. Repeat on the next original NOT, keeping every earlier binary gate and appending the new majority at the end. Each new first guard is positive in the then available inputs. This proves the source bound.

**Recovery.** Build the original circuit through NOT $k$ once, using at most $s$ gates. Feed its $k$ NOT outputs in order to the $k$ new inputs of any implementation of $F$. Every replaced wire is now correct and each appended majority has two opposite votes, so the answer is $f$. This charges the complete production of the new signals, even if the original guards share all their binary work. For $`k=0`$ use no prefix.

## Quantifiers and lengths

Take $`k=q-1`$ when $`q\ge1`$. The positive size of $F$ is at least $`S_{q-1}(f)-s`$. If a supplied circuit already uses fewer than the allowance, there is nothing to delete.

* Suppose $`S_0(h)\le N^d`$ eventually for all increasing $N$-bit functions $h$ with $`S_1(h)\le N`$, for one fixed $`d\ge1`$. Given $`s\le n^a`$, pad $F$ by ignored variables to $`N(n)=n+4n^A`$, $`A=\max(1,\lceil a\rceil)`$. This covers both the length and size since $`q\le s`$. Fix the padding to zero on return. The target costs at most $`n^a+N(n)^d`$, hence at most $`n^{Ad+1}`$ for all sufficiently large $n$, independently of $q$. No enumeration of transcripts is needed.
* Conversely take a single family witnessing a superpolynomial adjacent cost and use a supplied small source at each length. Put its $F$ on **every** length $`N(n)\le N\lt N(n+1)`$ by padding. Use zero where the supplied circuit already fits the smaller allowance or before the first source length. Then $`S_1\le N`$ and, on the lengths requiring deletion, $`S_0\ge S_{q-1}(f)-n^a`$. Since $`N(n+1)=O(n^A)`$, unbounded exponents along a subsequence remain unbounded. An eventual superpolynomial lower bound also stays eventual. This uses only nonuniform choices. Given topologically ordered sources the gate transformation itself is explicit.
* Failure of the uniform simulation likewise gives a single family by selecting one counterexample at each of strictly increasing lengths with successively higher target exponents and zero elsewhere. Conversely a last-NOT separation is already adjacent.

One can keep $n$ unchanged in a weaker extraction for $`2^{q-1}\le n`$. Fix the new inputs in the reverse sweep below to each possible word. These increasing restrictions use one NOT at size at most $s$ since each fixed majority simplifies to AND or OR. Compute the actual prefix once and select the right answer by AND and OR using both signs already present. If all the restrictions have positive size at most $M$, then $`S_{q-1}(f)\le s+2^{q-1}(M+q+1)`$. Inequality (1) needs no such bound on $q$.

## When can this extension absorb a fall?

Here $f$ may be nonmonotone. Record the **inputs** to the first $k$ NOTs as a binary integer $`R(x)`$, first bit most significant. It is increasing by first divergence. At a fixed prefix the next guard is positive in the raw bits. Consider the code $`(x,\overline{R(x)})`$ with bitwise complements.

There is a total increasing extension agreeing with $f$ on the code **if and only if** $R$ strictly rises on every comparable fall of $f$. Necessity follows by comparing equal-prefix code points. For sufficiency, replace all $k$ NOT outputs by independent bits $y$ and form an alternative extension by folding the same majorities (2) around the altered answer in **reverse** order, from guard $k$ to guard one. Use each guard computed with the new earlier inputs. The first differing position against the word $`\bar y`$ overrides the suffix. Thus the output is

```math
[R(x)\gt\bar y]\lor([R(x)=\bar y]\land f(x)).                     \qquad (3)
```

The right side is increasing in $y$ and in $x$ under the stated strict-rise condition, using the bitwise order on inputs and numerical order on words. It recovers $f$ and has the same costs as (1). The two folding orders may differ off the code. Only the reverse order is used for (3).

More generally let **any** auxiliary circuit with $k$ NOTs produce a vector $z(x)$. An increasing extension on $`(x,z(x))`$ forces its NOT word to rise on each fall. Otherwise at equal words all outputs $z$ are increasing on that pair, by freezing the NOTs. This necessity permits arbitrary positive processing of the tags or raw bits, arbitrarily many tags and arbitrary off-code values.

For the [one-fall history](https://github.com/amcnamara/research-complexity/blob/0ec51eb7198ea953ffa70c34cfa5bf9ce19514a3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-history/one.md), depth one needs one strict increase on a fall from length zero to one. At every larger depth the two embeddings preserve the child answer by even offsets. They force the inherited span below the permutation section and above the Hall section respectively. A span below twice the child requirement puts a cheap positive threshold between the two sections. This is the [width argument](https://github.com/amcnamara/research-complexity/blob/0ec51eb7198ea953ffa70c34cfa5bf9ce19514a3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-residual-history/rank.md#width-doubling-for-every-cheap-rank) with the [reviewed Hall bound](https://github.com/amcnamara/research-complexity/blob/1f7b76a7351b3f6d2237da83da9786727c558f1d/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-hall/review.md). Every threshold of the NOT word costs at most the auxiliary size, by freezing to the comparison word and using the reverse sweep with tie value one. Hence, at auxiliary size $`\le B=m^{\lfloor m^{1/16}\rfloor/200}`$ on the original scale,

```math
2^k-1\ge 2^{j-1},\qquad k\ge j.                                   \qquad (4)
```

Thus even **existence** fails for an increasing extension through auxiliary circuits within the old $`j-1`$ budget. The bound on tag production is tight at polynomial size. Use the original $j$-NOT circuit, replace all NOTs and apply (3), getting a positive completion. This argument does not constrain completions whose code costs more. For an increasing source, the strict-rise base case is absent and (1) applies instead.

## Checks and attribution

[Lean](Lift.lean) models a DAG by a growing supply of reusable wires, with an index for the number of gates through the last NOT. Start with the coordinate projections and constants. `Adjacent.first` and `restore` check (2) and recovery. `extract` and `last` prove the iterated cost statement and its final step for arbitrary increasing input stocks and arbitrary redesigned targets. `Space` adds one proposition-valued coordinate per step with the product order. Lean 4.19.0 printed only `propext`, `Classical.choice` and `Quot.sound` for all four. Padding, (3), (4) and the interpretation of this gate model are hand arguments. [Finite checks](lift.py) tested (3) and its exact monotonicity criterion on 17,520 nonempty prefixes of 15,120 three-gate DAGs on two bits with at least one NOT. Of 4,090 prefixes of nonmonotone outputs, 502 failed the criterion. These counts do not test asymptotic hardness.

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-one-fall
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Lift.lean")
python3 -B "$d/lift.py"
```

[Fathi, Lemma 7, pp. 8–9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) gives the frozen comparison with a **constant** word. The [retained-prefix comparison (14)](https://github.com/amcnamara/research-complexity/blob/5fe30d22a0b26e157bee484767e5b9648a1fcfa2/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-synth-iteration/ranks.md) selects among separately priced cuts. [The earlier fixed-budget argument](https://github.com/amcnamara/research-complexity/blob/2e4fc47244c31a63beb00f4dede938c26308bf22/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-share-eliminate/budgets.md#the-distinction-between-fixed-and-growing-budgets) merges adjacent clips for constantly many levels. Here one variable per removed NOT and the two-input tie in (2) give a single increasing output, additive overhead, and a reverse inequality uniform in the budget. This reduction makes no claim about repeated polynomial losses and does not supply the missing simulation or separation. Independent check and priority are open.
