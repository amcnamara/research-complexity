# Transport of an accepted name under erasure

Use the [printed family](prints.md) with $r$ slots, two groups of $t$ bits per address, and the exact answer set in (1). Fix the colour data $x$ arbitrarily and give it away. Grant any fixed functions of $x$ as well. The positions, signs and names of any additional matching edges may be chosen afresh on each print.

## Local tests with a shared summary

Take any finite name set. At each name run a deterministic test that rejects or accepts and specifies a digit word $v$. The rules may differ across names. On **every** print require at least one and at most $R$ accepting names, all reporting members of $U(z)$. Here $R\ge1$ is an integer. The set of successful names need not be the same on nearby inputs and there is no cost for guessing a name. The following resources can be used together.

* A single shared summary with at most $A\ge1$ values, depending arbitrarily on the full print. It may use complete separators and raw helper code. For $b$ shared bits take $A=2^b$. This bounds only the information passed to the tests. Any physical circuit making the summary pays separately for its gates.
* At most $d$ individual printed bits per test, including input-dependent setup and decoding beyond the summary. At most $h$ product membership questions per test. By (1) these include arbitrary role tests on the actual printed graph. A role test costs one such question even though its direct implementation could read the whole print.
* Any number of witnessed Boolean questions. A question can specify an arbitrary Boolean function of a genuine compiled answer, or of a finite tuple of such answers from the same print. The reply is any attained bit. The function may use the name, summary, public data and earlier observations. Any further dependence on the print in forming the function is charged. A different answer word may witness each bit. Repetition may be required to be consistent.

Tests can adaptively interleave the resources. They must succeed for every legal mixed completion. The physical implementation and weaker requirements for a restricted stock of questions are discussed below.

**Claim.** Put $k=\lceil\log_{3/2}(8R)\rceil$. Necessarily

```math
r\ \le\ 12 A k\,(1+h+d/t).
\qquad (2)
```

In particular with a bounded summary and bounded role queries this requires $\Omega(N/\log(R+1))$ printed probes per candidate in the worst case, when $R$ is at most polynomial in $r$. With $R$ logarithmic in width the loss in this estimate is of order $\log\log m$.

## Common answers

Fix $x$. By (1) any two answer sets intersect even as **whole compiled strings**. The tuple sets also intersect by repeating a shared word. For a fixed Boolean question their nonempty images in $`\{0,1\}`$ therefore share a bit across all prints with this $x$. Otherwise two of the images would be opposite singletons. Use one such reply for each function, preferring zero on a tie. This works for the entire family before any test is run, including after any adaptive history. The reply to the first-bit test is the true parity of $x$. This use of [pairwise intersection](../bit-selection/observations.md) requires no direction-consistent or jointly selected sequence of replies.

A purely semantic lower bound may use the common rule even for an unbounded family of questions. A polynomial implementation for every succinct function is **not** presumed. For instance if only polynomially many functions are in the agreed stock for a fixed $x$, all the common bits can be hardwired for that $x$. See [the printed interpretation](gates.md#which-separator-calls-this-rules-out) for a patch on a single full separator. The physical bound on ordinary mate circuits needs no question restriction.

## A random increasing chain

Assume $r\ge4Ak$, since otherwise (2) is immediate. Take $L=2A$ levels numbered $0$ through $L-1$. At the initial level draw the slots independently and uniformly among the three nonstars. In each slot, conditional on its state, draw a uniform address with the two required parities. At every step choose a uniform $k$-subset of the remaining nonstars and replace their states by stars. In each selected group whose parity must change, flip **one uniformly random bit**. Make these choices independently.

At any level the erased set is a uniform subset of the required size. Given that set the remaining states are independent uniform nonstars. The addresses are uniform within their state classes. More precisely, conditional on an entire later print and the two erased index sets at levels $i\lt j$, the $k(j-i)$ newly erased slots had independent uniform nonstar states at level $i$. For a fixed old parity, each prescribed bit flip bijects one parity class with the next, and no flip gives identity. Mixing these bijections leaves the same uniform target distribution regardless of the old state. The erasure order is independent of all data. Thus the assertion holds even with the later **raw addresses** visible. For every word chosen from just the later print,

```math
\Pr[v\in U(z^{(i)})\mid X^{(j)}]\le (2/3)^{k(j-i)}.
\qquad (3)
```

Here $X^{(j)}$ denotes the full later print. On each newly erased slot the old digit must be free. The estimate applies separately to each later accepted word, since the later tests including the summary use only the later print and the fixed completion.

## Replaying a certificate

At level $i$ fix one accepting name, for example the first in a fixed order. This choice is for the proof. Conditional on that print, examine the actual transcript. Each addressed bit changes somewhere later with probability at most $2Lk/(rt)$. Indeed at least $r/2$ nonstars remain, at most $Lk$ further slots can be selected, and a particular bit is flipped with probability at most $1/t$ when selected. Repeated occurrences need only be counted once. A positive product membership reply stays positive. For a negative reply, fix one offending digit. The reply stays negative unless its slot is erased, of probability at most $2Lk/r$.

Call the transcript disturbed if any of these observations changes at **any** later level. It has conditional disturbance probability at most

```math
\frac{2Lk}{r}\left(h+\frac d t\right).
```

No test is conditioned on the future summary. If the summary is equal at $i$ and some $j\gt i$ and there was no disturbance, all observations replay at $j$ by induction, including the same label functions and common replies. The same name accepts there and reports a word legal at $i$. For each $j$ the latter event, permitting **any** accepting name at $j$, has probability at most $R(2/3)^{k(j-i)}$ by (3). We can discard the equal-summary condition in that upper bound.

Sum over $j\gt i$. The probability that the summary at $i$ occurs again is at most

```math
\frac{2Lk}{r}(h+d/t)
+\frac{R(2/3)^k}{1-(2/3)^k}
\ \le\ \frac{4Ak}{r}(h+d/t)+\frac17 .
```

On every chain at most $A$ levels are last occurrences of their summaries. At least half the levels therefore have a later repeat. Averaging gives $r\le (56/5)Ak(h+d/t)$ in this case, which proves (2). This argument allows the summary to encode the level, a branch choice or arbitrary global information. It never assigns the same summary to two inputs in advance.

## Permanent access to selected bits

Suppose a **fixed** set of raw positions is readable without limit and all other address dependence must pass through the summary, membership or common replies. Let $u$ count slots having at least one unread bit in each of their two groups. Fix all other slots to stars. Fix all but one unread bit per group of the $u$ slots, keeping the entire readable part constant. The two remaining bits can realize all four states. Apply the proof of (2) to these slots alone, with $d=0$. The unused digits always remain free. Thus

```math
u\le 12Ak(1+h).
\qquad (4)
```

Consequently at least $t(r-12Ak(1+h))$ distinct address bits must be readable. In charging a print, count each repeated literal as one underlying bit. This version avoids the factor $\log(R+1)$ in the leading support bound. It also explains why the fixed and adaptive lower bounds can differ.
