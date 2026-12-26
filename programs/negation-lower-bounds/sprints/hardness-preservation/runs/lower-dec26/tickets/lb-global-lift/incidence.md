# A shared lift can need essentially every deletion call

**GLOBAL · obstruction for an interface.** Give the lift the ordinary recognizers of **both** fixed graph orbits. They may return an isomorphism on members. Allow both signs, arbitrarily adaptive positive wiring between evaluations, shared gates, unbounded depth and even free monotone maps. At $`d=\lfloor\log_2 N\rfloor`$ there is no polynomial bound on calls to these supplied circuits if the wiring is shared across templates of the same size and weights. The lower bound matches the [deletion recurrence (3)](https://github.com/amcnamara/research-complexity/blob/d8591da4f06ebadfd41fb39f70ddf98ae9bf06f9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/lift.md) within a polynomial factor. Every task has **one** lower orbit and **one** upper orbit.

The bound also applies to polynomially many choices of wiring based on the lower template alone, and to a smaller menu chosen from both graphs. The examples have cheap unrestricted positive circuits. Thus an implication using just signed evaluation cannot follow in this form. The unrestricted nonuniform question permits more information and different gates.

## A dense set of independent coordinates

Use $n$ data vertices and a clique of $`2n+2`$ anchors. Data vertex $j$, $`1\le j\le n`$, has just the first $j$ anchors as neighbours there. Write $`v=3n+2`$, $`N=\binom v2`$ and take $m$ to be $`\binom n2`$ or one less, so $`m-d=2t`$ is even. Use large $n$ and $`1\le d\le m/3`$. Put $`b=t+d=m-t`$. For $`S\subseteq[m]`$, write $`H(S)`$ for this graph with data edges exactly $S$ among the first $m$ data pairs. All other data pairs are absent.

No data vertex has degree above $`2n-1`$. Every anchor has degree at least $`2n+1`$. Any spanning containment must map anchors onto anchors. The number of anchor neighbours cannot decrease at any data vertex. The numbers on both sides are precisely one through $n$, so every data rank must be fixed. Hence

```math
\exists\,\pi,\quad \pi H(S)\subseteq H(Z)
\quad\Longleftrightarrow\quad S\subseteq Z. \qquad (1)
```

Every $t$-set $S$ defines a task with lower $`H(S)`$ and upper $`H([m]\setminus S)`$. Both weights are the same across tasks, with difference $d$. Equation (1) excludes containment in each task. More generally any $t$-set $S$ and $b$-set $Z$ with $`S\not\subseteq Z`$ give a task.

Each of these templates has an ordinary recognizer of polynomial size, unconditionally. On an input with the correct degree threshold partition, identify the unique data vertex of each rank and order anchors by decreasing number of data neighbours, breaking ties by physical label. On a copy this gives a map from the template since the only equal anchor degrees are on interchangeable vertices. Check the map, bijectivity and the full edge table. Reject failures with a fixed dummy witness. All counts, comparisons, selection and verification have polynomial Boolean size.

## Exactly what a call supplies

Fix a positive wiring diagram with the graph input, constants and $q$ sites in topological order. Each site can query a supplied recognizer using two positive wires per input coordinate, one for each sign. It can return both signs of membership and of every bit of the witnessing permutation, dummy zeroes on nonmembers. A site with both recognizers on **the same query** still counts just once. Each distinct query at a site is counted separately. Previous outputs may be used to choose later queries. The diagram has no other information about the templates except the advice explicitly charged below. In particular, evaluating on fixed graphs before the actual input arrives is allowed within $q$.

On exact rails $`(p_i,r_i)=(x_i,1-x_i)`$ a supplied circuit must be correct. Elsewhere it runs as written. We can choose legal presentations such that every output pair off exact queries is independent of the templates. For each output bit $f$ of the ordinary circuit use the ordinary expression

```math
\left(\bigvee_i (x_i\land\neg x_i)\right)\lor
\left(\left(\bigwedge_i (x_i\lor\neg x_i)\right)\land f(x)\right)
```

on ordinary inputs. Equivalently let $`J=\bigvee_i(p_i\land r_i)`$ and $`L=\bigwedge_i(p_i\lor r_i)`$. After keeping both signs by De Morgan, the two outputs are $`J\lor(L\land f^+)`$ and $`L\land(J\lor f^-)`$. This works even when $f$ uses NOT gates. Their off-exact values are fixed by $J,L$, the guards are shared, and sizes can be padded. This adapts the [signed-call guard](https://github.com/amcnamara/research-complexity/blob/4ea374e7852e83c010466d04f5c8ce75a1f64b42/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band/barrier.md#why-a-reversal-forces-a-shared-word). We require success for every correct supplied presentation. A transformation free to replace a supplied circuit after reading its gates is outside this model.

Compare two runs using the same wiring on ordered graph inputs but possibly different recognizers. If the output drops, consider the first site with a drop on any wire. Its queries are ordered. If either is inexact, its output equals what that run would give with the other recognizer, contradicting monotonicity with the same recognizer on both runs. Two ordered exact queries are identical. On that common query at least one of the two tasks must have a member of a queried orbit, since all failures return the same answer and dummy. Each exact query names at most one template set by (1), with weight determining the side. This argument also permits marked versions which check the entire same underlying graph and return a fixed value on failure. It does not cover an oracle that can test agreement on an arbitrary subset of coordinates.

## One hidden set for the two orbits

For disjoint $t$-sets $S,T$, compare the **lower** experiment for task $S$ with the **upper** experiment for task $T$, both in the displayed labelling. Their raw inputs are ordered by (1), but the required outputs are one and zero. The common query just proved necessary must name $S$ or $T$, decoding a $b$-set by taking its complement. A site whose common query names $T$ lets the lower experiment guess $T$ using just its own trace. A site naming $S$ lets the upper experiment guess $S$.

The graph of ordered disjoint pairs has

```math
M=\binom mt\quad\text{vertices},\qquad
D=\binom{m-t}{t}=\binom bd\quad\text{partners per vertex}.
```

Each fixed lower experiment can guess at most $q$ upper partners. Each fixed upper experiment can guess at most $q$ lower partners. Charging every ordered incidence to one of the guesses gives $`MD\le2Mq`$. More generally, if each required output has error at most $`\epsilon\lt1/2`$ over a common distribution of diagrams, fix the coins for the counting step and average. This gives

```math
q\ \ge\ (1-2\epsilon)\binom bd/2. \qquad (2)
```

This uses one hidden set per task and no mixture of upper orbits. The incidence is **between** tasks. It does not assert a containment between the two orbits of any one task.

For all large $n$ in this range, $`t=\Theta(N)`$, so $`\binom Nd/\binom bd\le(N/(b-d+1))^d=2^{O(d)}`$. Thus (2) for exact answers is within a polynomial factor of the $`\binom Nd`$ evaluations in the general upper bound when $`d=O(\log N)`$. At $`d=\lfloor\log_2 N\rfloor`$ both have base-two logarithm $`(\log_2 N)^2-(\log_2 N)\log_2\log_2 N+O(\log N)`$, by the elementary binomial bounds. The obstruction is already superpolynomial for any diverging $`d=O(\log N)`$.

## Wiring chosen with partial information

Now use **all** valid tasks $`(S,Z)`$ in (1) of the two specified weights. Give the designer $h$ diagrams, with arbitrary choice $`c(S,Z)\in[h]`$ for each valid task, and charge the maximum $q$ of their call counts. Assume exact correctness with those choices. This comparison allows a diagram to diverge adaptively on different tasks.

Choose $`(X,Y)`$ uniformly from inclusions of a $t$-set in a $b$-set. Independently choose a uniform $b$-set $W$ and a uniform $t$-set $V$. Compare the lower experiment for $`(X,W)`$ to the upper one for $`(V,Y)`$ when both tasks are valid and their colours agree. Write $P$ for the probability of this event.

Given $X,W$, the left trace of a valid task can guess $Y$ from among $D$ possibilities or $V$ from among $M$. Given $V,Y$, the right trace can guess $X$ from among $D$ possibilities or $W$ from among $M$. Count matches **before** conditioning on equal colours. A shared query that names a template on either side gives one of these guesses by the other trace. Thus

```math
P\le 2q(1/D+1/M)\le4q/D. \qquad (3)
```

**Only the lower template chooses the wiring.** Then $`c(X)=c(V)`$ has probability at least $`1/h`$ by the sum of squared colour frequencies. Invalidity costs at most $`2D/M`$. Consequently

```math
q\ \ge\ \frac D4\left(\frac1h-\frac{2D}M\right). \qquad (4)
```

The same holds for the upper template alone. At logarithmic surplus even polynomially many lower-specific diagrams still require superpolynomially many sites. Conversely if $q$ is polynomial the number of advice bits from the lower template is at least $`\log_2 D-O(\log N)`$. One polynomial-size circuit diagram per advice string is allowed, with no constraint on how the advice was extracted.

**Both templates choose the wiring.** For a row $x$ use

```math
C(x)=\{i:\Pr_W[(x,W)\text{ valid and }c(x,W)=i]\ge\theta\}.
```

There are at most $`2^h`$ possible sets. Hence $`C(X)=C(V)`$ with probability at least $`2^{-h}`$. As $V,Y$ are independent, the probability that $`(V,Y)`$ is invalid or its colour is outside $`C(V)`$ is at most $`D/M+h\theta`$. On the remaining coincidences, still without seeing $W$, the desired colour is in $`C(X)`$. Therefore $`P\ge\theta(2^{-h}-D/M-h\theta)`$. Taking $`\theta=2^{-h}/(4h)`$ gives

```math
D/M\le 2^{-h}/4\quad\Longrightarrow\quad
q\ge D/(32h\,4^h). \qquad (5)
```

At $`d=\lfloor\log_2 N\rfloor`$ this still excludes polynomial calls when $`h=o((\log N)^2)`$. Here $h$ counts diagrams. These bounds also allow a fixed distribution of diagrams within each colour with pointwise inverse polynomial advantage. Amplify by polynomial independent repetitions and majority. There are fewer than $`2^{2m+N+1}`$ task-input pairs. By the usual concentration bound and a union bound one can fix coins simultaneously for each colour, increasing $q$ by a polynomial factor.

## Boundary and checks

On this family there is a positive implementation with **zero** calls given the index of one data edge in $`S\setminus Z`$. The anchor indicators have a fixed count and so are available in both signs by the [slice trick](https://github.com/amcnamara/research-complexity/blob/d8591da4f06ebadfd41fb39f70ddf98ae9bf06f9/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-pair/flag.md#equal-weights). Among data vertices the threshold for at least $j$ anchor neighbours also has fixed count. Recover both signs for each threshold in the same way. Consecutive thresholds identify the data ranks. Test the chosen edge by OR over the possible labelled endpoints with those ranks. All gates are positive and the price is polynomial. Thus $m$ choices using **both** graphs suffice on these examples. The lower-only bound (4) does not extend to that much joint information. In particular, (2)–(5) are lower bounds for shared evaluation, with no lower bound for arbitrary positive redesign of a fixed pair.

[Incidence.lean](Incidence.lean) proves the first-site guessing implication for an ordered comparison with a common baseline off hits, and the directed edge count from two lists of guesses. Both declarations passed at trust zero using only `propext`, `Classical.choice` and `Quot.sound`. [incidence.py](incidence.py) checks the degree split and counts on 33,866 template graphs, 46,656 ordered sign comparisons including 112 drops, 39,106 ordered incidences, and all eight two-colour menus on the smallest example. The construction, diagram interpretation, menu inequalities and prices are hand proofs.

```sh
ticket="$PWD"
root=$(git rev-parse --show-toplevel)
(cd "$root/../math" && ~/.elan/bin/lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Incidence.lean")
python3 -B incidence.py
```

The previous [central-band argument](https://github.com/amcnamara/research-complexity/blob/4ea374e7852e83c010466d04f5c8ce75a1f64b42/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band/barrier.md) uses ordinary circuits for total monotone targets differing near a threshold. Here exact recognition restricts a distinguishing query to a single graph type, and disjoint sets supply both endpoints from the same family. Compare [Kardeş v1, Lemma 5.1](https://arxiv.org/pdf/2612.00464v1#page=10) on the upper side. No priority claim.
