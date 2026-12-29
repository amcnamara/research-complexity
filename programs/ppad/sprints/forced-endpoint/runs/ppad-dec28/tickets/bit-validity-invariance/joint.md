# Two shared outputs with exact prefix and total thresholds

The cost of adding the **first** common control to two outputs can matter. Once one such bit is present, extending it to a long common conjunction costs exactly one gate per added literal. This gives a different transfer from [the scalar construction](sparse.md). The predicate can reuse any signal in the verification circuit. Both size thresholds can be binding. No conjecture about deleting an extra joint gate is needed.

## A comparison on two explicit lists

On $`1^d`$ guess a row $y$ of fixed polynomial length. A polynomial-time printer can reject or supply

* two explicit lists of $a$-bit words, $`\varnothing\ne U\subseteq Z\subsetneq\{0,1\}^a`$,
* a bit $c$, with $c=1$ if $U=Z$, and
* unary budgets $k,s$ where $`s=2^\lambda-1`$ for some integer $`\lambda\ge0`$.

Use arbitrary binary tables, raw inputs and constants with free fanout. Require one DAG on $`(p,x)\in\{0,1\}\times\{0,1\}^a`$ with two output references

```math
A(p,x)=1-p\,\mathbf 1_Z(x),\qquad B(p,x)=c\oplus p\,\mathbf 1_U(x) .\qquad (8)
```

The first output must be available after $k$ gates, both after $k+s$. Earlier wires remain available and slots may be unused. Call a row successful just when the printer succeeds and such a DAG exists. Take the language asserting **some** successful row. With $s=0$ this is a single threshold on the joint cost. There are no graph inputs to this comparison.

**Theorem.** Any disjoint pair of these tally languages occurs as the failure languages of two fixed validity-invariant polynomial-time tests after a common increasing polynomial padding. The tests handle every eligible print, including mixed inputs. They may inspect syntax. Neither that syntax nor the labelled maps need agree across two descriptions of the same functions. The verification wire is required to be genuine.

