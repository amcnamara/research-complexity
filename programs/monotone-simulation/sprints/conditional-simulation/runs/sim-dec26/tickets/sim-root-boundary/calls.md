# Exact price of using a signed slice on all candidate subsets

This tests the intermediate extension guarantee of [HOST's signed conversion](https://github.com/amcnamara/research-complexity/blob/f9795736e442d2361ec0815ded7a59bc8586b841/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-host-unmasked/linear.md). The two promises at the beginning of that note imply exact subset extension through the specified gap. Indeed, a positive circuit accepting a low input also accepts every superset. Its stated soundness supplies the reverse implication. Here depth is unrestricted. We allow a different good partition for **each upper word**, and even a different refinement for each part on that word.

## The interface

Use nonuniform binary AND and OR, free wires, constants and fan-out. An ordinary circuit also pays for unary NOTs, including input negations. A signed description of a bit $f$ is a positive DAG on both signs of $m$ bits. On consistent pairs it computes $f$. An OR of signed CNFs is one allowed description. A template connects ordered pairs of positive signals to the signed input ports and can use the answer of an earlier call to prepare later signals. It is fixed independently of the supplied description and predicate. Each distinct binding counts once, even with arbitrary reuse. One may obtain the dual output too, exchanging the signs and dualizing the gates.

Let $`\mathcal P`$ be a family of sets of size $p$. Upper inputs $Y$ belong to an arbitrary specified family $`\mathcal Y`$. Write

```math
 \mathcal P(Y)=\{Z\in\mathcal P:Z\subseteq Y\},\qquad
 M=\max_{Y\in\mathcal Y}|\mathcal P(Y)|.
 \qquad (1)
```

Take $`M\ge1`$. Require exactness on each $`Z\in\mathcal P`$ and require on $`Y\in\mathcal Y`$ the bit

```math
 [\exists Z\in\mathcal P(Y),\ f(Z)=1] .
 \qquad (2)
```

For the gate upper bound take $`\mathcal P`$ specified by prescribed counts in arbitrary disjoint blocks covering the coordinates, possibly including singletons, and $h$ further signed clauses. Use $h=0$ for counts alone. Remove repeated literals. No property of the upper domain is needed beyond (1).

**Price.** The least number of calls for (2) lies between $M$ and $`M(m+1)^{O(1)}`$. The lower bound permits arbitrary positive maps for free between calls. The upper construction, with a positive signed description of binary size $S$, uses in total

```math
 M(m+1)^{O(1)}(2^h+S+1)
 \qquad (3)
```

binary gates when $`h\le m`$. A polynomial list of separate families can be treated by summing the prices. The call upper bound alone works for any family with free positive maps. The lower bound is for a universal template. It does not limit arbitrary inspection and rewriting of a particular source.

## Why the price is at least the multiplicity

Use [the first-drop argument of BAND](https://github.com/amcnamara/research-complexity/blob/4ea374e7852e83c010466d04f5c8ce75a1f64b42/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-band/barrier.md#why-a-reversal-forces-a-shared-word) with a different pair of targets. Fix any $Y$ in (1). Use a baseline $`f_0=0`$ and for each $`Z\in\mathcal P(Y)`$ a predicate $`f_Z`$ accepting just $Z$ on the entire cube. Each is an OR of signed CNFs of length polynomial in $m$. To the positive output of any of these descriptions apply

```math
 Q_f(a,b)=
 \bigvee_i(a_i\land b_i)\space
 \lor\space
 \left(\bigwedge_i(a_i\lor b_i)\land f^{\pm}(a,b)\right),
 \qquad (4)
```

where $`f^{\pm}`$ is the signed description. Distribute the completeness guard into each term. A clash is a term of two unit clauses. This is still an OR of signed CNFs. Descriptions can be padded to the same length. The dual output is $`1-Q_f(1-b,1-a)`$. Each output separately has the same value for all targets at any given inconsistent tuple. At consistent tuples the two targets under comparison differ only on $Z$.

Compare the accepting run on $Z$ using $`f_Z`$ and the rejecting run on $Y$ using $`f_0`$. Initial signals are ordered. There must be a first call where an output drops. Its input pairs are still ordered. If the upper tuple is anything except exact $Z$, then the two targets agree on both outputs at that upper tuple. Monotonicity with the lower target also used on the upper tuple would forbid this drop. Thus the **single baseline run on** $Y$ has to query exact $Z$ for each of the $`|\mathcal P(Y)|`$ choices. This proves the lower bound with both signs available. The proof also works if the template knows $Y$ in advance and need only serve its own lower subsets. With random templates and pointwise error at most $`\epsilon\lt1/2`$, count the required hits in expectation under shared coins to get $`(1-2\epsilon)M`$.

## Two levels of additive labels

Identify words with binary vectors. Put $`a=\lceil\log_2 M\rceil`$. Use linear maps on these vectors as labels. Each label is just the sum modulo two of its fixed columns on the selected positions. These labels index wires. We supply no parity gate.

For any fixed $Y$ a uniform binary linear map to $a$ bits gives maximum load at most $`H=64(m+1)`$ on $`\mathcal P(Y)`$ with probability at least one half. For $`a\ge2`$ pad this set to $`2^a`$ distinct words, possible since $`a\le m`$. [Jaber, Kumar and Zuckerman, Theorem 1, p. 1](https://arxiv.org/pdf/2505.14061v1#page=1), [STOC 2025](https://doi.org/10.1145/3717823.3718208), bound the expected maximum load by $`16a/\log_2 a`$. Apply Markov. For smaller $a$ the claim is immediate. By independent repetition and a union bound over at most $`2^m`$ inputs, fix a list $`\mathcal L`$ of $m+1$ maps giving such a choice for every $Y$.

Set $`b=\lceil\log_2(2H^2)\rceil`$. A random binary linear map to $b$ bits is injective on any fixed set of size at most $H$ with probability at least one half. Any two distinct vectors have equal images with probability $`2^{-b}`$. A second list $`\mathcal K`$ of $`O((m+1)^2)`$ maps therefore suffices for every set of at most $H$ vectors, by a union bound on at most $`(2^m+1)^H`$ choices. Use a separate choice from this same list inside each first bin.

For a tuple $`l,i,k,j`$ of first map, first bin, second map and second bin, form the candidate family

```math
 \{Z\in\mathcal P(X):l(Z)=i,\ k(Z)=j\}.
```

Let $`T_{likj}`$ be a call guarded by nonemptiness. Each signed input wire is the OR over the candidates of its indicated truth value. On a singleton both signs are exact. Use the positive output

```math
 \bigwedge_{l\in\mathcal L}
 \bigvee_{i\in\{0,1\}^a}
 \bigwedge_{k\in\mathcal K}
 \bigvee_{j\in\{0,1\}^b} T_{likj} .
 \qquad (5)
```

A witness $Z$ for (2) works for every first map using its own bin, and there for every second map using its own subbin. All its true signed literals are supplied, so the positive output passes even under collisions. Conversely choose a good first map on the current upper input. In each bin choose a second map separating that bin. Every successful guarded call under those choices is exact, proving (2). At a lower set of size $p$ there is at most one candidate and the output is exact, or zero outside $`\mathcal P`$. Below $p$ all guards fail.

For fixed maps process coordinates in block order. The state records the count in the current block, the subset of the $h$ clauses already satisfied, and the two label values. Start from the zero state. At a coordinate one can skip or take it. Gate taking by the input bit. In both transitions update the clause flags according to the signed literals made true by that decision. Only taking adds the two fixed columns. Keep the required count at each block end and reset the counter. OR incoming alternatives. For an individual signed wire repeat suppressing the opposite choice at that coordinate. Success requires all clauses satisfied. By induction each state is exactly existence of a selected subset of the processed coordinates meeting the indicated conditions. The same run produces outputs for **all** bins. There are at most $`(m+1)2^{h+a+b}`$ states per layer, with at most two transitions per state. Include $2m+1$ runs, the two lists, all bindings and gates of (5). Since $`2^a\le 2M`$ and $`2^b=O((m+1)^2)`$, this gives (3).

## What survives beyond universal calls

There is a second, purely combinatorial scope for the lower bound. Suppose a transfer, possibly chosen after reading the source, has a list of positive tables. Each table has a positive guard and some signed output wires. At a fixed upper $Y$ require the following two conditions on one list of tables, which may depend on $Y$.

* Every $`Z\in\mathcal P(Y)`$ has an enabled table at $Z$ supplying at least the true literal of each coordinate of $Z$.
* Each table enabled at $Y$ has at most $B$ possible exact candidates below its supplied signed tuple at $Y$, counting only $`\mathcal P(Y)`$.

By positivity the list has size at least $`|\mathcal P(Y)|/B`$. In particular the guarantee of one consistent word at every enabled table takes $B=1$. This bound permits separate table choices, arbitrary sharing and arbitrary implementations of the guard. It counts distinct actual bindings. A proof that makes the sign predictions by some other mechanism needs its own accounting. This condition has to be required even of lower words that **fail** the final source. If the test only needs coverage of actual true lower words, none of those lie below a false upper and the argument no longer applies.

[Calls.lean](Calls.lean) checks the first drop, forced query, site distinctness, two-stage assembly and unique wire. [calls.py](calls.py) checks 111,150 ordered comparisons of guarded calls with both signs, including 30 drops. The positive count tables make 4,152 bindings in the test with prescribed profiles and additional signed clauses. There are 1,953 subset comparisons and 338 inputs to bindings with clashes. Four list instances lack any injective first map. The sampling and asymptotic price are hand proofs.
