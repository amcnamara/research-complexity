# Many distinct suffix tests on an easy spectrum

DECIDE · [Decision obligation](../../../../../../OBLIGATIONS.md) · arithmetic controls

Fix one sentence $`\theta`$ before choosing the machine. For positive $n$ ask whether **one** simple undirected graph of degree at most three has exactly half its singleton markings satisfying $`\theta(E,F)`$. Only equality, adjacency and the mark are used with two reusable names. Reject zero. The positive decision claim is

```math
\exists D,C,k\quad\forall n\ge0,\qquad
D(1^n)=B_\theta(n),\qquad t_D(1^n)\le C(n+1)^k .
```

Here $D$ is deterministic, without advice, graph, witness or randomness. The negative claim for this same sentence requires **every** total correct $D$ to exceed **each** polynomial at arbitrarily large sizes. Any finite initial exceptions could be absorbed in $C$. Varying the sentence with $k$ would lose the claim.

**Prediction recorded before comparison with SYNTH.** A joint computation can pay once to recover the exact length and reuse its bits. I expected exponentially many different residual functions on splitting a decoded index to coexist with polynomial unary decision. The [square control](https://github.com/amcnamara/research-complexity/blob/cfb276cfacc3a7dd84b8a1682f27081df890e7f5/programs/uniformity-logic/sprints/exact-balance/CONTROL.md#why-bounded-treewidth-cannot-supply-infinitely-many-square-witnesses) was requested in the brief. The high and low bit calculation below tests the same effect **before** decoding.

## A split of the actual size

Use the [exact image](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) with its [review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md). A one-sided blank machine can loop for any number of transitions and stop, including immediately. Its spectrum is exactly $`2cr^2`$ for integers $`r\ge1`$, with fixed $`c\ge1`$. The calculation holds for every such scale.

Put $`2c=2^v u`$ with $u$ odd. For $`h\ge3`$, split the ordinary binary size above its last $`h+v`$ bits. Form the following rows and columns.

```math
M=2^h,\qquad L=2^vM,\qquad r_i=M+1+4i,\quad 0\le i\lt M/8,
\qquad 2cr_i^2=Lq_i+s_i,\quad 0\le s_i\lt L .
```

* The high field $`q_i`$ fixes a bin with only one yes size. The previous gap is $`2c(2r_i-1)\gt L`$, and the next gap is larger.
* The low fields are distinct. Equality for $`i\ne j`$ would imply $`M\mid(r_i-r_j)(r_i+r_j)`$. The sum is two modulo four, so $`M/2`$ would divide the nonzero difference of magnitude below $`M/2`$.
* All sizes lie between $`2cM^2`$ and $`2c(3M/2)^2`$, meeting at most three binary lengths. Keep the largest group. For that common length $`b=2h+O_c(1)`$, the matrix of answers on $`Lq_i+s_j`$ is the identity of order at least $`M/24`$. All entries even have the same power of two dividing the size exactly.

A deterministic summary of the prefix alone, followed by a decoder with the suffix, therefore needs at least $`M/24`$ possible messages. Otherwise two rows coincide and their diagonal columns distinguish them. This is exponential in $b$ but costs only order $b$ **bits**. The unconstrained computation counts the input with a binary counter, tests divisibility by $`2c`$ and checks a positive integer square by binary search. The scan costs $`O(n\log(n+2))`$ even charging for every counter bit each time. The remaining arithmetic takes polynomial time in $b$. No residual table is written. The [bit-length block result](https://github.com/amcnamara/research-complexity/blob/7c3be12f10f36b3848ce2d58c0d600f0161eebf1/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-prescribed/result.md) uses different degree and vote bounds.

## An easy source with arbitrary low bits

Use the [parallel timer](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/inspection.md#prescribed-sizes) and the exact image. On the generated positive index $j$, test whether its binary numeral is $1xy$ with equal-length fields and $x=y$. Allow empty fields and retain leading zeros in each field. This uses a deterministic polynomial unary test. For a fixed sufficiently large timer degree $d$ the only possible yes sizes have the form

```math
S(j)=2c\big(2j+4+(j+2)^d\big)^2,\qquad j\ge1 .
```

On $`|x|=|y|=w`$ the matrix on these sizes is the identity of order $`2^w`$. Flipping even the final bit of a matching nonempty field changes the answer. Conversely, given $n$, check the square and recover $j$ by monotone search, rejecting absent indices. Then compare the two fields directly. The inversion needs $`O(\log(n+2))`$ trials on $`O_{c,d}(\log(n+2))`$ bits. More generally, **any** fixed easy deterministic source of time $`T(j)`$ can be run after inversion for that cost, with $`j\le n`$ on the image. This statement assumes the clock image for the source. It does not infer it for an arbitrary sentence.

These tests charge actual steps including preprocessing once, plus the work following it. No property used here forces a decider to realize all messages or produce a graph. A transfer needs a necessary cost of the uniform computation answering the one requested bit. Even an arbitrary table at one binary length $b$ has only $`2^{b-1}`$ entries. Its nonuniform storage fits the polynomial unary scale. The cost of supplying correct entries uniformly remains the issue.

## Checks

Run `python3 -B controls.py` here. The [script](controls.py) checks 314,444 raw entries and 98,298 decoded entries including the empty fields, with near misses, unused timer index zero and several scales and powers. These are arithmetic checks. The graph meaning assumes the reviewed image and the timer construction, with no claim about the physically compiled constants in these samples. The identity argument is elementary one-way distinguishability. [Chen, Müller and Yokoyama, Theorem 3.7](https://arxiv.org/pdf/2211.06121v1#page=10) compare exact halting with a uniform fixed-parameter clock. They do not impose a one-way decomposition on the inspector. Priority is open.
