# Count successful messages on actual failures

**PRIOR · compare · candidate.** On [the common failure law](failures.md), let one check reject a fraction $`\beta\gt0`$ of the required negatives and pass every required positive. It may pass any other negatives. Give it its own balanced partition of the **raw ports**, splitting paired ports as it likes. Both parties can use all private information. Put $`d=hm/3-\log_2(r+1)`$ as there. The check contains a square of order

```math
 N\ge\beta 2^d
```

on which its decision is precisely inequality. All entries tested are at weight $a$ inside $Z$. The diagonal is chosen out of its actual failures and **every off-diagonal entry is a required positive**.

## Choosing the square

Among the rejected negative points fix a largest class with the same side weight. For every crossing edge put into $S$ the endpoint on the side opposite to the edge's zero permission. Then $`|S|\ge hm/3`$. Choose one rejected point for each distinct restriction to $S$ that occurs in this weight class. There are at least $`\beta 2^m/((r+1)2^{m-|S|})`$ choices.

Take the left and right parts of these chosen words as rows and columns. Every diagonal is rejected. To see that **one** oriented cross of any distinct two is positive, consider its live permissions. If a split pair has different bits in the two words, it contributes either a double or a blank. A blank forces a double elsewhere by weight. Otherwise every bit is read from the side of its designation. On an edge witnessing a difference on $S$ the mixed parity fails. Thus either way the cross is positive. It follows in particular that the row and column inputs have no repetitions.

## Deterministic and multiple successful histories

A deterministic protocol can send arbitrary bits conditioned on local data and the previous transcript. Include a local output in the record when necessary. Each complete record determines a rectangle, since consistency of each sent bit constrains just the sender's input after fixing earlier bits. A physical gate partition gives such a protocol by transmitting each distinct crossing producer, including direct raw bypasses, once in topological order. The two sides' internal computations and any use of false literals are unrestricted in the lower argument.

Let $s$ be the number of **distinct successful records on required positives**. Their rectangles partition the accepted entries of the square. The real matrix with all ones off the diagonal and zeros on it has rank $N$ for $`N\ge2`$. Indeed it acts by $`N-1`$ on constants and by $-1$ on the zero-sum space. Each rectangle contributes rank at most one, hence $`s\ge N`$. The same bound on successful records applies even if there is no length bound at all on the rejecting records. It concerns support size. It is not a uniform-distribution Shannon bound.

More generally suppose there are $s$ accepting rectangle certificates on this partition. Overlap is allowed and the number of covering certificates on a required positive takes at most $b$ distinct nonzero values. Impose no multiplicity condition on the negative inputs that the check happens to accept. For $`N\ge2`$ one has

```math
 \beta 2^d\le N\le \sum_{i=0}^{\min(b,s)}\binom{s}{i}.              \qquad (1)
```

Let $C$ be the sum of certificate indicators on the square. It vanishes on the diagonal. Multiply the functions $`1-C/u`$ for the distinct multiplicities $u$ on the off-diagonal. The result is the identity matrix pointwise. Expanding in the original indicators, remove repeated factors using their Boolean values. Each product of at most $b$ different indicators is itself a rectangle at this fixed partition. Real rank gives (1). For $N=1$ the upper inequality is automatic.

For a polynomial number of checks, one must reject at least an inverse-polynomial fraction if the conjunction is correct. Thus for that check either deterministic successful support is exponential in $m$, or in the certificate model $`b\log_2(1+s)=\Omega(m)`$. Each check can use a different partition. This identifies **one** large successful support even for checks chosen to divide the failures. For a covering family with every $s$ polynomial one needs $`\Omega(m/\ell)`$ multiplicity levels somewhere. No operation in (1) bounds the number of certificates produced by an arbitrary physical circuit.

The rank argument depends on a common partition **within** each check. A moving partition at each certificate does not preserve rank one. An OR of checks for a double or a violated parity can already recognize the positives on the equal-weight experiment. The intersection question requires stronger tests in that model.
