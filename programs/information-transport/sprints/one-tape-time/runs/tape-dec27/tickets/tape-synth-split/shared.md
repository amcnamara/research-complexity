# Which actual joins can be kept fixed?

SYNTH · Strengthening of the [switch argument](split.md) at `4c6461f711cbfba32c0c569660e43146856f762e`

The high-price example $`A_*`$ can be required to preserve the **exact true answer** wherever even one cofactor on any address bit is cheap. In particular it can preserve every YES witnessed by a circuit with limited gate sharing between restrictions. This localizes the failure of a test for cheap joins.

## Preserved layers

Use $`T=\lfloor s/\sqrt{\log s}\rfloor`$ as before, and put $`r=\lfloor T/2\rfloor`$. Use $`c(F)`$ for the size of the entire word as an $m$-input function. In addition to the guarantees on $`A_*`$, one can require

```math
Y_m(s-r)\subseteq A_*\subseteq Y_m(s+T+4).
```

Every **changed** word has, on every address bit, both cofactor costs strictly greater than $`(s+r)/2`$ and strictly less than $s$. Every insertion has $`c(F)\gt s+r`$. Thus even knowledge of the true answers outside a relative $`o(1)`$ band about $s$, of all true positives up to $`s-r`$ and of the true answers on every split with one small cofactor leaves the leading exponent possible. Here knowledge means those membership constraints at the indicated positions. An independent procedure for testing the entire join is outside this comparison.

**Proof.** Change only the exclusions for eligible tiles in [the construction](split.md#where-the-exact-slack-comes-from). Use the tree count there in the uniform form

```math
\log |Y_k(u)|\le u\log s+O(s)
\quad(k=m-1,m,\quad s/2\le u\le 2s).
```

Among triples using one common shared table, the probability of a specified cofactor costing at most $`(s+r)/2`$ is at most

```math
2^{(s+r)(\log s)/2+O(s)-W-P}
\le 2^{-(T-r)(\log s)/2+O(s\log\log s)}.
```

The same upper bound holds before pruning among all quadruples $`(w,p,w',q)`$ with **independent** shared data. A cofactor at the leading bit has $`W+P`$ free visible bits. Fixing another bit exposes both shared tables via the spare coordinates and half of each private table, giving $`2W+P`$ free visible bits. Uniform independent data make these uniform images, as in (4). Union bound over $`2m`$ choices. Passing to the selected cost groups costs at most a polynomial factor in $s$ by the lower bounds on $`K,D`$. Restricting the quadruples to different shared strings among the retained groups costs a further factor $`K/(K-1)`$.

The fraction of triples with a common shared table representing a word of cost at most $`s-r`$ is at most

```math
2^{(s-r)\log s+O(s)-W-2P}
\le 2^{-r\log s+O(s\log\log s)}.
```

The fraction of independent quadruples of cost at most $`s+r`$ is at most

```math
2^{(s+r)\log s+O(s)-2W-2P}
\le 2^{-(T-r)\log s+O(s\log\log s)}.
```

Both estimates count distinct full words by recovery. These errors still vanish after selecting cost groups. In the same averaging step exclude these violations on the diagonal and cross blocks respectively, along with all the earlier exclusions. This leaves $`o(D^2)`$ exceptional tiles and keeps (6). Deletions now have cost above $`s-r`$, insertions above $`s+r`$. For the upper bound on any inserted word simply compute both shared functions, both private functions, two XORs and one selector for at most $`2T+2U+12\le s+T+4`$ gates. The previously proved strict restriction upper bounds remain valid.

## Gates shared across a split

Take any witness of size at most $s$ for an actual YES. Set an address bit to zero and one separately. In each case propagate constants, bypass gates where possible and prune unused gates without creating new ones. Keep each surviving gate's original identity and write $`R_0,R_1`$ for the two sets. The cofactor costs satisfy

```math
c(F_0)+c(F_1)\le |R_0|+|R_1|
=|R_0\cup R_1|+|R_0\cap R_1|\le s+|R_0\cap R_1|.
```

Thus a deletion requires more than $r$ gates surviving on both sides in **every** witness at **every** address bit. Survival can involve different input wires after simplification. The argument counts original gate identities. It makes no claim that the surviving gates still compute the same functions. A single witness with overlap at most $r$ on a single bit suffices to protect that YES.

## Allowing a fixed fraction of shared gates

More generally fix $`0\lt\lambda\lt\delta\lt1/5`$, put $`T=\lfloor\delta s\rfloor`$, $`r=\lfloor\lambda s\rfloor`$ and keep $`U=\lfloor(s-T-8)/2\rfloor`$. All preceding preservation statements with these thresholds still hold. The upper band now has fixed relative size. The changed cofactor upper bound uses

```math
2T+3U/2+o(s)\le (3/4+5\delta/4)s+o(s)\lt s .
```

The packing gives $`W=T\log s-O(s\log\log s)`$ and $`P=U\log s-O(s\log\log s)`$. The three error exponents above are negative of order $`s\log s`$ since $`T-r`$ and $r$ are linear in $s$. Both reply prices on the first split can consequently still reach

```math
2^{(1-\delta)s\log s/4-O(s\log\log s)}.
```

These are strengthened adversaries around the true catalogue. The low-price comparison matrix in [the original proof](split.md#matching-the-exact-count-at-low-price) was only required to preserve the leading-split tests stated there. Nothing here proves a lower bound on the price of the true oracle.
