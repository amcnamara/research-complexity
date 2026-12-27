# The same minimum cost can give one answer or exponentially many

This is a **comparison family**, with more independent primary inputs and a different terminal label than the prescribed predecessor. It distinguishes the power of the two-wire variation from that of choosing many circuits. It also tests whether minimality, a constant restriction gap and support alone imply any polynomial bound.

For an integer $`l\ge2`$ take bits $`x,y,d,a_i,b_i`$ with $`1\le i\le l`$. Let

```math
\begin{aligned}
 H_l&=\bigvee_{i=1}^l b_i\land(x\lor a_i),\\[0pt]
 F_l&=(y\lor d)\land(\neg y\lor x)\land H_l,\qquad
 T'=\{y=x=1\}.
 \qquad (9)
\end{aligned}
```

On $y=1$ only $T'$ can be nonzero. Its table there is the simple OR of the $`b_i`$, independent of every $`a_i`$ and of $d$.

**Claim.** With precisely the same gate convention as in [the principal problem](one.md#setting),

```math
 C(F_l)=3l+4,\qquad C(F_l|_{y=0})=3l . \qquad (10)
```

We prove the lower bounds below. Consider the following two graphs.

* Implement (9) as written, paying $`3l-1`$ for $`H_l`$ and five other gates. Force $d$ low at its unique use. This kills all $y=0$ entries. Force $x$ low at a subset $I$ of the $l$ uses inside $`H_l`$, leaving the guard $`\neg y\lor x`$ alone. Every choice gives zero off $T'$. On $T'$ the output is
  $`\bigvee_{i\notin I}b_i\lor\bigvee_{i\in I}(b_i\land a_i)`$.
  With just $`b_i`$ high and $`a_i=0`$ the answer tells whether $`i\notin I`$. Thus there are $`2^l`$ distinct answers from this **one** minimum graph, including the empty $I$. By instead including the use at the guard in every $x$ clamp, all $`2^l`$ choices still agree off $T'$ and now give the **same zero** on $T'$ as well. The extra use makes the two leading factors $y$ and $`\neg y`$.
* Use the alternative presentation

```math
 (y\lor d)\land
 \left[\left(x\land\bigvee_i b_i\right)\lor
 \left(\neg y\land\bigvee_i (a_i\land b_i)\right)\right] . \qquad (11)
```

The two cases of $y$ prove equality. The cost is $`1+l+(2l+1)+2=3l+4`$, using no sharing beyond primary inputs. There are at most two uses per source. Forcing groups at the same pair $d,x$ gives at most four outcomes. Even summing over all pairs and polarities gives $`O(l^2)`$ outcomes from this presentation.

## Why the graph in (9) is minimum

A trimmed constant-free graph on $n'$ essential inputs having $B'$ binary gates has exactly $`B'-(n'-1)`$ uses in excess of one per nonoutput wire. Count the input pins of the binary and unary gates, noting that unary gates add one wire and one pin each. A wire with multiple uses is a fork. In particular a function depending on $n'$ inputs needs $`n'-1`$ binary gates. All the following minimality arguments apply also when constants are charged, by simplifying constants first.

### Removing a pair

For either $`F_l`$ or $`d\land H_l`$, specialize $`b_i=0`$ and choose $`a_i`$ freely. The new function is the corresponding function with $`l-1`$ pairs. If $`l\ge2`$, at least three gates can be saved.

There are at least two distinct gates directly reading $`a_i,b_i`$. Otherwise all information from these variables would pass through a single bit. On $y=0,d=1$ (or just $d=1$ for the restriction), the pair gives three distinct residual functions $`H_{l-1}`$, $`H_{l-1}\lor x`$, and one. If there are three or more readers, all disappear. With two, take the later reader in a topological ordering. If it reads $`a_i`$, choose that input to force the gate constant. An AND or NOT reading $`b_i`$ is already forced. A forced later reader cannot be the output because the specialization is nonconstant, and its successor outside the readers is a third loss.

The only remaining case has later reader OR with $`b_i`$ and no $`a_i`$ pin. The earlier reader then takes $`a_i`$. There is a path from the earlier one to the output bypassing the later one, since $`a_i`$ matters when $`b_i=1`$, which forces the later OR. Choose $`a_i`$ to make the earlier reader constant. Its first successor on that bypass is a third lost gate. This argument also works if both readers share further consumers.

The restriction $`d\land H_1`$ needs three gates by dependence on four inputs. This proves its part of (10) for all $l$ by induction. It remains to exclude nine gates for $`F_2`$, since the same pair argument then proves the full lower bound.

### Conflicting two-variable restrictions

All seven variables of $`F_2`$ are essential. The variable $y$ can influence the result in either direction, so some NOT is needed. If there were at most nine gates, at most eight could be binary and at most two extra uses would be available.

For the path argument, two variables have a conflict if, after fixing all other variables in two different ways, they yield two functions of both variables with one of the following properties.

* The direction of influence of one variable changes and the direction of the other stays the same.
* The two functions are positive AND and positive OR.

Such variables cannot each have just one path to the output. They also cannot have their first and only routes merge **before or at a single shared fork** with no earlier branching of either variable. In either case consider the first common gate on the routes. With all other variables fixed and both variables still essential, the paths up to that gate transmit the variables with fixed signs. The common gate combines them by AND or OR, and the remainder sees them through a single bit. Its only nonconstant action on that bit is to pass or complement it. That can reverse both signs together but cannot produce a conflict. This reasoning allows arbitrary negations.

There are conflicts between $x$ and each $`b_i`$. At $y=0,d=1$ with $`a_i=0`$, kill the other term to obtain AND. Instead take $`a_i=1`$ and set the other $b$ high and the other $a$ low to obtain OR. There are also conflicts between $y$ and each of $`x,d,b_1,b_2`$.

| Other variable | Increasing in $y$ | Decreasing in $y$ |
|---|---|---|
| $x$ | $`y\land x`$ with $d=0$ and one live term having both inputs high | $`\neg y\lor x`$ with $d=1$ and the same live term |
| $d$ | $`y\lor d`$ with $x=1$ and a live term | $`\neg y\land d`$ with $x=0$ and a live term |
| $`b_i`$ | $`y\land b_i`$ with $`x=1,d=0`$ and the other $b$ low | $`\neg y\land b_i`$ with $`x=0,d=a_i=1`$ and the other $b$ low |

Here a live term can be obtained by taking its $a$ and $b$ high. In particular $y$ has multiple paths to the output, and either $x$ or **both** $b$ inputs must have multiple paths.

### The two forks would be on the raw inputs

No pair of the seven inputs can have only one common outlet through a gate combining them directly. Each pair gives at least three different residual functions of the other five variables. This last small fact can also be checked from (9) by the following finite calculation, with the same check in [the accompanying test](examples.py).

```text
For each unordered pair of the seven coordinates
    For each of its four settings
        Record the 32 values of (9) with the other bits in binary order
    Check that the number of different records is at least three
```

Consequently the first fork, if any, carries a single primary input $h$ or its complement. Otherwise its formula of ancestors contains a bottom pair with no other use, violating the preceding test. One fork, even of degree three, would leave all other variables with single paths, already excluded. Thus there are two forks, each of degree two.

Let $J$ be the other variables reaching the second fork. Every variable in $J$ has just one path to that fork, and no other outlet. The variables with multiple paths are exactly $`\{h\}\cup J`$. No conflicting pair can be in $J$. For each fixed $h$ there are at most **two** different residual functions as all of $J$ varies, since it passes through one bit. These statements hold also if $h$ reaches the second fork.

* If $h$ is neither $x$ nor $y$, then $J$ must contain $y$ and either $x$ or at least one of the two $b$ inputs. This contradicts the conflicts.
* If $h=x$, then $J$ contains $y$ and can additionally contain only $a$ inputs. Suppose it contains $`a_i`$. Fix $x=0$ and the other $a$ high. The choices of $`y,a_i`$ give zero, $`d\land b_j`$ for the other index $j$, and $`d\land(b_i\lor b_j)`$. These are three distinct residuals on variables outside $J$. Thus $`J=\{y\}`$.
* If $h=y$ and $x$ is outside $J$, then both $b$ inputs are inside it. Set $y=0,d=1$ and $`a_1=1,a_2=0`$. Choices of the two $b$ inputs give zero, $x$ and one, which are distinct on the outside input $x$. Here and below a fixed variable may be inside $J$ or may just restrict the witnesses outside it. If $x$ is inside $J$, both $b$ inputs are outside. At $y=0,d=1$ any $`a_i`$ inside $J$ together with $x$ gives zero, $`b_i`$ and $`b_1\lor b_2`$ when the other $a$ is low. Finally if $`J=\{x,d\}`$, set $y=0$ and vary $x,d$ to obtain zero, $`a_1b_1\lor a_2b_2`$ and $`b_1\lor b_2`$. Thus $`J=\{x\}`$.

If both branches of the first fork enter the second, the pair $x,y$ reaches the rest through one bit, impossible. If just one branch enters, its join with the other input (possibly via negations) blocks that other input at one value of $h$. Yet $x$ matters for either $y$ and $y$ matters for either $x$. Therefore the forks are separate copies of the two inputs, possibly complemented.

### Two occurrences of each flag are insufficient

Unfold the forks and move negations to leaves for this argument only. We would have a formula with $x$ twice, $y$ twice and each other variable once. Set $y=0$. All the single occurrences are still needed. Both occurrences of $x$ are needed because of its AND and OR conflict with a $b$ input already at $y=0$. The two $y$ leaves cannot meet before combining with another variable since that would make the function unate in $y$ or independent of it. Thus every $y$ occurrence enters neutrally at this restriction.

Next set $x=0$ as well. The other five inputs are all essential and no two $x$ leaves could have merged into a single effective input, by the same conflict. Thus both $x$ leaves also entered neutrally. The remaining read-once tree computes

```math
 d\land((a_1\land b_1)\lor(a_2\land b_2)).
```

It must have exactly this structure up to exchanging siblings. All signs are positive by essentiality and monotonicity. For every pair, an essential two-variable restriction determines the operation of their lowest common ancestor. Cross-pair ancestors are OR, and ancestors within either pair and between $d$ and any other leaf are AND. Thus the root isolates $d$ and the OR below it separates the two intact pairs.

Return to $x=1$ with $y=0$. This replaces at most two subtrees by constants in that tree, and the result must be $`d\land(b_1\lor b_2)`$. Neither $d$ nor either $b$ may be cut away. Both $a$ inputs must disappear, so each was replaced by one at its own leaf. Therefore the entire $y=0$ tree was $`d\land H_2`$ with one $`x\lor a_i`$ in each term. Nested insertions on the same edge could not remove both $a$ inputs.

Finally set $y=1$ instead. We can replace at most two subtrees of this last tree by constants. Neither $b$ can be lost, so one replacement must remove $d$ and the other can act in at most one of the two terms. The unchanged term still produces one when $x=0$ and its $a,b$ are high. This contradicts $`x\land(b_1\lor b_2)`$. This finishes the lower bound.

## Strength and limitations of the comparison

If desired, replace $d$ by the OR of three new inputs. Each minimum cost rises by exactly two. The upper bound uses two ORs and the lower bound sets two new inputs to zero successively, retaining essentiality at each step. The forced source is then the OR wire. For $`l\ge3`$ every assignment of any two primary inputs other than $y$ occurs on a positive $y=0$ input. Keep an unused pair live and an unused guard input high. Thus the two-primary coverage test alone does not resolve pairs with internal wires.

The gap in (10) is four. All inputs and the simple terminal label are shared by the two graphs for this function. The terminal set has codimension two, and its label is an OR on $l$ variables with many other free bits. The number of independent inputs here grows **linearly** with gate cost. For the guarded question it is logarithmic, the free bits and the label are prescribed, and the field, payload and fixed predecessor matter. This example does not give large lists for that distribution.