The scalar comparison (1) is included. Set $U=Z$, $c=1$, $s=0$ and increase the scalar budget by one. Computing (8) takes one more gate, and fixing $p=1$ in the first output saves one by [the fixed-port count](sparse.md#restricting-the-inputs-of-an-unknown-circuit) when the data indicator depends on at least two bits. The second reference can equal the first.

## Common length with a variable suffix

Take an increasing polynomial $P=P(d)$ bounding $d+2$, both row lengths, $a,k,s$ and $`t=|Z|`$ on successful prints of both printers. Here $P$ denotes a numeric bound only. Take $W$ the least **odd** integer at least 33 with $`T=2^W\ge(64P)^6`$. In the [exact layout](sparse.md#model) start with

```math
n_0=q_0=3T/8+d,\qquad M=h(d)=N(n_0,q_0,0),\qquad\space
D=(M+2)^3,\qquad r=\lceil\log_2(D+1)\rceil .
```

Here $q$ will denote the total number of gates. The padding $h$ is increasing, polynomially bounded and polynomial-time computable on unary inputs. As before $`T\le M\le 8TW`$, $`3W\le r\le5W`$, and $`h(d)\gt d`$.

For a printed row choose $`0\le f\le2W+1`$ by

```math
\delta=k+s-a-1-f,\qquad (W+2)\delta+\lambda\equiv 0\pmod{2W+2}.
```

The multiplier $W+2$ is coprime to $2W+2$. Set

```math
\Delta=-\frac{(W+2)\delta+\lambda}{2W+2},\qquad\space
n=n_0+\Delta,\qquad q=q_0+\Delta+\delta,\qquad g=q-s .
```

Thus $`q-n=\delta`$. Each of $n,q,g$ is within $`6P+4W+6`$ of $3T/8$, hence within $T/64$. The address width stays $W$, and the headers for $n,q,g$ agree with the original header for $`n_0`$. The new suffix header grows by $`2\lambda`$. The length change is

```math
2\big((W+2)(\Delta+\delta)+W\Delta+\lambda\big)=0 .
```

At this $M,n$ **every** print has prefix count at most $g$ and total count at most $q$. If the total increased, one count would be at least $q/2$, with header at least $`H(g)-2`$. The other header costs at least three. The combined saving is at most $`2+2\lambda\lt4+2W`$, less than a single gate record. Address widths cannot decrease. For a prefix above $g$ but total at most $q$, the prefix header would be unchanged and the suffix would be strictly below $s$. This is impossible for $s=0$, and otherwise strictly shortens the suffix header. All other charges are nonincreasing. This proves both ceilings even when an implementation changes the split.

## Where to put the row

A test does not know the printed row when it begins. Use $r$ copy bits, followed by $`b=n-a-r`$ padding bits, followed by the $a$ data bits. The padding begins with two bits set to one and zero respectively in the intended invalid words. Next encode the guessed row by repeating each bit exactly $l$ times. Complete the padding with zeros and call this word $`h_*`$. The positions of all repetitions are determined from $d$ and the side alone. Take

```math
L=\lceil\log_2 D\rceil,\qquad l=1+L+\big(10(2P+1+L)+2\big)(L+1) .
```

There is room. Indeed $`Pl\le500P(P+W)W\le T/64`$ by $`P\le T^{1/6}/64`$, $`W\le T^{1/4}`$ and $`T\ge2^{33}`$. At the intended width every verifier has at most $`q\le n+2P`$ gates. Apply [the local-fibre decoder](decoding.md) to the zero fibre of the actual verification wire. If it contains even one word with the repetitions, the row is uniquely recovered. An implementation with more than $n+2P$ prefix gates can skip this branch. At the intended widths the ceilings show that this skip never occurs.

## Copy construction

Take $J$ equal to $`2^f`$ times the largest odd integer at most $`D/(t2^f)`$. We again have

```math
tJ\le D\lt(t+1)J,\qquad 1\le J\lt 2^r .
```

Indeed $`2^{f+1}t(t+1)\le 4T^2P(P+1)\lt T^3\le D`$. With $e$ the copy address and $z$ the padding, put

```math
p_*=[e\lt J]\land[z=h_*],\qquad m=b+r-f .
```

The signal $`p_*`$ uses $m-1$ gates by the [odd-threshold comparison](sparse.md#repetitions-at-the-invalid-name-bound). The $f$ low bits are unused. Substitute this signal for $p$ in (8). Exactly the following slots are available,

```math
g=k+m-1,\qquad q=k+s+m-1.\qquad (9)
```

Thus a successful row gives a fitting pair $R,C$ with no cost to gate the predicate separately. Use the two fixed padding coordinates for the [free map construction](sparse.md#realizing-a-validity-function-at-no-additional-gate-cost). Fill unused slots. The names $`(e,h_*,x)`$ for $`e\lt J`$ and $`x\in Z`$ are precisely the invalid names, and the predicate there is $`c\oplus\mathbf 1_U(x)`$. Elsewhere it is $c$.

## The special branch and its invariance

On a matching length, attempt the recovery above, using the side's row length. Require a consistent repetition, a successful print and equality of the computed and actual name widths. Require all the stated observations of $R,C$ on the entire intended invalid list. Require $`R(0)=1`$ and $`C(0)=c`$. Also check the following.

* Take any fixed listed $x$ in copy zero and require validity after individually flipping each padding bit.
* Require the high copy bits to be essential by the same boundary probes on $R$ as in [the scalar transfer](sparse.md#repetitions-at-the-invalid-name-bound), with that $x$ in place of the translated zero.
* For each $`e\lt J`$ use one $`x_+\in U`$ and one $`x_-\notin Z`$. At $`(e,h_*,x_-)`$ and at $`(e,h_*,x_+)`$ with the first padding bit flipped, require validity and predicate $c$. In the former word keep all padding bits unchanged. The first missing data word can be found among the first $t+1$.

If all checks pass, predict $1-c$. Otherwise use the [first-valid fallback](sparse.md#the-two-tests). This rules out misses on constant predicates and keeps a deterministic polynomial clock. Both the number and the width of the probes are polynomial in $M$. One scans $d$ just as before. Bounds, syntax and the range of every reference are checked before use.

Suppose one eligible description takes the special branch. Its nonempty intended invalid list exhibits a word with the repeated row. All equivalent descriptions at this $M,n$ have that word and satisfy the ceilings. Each recovers the identical row, and all remaining checks use identical values. This proves invariance also for inputs with extra invalid names, arbitrary additional discrepancies of the predicate and arbitrary changes to both graphs. If no implementation takes that branch, the fallback is already invariant.

## Reverse charge

At a miss, all valid names have bit $c$. At some $`e\lt J`$ the **whole** slice at that address, including all choices of padding, has just the $t$ intended invalid names. Otherwise $`(t+1)J\gt D`$ names would be invalid. Fix that copy, and fix all padding **except the first bit** to the intended values. The first bit plays the role of $p$. The resulting pair of functions is exactly (8).

Every one of the $b-1$ fixed padding bits and the $r-f$ high copy bits was essential for $R$ by the probes. Both restricted outputs depend on at least two bits each, since both lists are nonempty and proper. The [fixed-port argument](sparse.md#restricting-the-inputs-of-an-unknown-circuit) removes at least $m-1$ gates from the verification cone in the prefix. Bypass these same gates throughout the joint computation, adjusting all tables for constants and polarities. A negation needed at a designated output can be absorbed at its last remaining gate with corresponding changes in later uses. If both outputs reduce to the same gate, the required polarities agree since $U=Z$ requires $c=1$. Thus no extra gate is needed at a designated reference. Reorder remaining gates by putting the ancestors of the verification output first. By the ceilings and (9) this gives (8) within both thresholds.

This proves necessity. Conversely the positive construction passes every probe and misses at its prescribed row. Thus, for each coordinate $i$, failure occurs exactly on $`1^{h(d)}`$ for which the side language contains $`1^d`$. No special inputs are excluded from the domain. Disjointness gives the menu promise.

## A variant with an invariant test of the restricted circuit

Allow an additional fixed polynomial-time condition on the guessed row and the actual circuit of (8). Require $`U\subsetneq Z`$ here. The condition must give the same answer on every pair of circuits at the prescribed capacities computing the same two total functions, at least when both outputs depend on at least two bits and the outputs are neither equal nor complementary. This promise on the condition applies even to functions other than the target pair (8).

The same transfer holds. For **every** $`e\lt J`$ restrict as in the reverse charge and construct an actual pair within the budgets, adding dead gates as needed. The probes force both outputs to have at least two essential inputs on every such slice. Each changes under the first padding flip at $`x_+`$ and varies also as the data move to $`x_-`$. They agree at some point and disagree at another, by the prescribed values on $U$ and $`Z\setminus U`$. Therefore the restriction and polarity argument applies even on a dirty copy. Require the extra condition to pass at every copy before predicting $1-c$. All its replies are invariant by hypothesis, including on mixed requests. At a miss one copy yields exactly (8). For a positive construction every copy yields (8) and hence passes.

There is no claim that the test can identify a clean copy from its circuit. An extra condition invariant only at the target pair could give inconsistent answers on other copies. This is why the promise in this variant extends to those functions as well.
