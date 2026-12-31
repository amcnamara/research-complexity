# Actual mixed inputs with many simultaneous choices of inactive values

**RESTRICT · [signed](../../../../../../OBLIGATIONS.md) · a supplied graph for testing a block**
[Preceding graph](../ir-internal/simplex.md) and [partial graph budget](../ir-internal/progress.md) at `89754e41e1547341321780aa8361183a4a5e91d9` · [Shared input rule](glue.md) at `ed3c7a99e6ca4a63b599ac10ce3795038d95a6b5`

## 1. What the example has to retain

Take any homogeneous circuit with $M$ physical binary maxima for $`h_m`$ on every real price, in particular one with $`M=G(m)`$. The usual scaling limit removes biases and bounded uniform absolute error. Put

```math
 k=\lceil2\log_2(m+1)\rceil,\quad n=m-k,\quad p=\lfloor n/2\rfloor,\quad
 D=D_m,\qquad a=D-D_n .
```

On the affinely spanning list of weights $`0,e_1,\ldots,e_p`$ for the first $p$ retained bits $x$, choose just $`0,e_1`$ with base weight $`-1`$. The construction works throughout sufficiently small relative neighborhoods of both square prices, including generic choices **after** the redesign. Use $s$ other retained labels $y$, with $`s\le p`$ largest congruent to three modulo twelve. Take $m$ sufficiently large. There are $`l=\binom{s}{2}=2r+1`$ pairs of these labels and $`j=l/3`$ groups of three. In particular $`r=\Theta(m^2)`$.

We want a space of actual surviving hinge values that includes many unavailable comparisons even before asking for the scalar. We also need control over how many genuinely independent earlier readings are available. The following two changes to the preceding graph accomplish these tasks.

* Keep a final comparison at each node of a tree with three children, including a genuine change in the inactive inputs at the bottom.
* Make the trimmed input of the old copy cover **all** prices of a legal lifted child while still vanishing throughout an open region. This gives a budget alternative in Section 5, using the actual old copy.

## 2. Two controls, one common price

