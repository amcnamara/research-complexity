# Simultaneously many physical reads

Take the $N=qk$ independent address bits of [the parity family](directions.md) uniformly. For constants $`c,\nu\gt 0`$ as proved there, after fixing any at most $`\nu N`$ of these bits, **each** list still has more than $cN$ possible genuine argument fields. Different fields might require different old bits to realize them. This note counts actual **simultaneous** uses.

Fix either list. A possible field has a certificate of activity requiring at most $b=a+1$ further old bits, where $a$ bounds the number of local activation header bits. Match the header of any genuine setting. If null is allowed, preserve one bit distinguishing the name from null. Each of these positions is a constant or a fixed literal. This certifies a genuine use regardless of the remaining old bits. It need not certify the value of the name.

Expose the random old bits in

```math
              s=\left\lfloor N\min(c/2,\nu/(2b))\right\rfloor
```

stages. At each stage choose a previously untried possible field and one certificate using only the history so far to make the choice. This is possible since fewer than $cN$ fields have been tried, and at most $`bs\le\nu N`$ variables will be exposed. Reveal all the fresh certificate bits. A match guarantees this field is genuine on the final print. Overlapping certificates cause no difficulty since previously exposed bits are already fixed when choosing the next certificate.

Pad the fresh bits to $b$ by independent unused fair bits and count only one distinguished matching branch out of $`B=2^b`$. This supplementary randomness is for the proof. The final physical count $`R_D`$ in list $D$ depends only on the actual print. Let $Z$ be the number of distinguished matches. Then $`Z\le R_D`$ because only fresh fields are tried. Given any history there are exactly $B$ equally likely branches, one distinguished. Hence

```math
       \mathbb E\,2^{s-Z}=\left(\frac{2B-1}{B}\right)^s,\qquad
       \Pr\{R_D\le s/(2B)\}
          \le 2^{s/(2B)}(1-1/(2B))^s
          \le \exp\left(-\frac{(1-\ln 2)s}{2B}\right).               \qquad (5)
```

Indeed, appending a distinguished branch preserves the weight for the number of misses, and each of the other $B-1$ branches doubles it. Apply Markov's inequality on $`2^{s-Z}`$ and use $`1-x\le e^{-x}`$.

Both tail bounds use the **same uniform distribution** of old prints. A union bound, with no independence assumption on the lists, proves

```math
      \Pr\!\left\{\min(R_F,R_G)\le s/(2B)\right\}
          \le 2\exp\left(-\frac{(1-\ln 2)s}{2B}\right).              \qquad (6)
```

Thus on all but an exponentially small fraction of this synthetic family the physical counts are both $`\Omega_\delta(m\log(m+1))`$ on the same instance. The probability is over the chosen old address cube only. The projection is deterministic. It can even be different at each width. This gives no claim about a measure on all legal old prints.

[Density.lean](Density.lean) verifies the number of histories, the exact integer moment and the tail-count inequality, indexing the other branches by $k=B-1$ locally in that file. The subcube argument, certificate choice and conversion to the exponential estimate are by hand.
