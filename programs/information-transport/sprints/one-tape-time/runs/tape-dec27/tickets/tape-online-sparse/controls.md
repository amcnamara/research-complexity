# Which hypotheses matter?

ONLINE · Structural controls · [Tradeoff and halting](joint.md) · [Layout audit](controls.py)

## Ordinary equality is outside the count hypothesis

For ordinary equality at even length $`m=2b`$ the two answer sizes are $`2^b`$ and $`2^{2b}-2^b`$. Neither obeys (6) at large lengths. On the half split a safe rectangle for YES contains at most one diagonal entry, so even fractional cover weight is at least $`2^b`$. In contrast the factorization norm is one for YES and at most two for NO on every split. The [previous unambiguous machine](../tape-online-guess/certificate.md#ordinary-comparison-in-the-given-order) at `f50a5b3efe207bb8e304dc8f2460ec6939804338` writes one ordered list of literal data copies, guesses the corresponding copies on the request sweeps, and tests a single equality. Every path costs $`n(\log(n+2))^{O(1)}`$. Thus the deterministic factorization argument would fail here. A small indicator factorization need not give a small monochromatic cover.

## A family attaining the two exponents together

Here are two **different** sparse families, each for a fixed rational $`0\lt\nu\lt1`$. In both families the rare reply is YES. At sufficiently large powers $`m=2^j`$, put $`b=2^{\lfloor\nu j\rfloor-1}`$. The format is

```math
1^j\,0\,u\,v\,0^{m-j-1-2b},\qquad |u|=|v|=b .
\qquad (14)
```

Require integral $b$ and $`2b+j+1\le m`$, which hold eventually. Reject all unused lengths and malformed words. In the equality family answer YES exactly on formatted $`u=v`$. In the inequality family answer YES exactly on formatted $`u\ne v`$. With $`q=2^b`$ their respective positive counts are $q$ and $`q(q-1)`$, both at most $`2^{m^\nu}`$. The predicates are fixed over all lengths. Neither family is the actual circuit predicate.

For any fixed rational $`0\lt\beta\le1`$ set

```math
h=\lceil\log n\rceil,\quad N=2^h,\quad
j=\lceil\beta h/\nu\rceil,\quad m=2^j .
```

Then $`m=\Theta(n^{\beta/\nu})`$, $`b=\Theta(n^\beta)`$, and $b$ divides $N$, since $`\nu j\lt h+1`$. Finitely many small lengths can be decided in fixed control. For $`\beta\le\nu`$ both families support an all-branch halting, unambiguous machine with

```math
D=O(n^{2-\beta}\,\mathrm{polylog}(n)),\qquad
L=\Theta(n^{1-\beta+\beta/\nu}\log n)
\qquad (15)
```

on the unique consistent path, and these upper bounds on every path. For $`\beta\gt\nu`$ the equality family attains (15) on the unique consistent finite path if infinite branches are permitted. In both regimes the machine has exactly one accepting path on positives and none on negatives. These exponents meet the joint bound (7) up to powers of logs since

```math
(1-\beta)(1-\nu)+(1-\beta+\beta/\nu)\nu=1 .
```

### Joint schedule

Use the [paid sweep implementation](../tape-online-price/sweeps.md#exact-schedule-on-one-physical-head) at `3fc7cee8ebf2699d30c5900f57aa85710a4cfa03`. Copy the unknown-length input to one work cell per pair, maintaining a moving binary counter and pausing for each update. At the permanent marker determine $n$ and compute the displayed integer parameters from it. Zero-extend both tracks through position $`2N-1`$. All tracks are a product alphabet of this one work tape. A constant number of $`O(h+1)`$-bit counters suffices. Shift their delimited area one cell at a time with the marked scan position, copying from far to near and returning to the mark. Each local comparison, increment, shift or endpoint calculation takes $`\mathrm{poly}(h+1)`$ physical steps. All sweeps return by actual head movement. No growing information resides in a control state.

For every lag $`l=2^e`$, $`0\le e\lt h`$, and every base $`a=0,b,2b,\ldots,N-b`$, issue one query.

1. Write the fixed header, then make a full sweep to write $`u=x_{[a,a+b)}`$ in order. Return.
2. On a second full sweep, at each request position $`a+l+r`$, $`0\le r\lt b`$, choose one bit $`v_r`$, append it and XOR $`v_r z_{a+l+r}`$ into a running bit. Return. The interval fits because $`a+b+l\le2N`$.
3. For $`\beta\le\nu`$ one has $`m\le N`$. Use a counted sweep to append exactly the remaining zeros and submit. Require YES for the equality family or NO for the inequality family. Reject immediately on a failed check. **No choice can change the header, segment boundaries or padding**. In particular malformed rejections cannot masquerade as a successful inequality-family check.
4. For $`\beta\gt\nu`$ use only the equality family. Keep the work head still while repeatedly choosing between appending one zero and submitting. Require YES. The first zero of the header forces exactly $j$ leading ones, hence exactly the intended length. Too few or too many zero appends fail. Using the common NO answer here with this free padding would be unsound. Choosing to append forever is possible.
5. After all checks accept just when the accumulated bit is one. Each passed query forces $`u=v`$. Each genuine lag edge occurs once, by the unique base for its source. All extra summands have a padded zero. There is exactly one way to make all checks pass, also when the final parity is zero.

There are $`hN/b`$ queries on a consistent path, each with two full data sweeps, returns and $m$ submitted bits. Motion per query is $`O(N\,\mathrm{poly}(h+1))`$, also when the longer padding is guessed using only stays. This proves (15). The total elapsed time is bounded by the sum of the sweep bound and $`O(L+1)`$ on consistent paths and on every branch in the halting case, including choices, appends and submissions.

## Can the common answer do all the work?

At $`\beta=\nu`$ both $D$ and $L$ are at most $`n^{2-\nu}\,\mathrm{polylog}(n)`$. On the inequality family **all** replies on an accepting path are NO. The overwhelmingly numerous malformed words have an easy local violation. For any split the failure of the fixed header or tail is the union of at most two products, one for failure on each side. But on the split between payloads, fix the header and tail correctly. The remaining NO matrix is the $`q\times q`$ identity. Any safe rectangle hits at most one diagonal entry. The fractional cover weight is at least $`q=\Theta(\sqrt{K_m})`$. This matches the [general common-reply estimate](replay.md#sparse-and-common-replies) up to a constant factor in weight. Treating the whole answer as cheap because most of it is untouched would lose the formatted diagonal.

The equality family gives the opposite test. Here every common reply has a bad header, a bad tail or two unequal corresponding bits. The list of violations has size $`O(m)`$ on **any** split, since one can specify a mismatched pair and its two values. For polynomial submitted lengths, if all named calls receive this common answer, (8) forces $`D=\Omega(n^2/\ell^{3/2})`$ except on the stated exceptional mass. Indeed $`J=O(A\ell)`$ on those paths, and larger movement already suffices. More generally any one polarity with polynomial-size safe covers on every split has this obstruction on paths confined to that polarity. There is no presumption that a NO reply always carries a short local reason.

The [earlier price construction](../tape-online-price/result.md#exact-comparison) at the same sweep revision gives a **deterministic** upper comparison at the balanced exponent. Its count example uses the inner product on two formatted payloads. Its second family preserves selected genuine circuit statistics while changing some joint answers. The examples here use private guesses and test what can be done with just one answer polarity. None supplies an upper bound with the genuine oracle.

## An infinite branch changes the movement conclusion

Here is a separate count example for the small-motion endpoint [(12)](joint.md#two-meanings-of-halting). It uses the logarithm in (6). Fix rational $`0\lt\nu\lt1`$. Encode the input in order by $`1x_i z_i`$ per pair followed by one zero. This is a prefix-free code of length $`3n+1`$. Let $`m_n=2^j`$ be the least power of two with $`j\ge1`$ such that

```math
m_n\ge 3n+1,\qquad j m_n^\nu\ge 3n+1 .
```

These comparisons are effective by clearing fixed rational powers. At length $`m_n`$ accept precisely these codes of positives padded with zeros to that length, taking the union over coincident lengths. Reject everything else. If $a$ is the largest input size sharing length $m$, there are at most $`\sum_{i=0}^a 4^i\le2^{3a+1}\le2^{m^\nu\log m}`$ such words. The first inequality on length is eventually automatic at the threshold of the second. Indeed a power of two between $`(c n/\ell)^{1/\nu}`$ and twice that value for sufficiently large fixed $c$ has logarithm $`\Theta(\ell)`$ and meets both constraints. Conversely that upper bound gives $`\log m_n=O(\ell)`$ in the second constraint. Thus $`m_n=\Theta((n/\ell)^{1/\nu})`$.

Write the code from the pausable input using finite control, **never moving the work head**. After the terminator, choose at every step between appending zero and submitting. Accept on YES. No padding can change the encoded input or its length in pairs, and the oracle accepts its code at just the prescribed size if it is positive. Every positive therefore has a unique accepting path with $`D=0`$ and $`L=m_n`$. This is a cardinality counterexample to a movement-only assertion permitting infinite branches. The predicate directly encodes the target on padded inputs. It does not implement a circuit catalogue.

## Finite checks

Run `python3 -B controls.py` in this directory. The [audit](controls.py) checks the following facts.

* A single representative on three distinct splits preserves the three specified answer bits with chosen orientations. The four-bit example covers 320 groups and 28,440 ordered triples of donor pairs by product counting, including 9,815 all-common ones. Forgetting the orientation fails.
* The restricted matrices check 1,364 payload pairs and the length headers distinguish 121 ordered exponent pairs. The 2,702 layouts cover 543,238 blocks, 2,307,262 genuine lag terms and 1,415,698 zero lanes. Short and long padding regimes are separate.
* At $`\nu=1/2`$, restricting to even exponents for integer arithmetic, the cardinality check covers the first 4,096 input sizes. There are 116,281 prefix comparisons including terminal zeros.

The checks concern finite incidences, widths and counts. They do not simulate a general control or prove the asymptotic sweep and halting arguments.