Reuse [simplex Section 2](../ir-internal/simplex.md#2-make-two-directional-inputs-agree-at-zero) unchanged. For clarity, at $`q_j=-(U_{\rm reg}-jx_1)^2`$ for $`j=0,1`$ let $`T_j`$ substitute the register word for $`jx_1`$ and extend the resulting retained prices by zero. In the $a$-dimensional space vanishing on these completions, take a basis near $`q_j`$ with $`q_j`$ its average. The explicit basis in that section perturbs the free register coordinates by $`1/(2a)`$ and has strictly negative scores off the prescribed completions. On the coefficients $`\beta_l`$ of $`w-T_jw`$ use

```math
 c=2H(\min_l\beta_l),\qquad
 \beta_l\longmapsto\beta_l-H(\beta_l)+H(\beta_l-c),
 \qquad H(v)=\max(v,0).
```

Leave $`T_jw`$ unchanged. When any coefficient is nonpositive the map is the identity. Otherwise the normal combination is nonnegative in basis coefficients before and after, so the specified completion remains optimal for each fixed retained word. This preserves the parent scalar everywhere. Near the designated square all coefficients are positive and below $c$, so this maps the price to $`T_jw`$. At the other square a word with $`x_1=1`$ completed according to that other square has strictly positive residual, forcing a negative coefficient. Apply the two maps successively for $`6a`$ gates. Both selected centers map to zero, since the completion includes the all-zero word. On the raw child lift $`(u,0)`$ the increments of all coefficient inputs are zero. The two derivative graphs, base and mixed rule therefore pass the same child input through these stages, with zero comparison readings.

On the original parent price use the controls

```math
 \alpha=-w^{\rm raw}_{z_0}-w^{\rm raw}_{x_1 z_0},\qquad
 A=H(\alpha),\qquad B'=A-\alpha
```

for the lowest register bit $`z_0`$. This costs one gate. At the two centers respectively just $A$ and just $`B'`$ are positive. All the mixed and derivative control values are zero on the raw lift. For a gap $v$ use the operation

```math
 J(v)=H\big(H(v+A)-A+B'\big)-B' .                               \qquad (1)
```

The two controls are nonnegative with product zero. Hence $`J(v)=H(v)`$ everywhere by [the two-control identity](../ir-internal/internal.md#4-the-first-changed-branch). For $v$ zero at both centers, the first and second comparisons are strict positive at exactly one center each, in opposite order. Each individual directional execution computes the ordinary hinge on its own input. In the mixture both slots are linear and the operation returns its **current** input unchanged.

Use $w$ from now on for the transformed parent price. After passing the centers to zero we will feed the child executions the same price $`L(u)`$ at a cost of one additional comparison. It copies the retained prices. Set all register singles and the extra pair $`x_2z_0`$ to $`-H(u_{y_1}/3)`$ and all further auxiliary entries to zero. Every completion scores at most its retained score and register zero attains it. This is done **after** the two maps, with the original controls still evaluated on the raw lift. The separate executions below all give $`h_n(u)`$ on these inputs.

## 3. A patch and a surjective input for the old copy

Use a reference price $q$ with singles $3$ on $y$ and $`-1`$ elsewhere. Pairs within $y$ have price $`-2`$, the pair $`x_2z_0`$ has price $`-1`$ and all others have price zero. The winning words select just two labels in $y$, with unit margin to every other count, by $`3t-t(t-1)`$ for $t$ chosen labels. Both preprocessing maps act identically near $q$. Indeed their coefficient sums there are one but the difference between the $`x_2z_0`$ coefficient and the last coefficient is $`-2a`$ by the explicit basis. In particular the region occurs in the actual parent.

As in [simplex Section 3](../ir-internal/simplex.md#3-isolate-a-genuine-maximum-on-pairs), write $`t=w_{y_1}/3`$, $`\delta=1/(16D)`$, $`v_i=w_i-tq_i`$, and set

```math
 \begin{aligned}
 d(w)&=H\left(t-16\sum_i(H(v_i-\delta t)+H(-v_i-\delta t))\right),\\[0pt]
 S(x,c)&=H(x-c)-H(-x-c),\qquad w'_i=S(w_i,\gamma_i d(w)),\\[0pt]
 F&=h_m(w')-4D d(w).
 \end{aligned}                                                    \qquad (2)
```

The change is to use $`\gamma_i=4/3`$ on register singles and $`x_2z_0`$ and four elsewhere. These operations beyond the old copy cost $`4D+1`$ comparisons. At zero margin $`w'=w`$. At positive margin $`t\gt0`$ and $`\sum_i|v_i|\le Dt\delta+t/16=t/8`$. Only two-label words in $y$ can win. Each coordinate moves by at most $`4d(w)`$, so $`F\le h_m(w)`$. Thus taking the maximum of $F$ and all the two-label scores is exact. Near $q$ every deviation hinge is strictly off, $`d(w)=t`$ and all trim hinges are strictly off too. There $`w'=0`$ and the fallback $F$ loses strictly.

**The common shift.** Let $`\phi(u)`$ consist of the retained trimmed coordinates on input $`L(u)`$. The complete trimmed price is $`L(\phi(u))`$ by the factor $`1/3`$ in the new radii. In fact negative auxiliary entries are reduced in magnitude by the same third of the trimming amount as their defining positive single. The map $`\phi`$ is onto.

For any requested retained $u$, set $`x(c)_i=u_i+c\,\mathrm{sign}(u_i)`$ for $`c\ge0`$, taking sign zero at zero. Choose one root of

```math
 4d(L(x(c)))=c .
```

At zero the left side is nonnegative. For $`c=\max(1,u_{y_1})`$ it is zero. If the first $y$ single is nonpositive this is immediate. Otherwise $`c/3\le t\le2c/3`$ and the shifted $`x_2`$ single is either zero or has magnitude at least $c$. Its distance from $`-t`$ is at least $`c/3`$, enough to make the margin vanish. Continuity gives the root. Coordinate shrinkage at this common shift gives $`S(x(c)_i,c)=u_i`$ on every retained entry. This is a proof of surjectivity, with no root finding or price-dependent choice in the circuit.

## 4. Which mixed gaps survive?

Use the $l$ two-label scores $`w_{y_b}+w_{y_c}+w_{y_by_c}`$ as leaves of a tree with three children per internal node. Group consecutive triples first. There are $j$ bottom nodes and $r$ internal nodes altogether. Place all bottom nodes first in evaluation order. For three child values $`a_1,b,c`$ compute $`p_*=c+J(b-c)`$. At the root only, also replace $`p_*`$ by $`F+J(p_*-F)`$. Thus $`p_*`$ is the maximum of the competitors to the first child. The root has three tree children and the additional fallback. It is not a bottom node at the stated large sizes.

Use $`f=p_*-a_1`$. At each bottom node put

```math
 D_*=J(-f),\qquad E_*=H(D_*-A),\qquad
 g=f-2D_*+E_*,\qquad Y=H(g).                                   \qquad (3)
```

At higher nodes simply put $`Y=H(f)`$. The output of the node in both cases is $`a_1+Y`$. On the actual parent, $`0\le E_*\le D_*=H(-f)`$, so $`Y=H(f)`$ in (3) as well. The tree is therefore exactly the maximum proved correct in Section 3. In particular its last hinge supplies the scalar together with the first child.

At the centers, every ordinary price and score after the two maps is zero. Operation (1) then has the two indicated strict slots. The comparison for $`E_*`$ is strictly negative at the first center and tied at the second. In the individual directional runs and base the inner maxima give the same true values. With $`d_-=H(-f)`$ the bottom inputs are

| Evaluation | Actual input to the last hinge |
|---|---|
| Base | $`f-d_-`$ |
| First direction | $`f-2d_-`$ |
| Second direction | $`f-d_-`$ |
| Sum of directions minus base | $`f-2d_-`$ |
| Uncorrected combined graph | $`3(b-a_1)`$ |

The last line uses $`p_*=b`$, $`D_*=a_1-b`$ and $`E_*=0`$ on the **changed** inputs. The three true outputs are identical. Every higher ordinary aggregate gap uses those true outputs. The proposed hinge values in [internal (3)](../ir-internal/internal.md#2-sum-the-errors-before-requesting-any-signals) with zero shifts are consequently $`Y=H(f)`$ at every node. They need not be the values in the uncorrected graph.

For one bottom receiver restore just $`p_*=c+H(b-c)`$ with one paid helper. Use $`p_*-a_1`$ in place of its aggregate input. This agrees on the positive region and is nonpositive elsewhere. It changes the aggregate input on the negative region. Omitting both inactive terms matters. Restoring $`p_*`$ alone in the old mixed formula would give $`3H(f)`$. Using the true outputs as they are recovered and evaluating each higher maximum afresh eventually gives exactly the full $`h_n`$ if the necessary helpers are paid. Each tree reading is shared throughout.

**Full debit.** The new parent and the number of linearized comparisons are

```math
 P=M+6a+4D+3r+3j+4,\qquad Q=2(r+1)+3j+b,\qquad 0\le b\le6a.
```

Here $b$ counts hits in the two initial maps. The control is strict twice. The tree uses $`r+1`$ operations (1) for competitors, $r$ last hinges and $`3j`$ additional comparisons in (3). The original copy is all tied at the transformed centers. The corrected graph retaining every budgeted slot and paying the one preprocessing comparison and $`r+1`$ ordinary competitor hinges costs

```math
 P-Q+1+(r+1)=M+6a-b+4D+2r+4 .
```

There is no net saving from this replay against $M$. At a true starting minimum, the excess $`P-M=O(m^2)=o(M)`$ by the [reviewed bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. Applying local identities to the parent first collapses (1) to one hinge and (3) to $`H(f)`$, losing the hits counted for them. One can also discard all the added operations.

## 5. A generated prefix of prescribed dimension

Let $C$ be any integer child budget from the brief with $`C=\Theta(M)`$ and $`C\le M`$. Use the direct graph consisting of the original copy on $`L(u)`$, including its one preprocessing hinge, and compress all linear dependencies in execution order. This is one explicit all-price child, since register zero always attains equality there. Let $`d_0`$ be its comparison count, the dimension of all these signals over the raw prices by [the dimension lemma](../ir-internal/internal.md#3-an-explicit-rule-with-a-cost-for-getting-stuck).

If $`d_0\le C`$ we already have the required child. Otherwise the surviving ordinary comparisons preceding the tree in our supplied graph have **more** than $C$ dimensions over the common inputs. Indeed they span all the direct readings, including the retained coordinates and the lift hinge, pulled back by $`\phi`$. The trimmed coordinates are linear combinations of available signals. The lift hinge after trimming is the negative trimmed price of a register single. The original copy gives every other required hinge. Composition with an onto map preserves dimension, hence this pulled-back space has dimension $`D_n+d_0`$. Every member vanishes on a neighborhood of the retained part of $q$. Its intersection with the raw linear readings is therefore zero. Adding the one common lift hinge to the raw span can reduce the dimension over this span by at most one. This proves the assertion.

In particular after charging the common hinge we may choose a generated prefix of **any** dimension up to $C$ from the ordinary surviving proposals, retaining independent comparisons in execution order. Every such prefix is affine on the same open region. The count does not assume independent dummy signals. This alternative applies starting at a minimum, including at hypothetical records where the direct branch cannot meet $C$ by the record inequality. It does not make the enlarged parent minimal.

## Checks

[Patch.lean](Patch.lean) proves the coordinate inverse, auxiliary price identity, common scalar intermediate value step, preservation under the inactive terms and the mixed formulas. Lean 4.19.0 reports `propext`, `Classical.choice` and `Quot.sound`. [patch_check.py](patch_check.py) reuses the unchanged [retraction arithmetic](../ir-internal/simplex_check.py) at `89754e41e1547341321780aa8361183a4a5e91d9`. Its small instance has seven labels, one register bit sufficient for these two probes and one triple using the fallback at the same node. All 90 parent, separate execution and repaired scalar tests pass. There are 79 incorrect mixed scalars, 10 trials where the inactive gaps differ between the probes, 30 active patches in both parent and child tests and 30 positive common shifts. It counts 164 added comparisons and 23 unique hits. The general graph, normal neighborhoods, surjection argument and dimension comparison are by hand.

```sh
d=programs/geometric-complexity/sprints/irreversible-restrictions/runs/restrictions-dec31/tickets/ir-block
python3 -B "$d/patch_check.py"
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Patch.lean")
node graph/github_math.cjs "$d/patch.md"
```
