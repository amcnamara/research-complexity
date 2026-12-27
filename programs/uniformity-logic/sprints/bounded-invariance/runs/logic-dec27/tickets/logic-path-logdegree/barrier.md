# A limit on relativizing the clock comparison

There is a recursive membership oracle $A$ with $`S^A`$ true and $`X^A`$ false, for [the two time assertions](clocks.md). There is also a recursive membership oracle $B$ with $`S^B`$ false. Thus a proof of $S$ for all oracles or a transfer $`S\Rightarrow X`$ for all oracles in this model is impossible. This is a statement about the **clock problems**. The ordinary graph sentences and the original order-inspection problem have no oracle predicates. The result gives no separation or independence assertion for those problems.

The construction adapts the [raw columns and decreasing query lengths](../logic-oracle-joint/joint.md) at `6d00ff68bae78acc60c657146274d000c805b2f4`. That result separates tests with different space requirements and also treats exact acceptance. Here the machine, unrestricted acceptance condition and oracle interface are the same in both comparisons. Only the allowed time of the deterministic inspector changes.

## A recursive oracle between the two time bounds

The source is a blank nondeterministic oracle machine. The deterministic inspector receives that description and a positive unary deadline $n$. Both machines may write at most one oracle bit per step, starting with an empty query tape. Submission costs a step and resets the tape. Each uses the same yes-no membership oracle. Consequently $t$ steps allow queries of length at most $t$.

Reserve words beginning with zero for raw binary data. All other nonempty yes answers must use exactly the format

```math
 1\,\mathrm{enc}(P)\,\mathrm{enc}(t)\,0^{W(t)},\qquad
 W(t)=2^{\ell(t)^2},\quad \ell(t)=\lceil\log_2(t+1)\rceil,\quad t\ge1 .
```

Encode a binary string $z$ as $`1^{|z|}0z`$ with a canonical machine encoding and ordinary positive binary for numbers. Reject malformed addresses and the empty query. This address gives the bit for acceptance by $t$ of $P$ using the very same oracle. It is well founded since $`W(t)\gt t`$. Given a recursive raw table, the whole oracle is recursive by finite computation trees and induction on query length. Every reply on a word of length at most $l$ depends only on raw words of length at most $l$. More sharply, a formatted reply at parameter $t$ depends only on raw words of length at most $t$. This includes adaptive nested queries.

One deterministic inspector prints this address and reads its answer. Its time is bounded by a polynomial in $`|P|+t+W(t)`$, which meets $`S^A`$ for every fixed description. The exponent of the padding grows, so this argument gives no polynomial bound in $t$.

**Choice of raw data.** Enumerate all deterministic candidate inspectors $`J_i`$ without clocks, for $`i\ge0`$. Machine $`P_i`$ writes $`0\,1^i0`$ and guesses an arbitrary nonempty suffix, deciding when to stop. Submit the resulting word and accept only on a yes. A length $l$ can be tested within $`l+2`$ steps. Distinct columns are disjoint. Visit every pair $`(i,d)`$ with integer $`d\ge1`$ in a computable enumeration, skipping settled indices.

Let $R$ be the largest frozen raw length, initially zero. Choose $`r=2^j\gt R`$ sufficiently large, set $`n=2r`$ and $`T=n^d`$, and require

```math
 r+2\le n,\qquad 2^{r-i-2}\gt T,\qquad W(r)\gt T .
```

This is possible since $`\log_2 T=d(j+1)`$ while $`\log_2 W(r)=(j+1)^2`$. Simulate $`J_i`$ on $`(P_i,1^n)`$ for $T$ steps with all unfrozen raw bits temporarily zero. This finite simulation uses the decreasing-length definition above, with no efficiency requirement on the construction. Previously unset raw bits through $T$ will be frozen as zero with at most one exception.

* If the inspector reports acceptance, leave all those bits zero. Its column had no earlier positive raw bit since $i$ was unsettled. The source therefore fails to accept by $n$. Settle $i$.
* If it reports nonacceptance, activate one word of its column at length $r$ that was not a direct query. At most $T$ direct reads occurred and there are $`2^{r-i-2}`$ possible suffixes. The source accepts by $n$. No formatted query in the simulation can see this change. Its length is at most $`T\lt W(r)`$, so its time parameter is less than $r$, and even nested dependencies stay below $r$. The deterministic transcript therefore remains unchanged. Settle $i$.
* On timeout freeze with no exception and leave $i$ unsettled. A halt without a valid answer can be treated as an incorrect decision.

Increase $R$ to $T$. Later stages cannot change the transcript or the source decision since raw data are frozen through all its possible dependencies. The construction is effective and reaches unbounded lengths even if every index settles on its first visit. A raw bit is decided by running until its length is frozen.

Every correct inspector remains unsettled, hence times out at arbitrarily large exponents $d$ on the **same** fixed machine $`P_i`$. Its inputs grow with $d$, so no polynomial, with any fixed leading constant, suffices. This proves failure of $`X^A`$.

## Failure of the weaker clock bound at another oracle

Omit all formatted yes answers. Use the very same column trials with $`n=2r`$ but budgets $`T=2^{\lfloor n/4\rfloor}`$. Choose $r$ sufficiently large that $`T\ge n`$ and $`r-i-2\gt\lfloor n/4\rfloor`$. Freshness at each direct read is all that is needed. Repeat every unsettled index infinitely often. The same transcript argument gives timeouts at these budgets on one fixed machine per correct inspector. Even the guarantee of $`S^B`$ at $`\varepsilon=1/2`$ would eventually be faster.

[times.py](times.py) checks 5,200 first-oracle length and column budgets and 65 second-oracle budgets. It also tests 26,887 rounded clock cases including 6,895 overshoots corrected by the scan. The oracle construction and induction on transcripts are hand proofs.

```sh
python3 -B programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-path-logdegree/times.py
```
