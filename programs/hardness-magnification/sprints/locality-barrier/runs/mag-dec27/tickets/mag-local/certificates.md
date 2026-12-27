# Why the tree matters at equality depth

**Adverse test for the [boundary proof](boundary.md).** Replace each tree by a two-sided affine certificate bound. At each input and for each bit there must exist at most $b$ affine answers whose conjunction forces that bit. The certificate chosen may depend on the input. The smaller-depth [image proof](image.md) and [strengthening](scaling.md) apply in this model.

At $`d=b`$ the output count changes. Partition all pairs into groups of at most $b$ pairs. Use one bit per group reporting whether **any** member pair is equal.

* To certify one, give the $b$ zero differences of an equal pair.
* To certify zero, give one nonzero bit difference for each member pair.

Thus $`K=1`$, the decoder is exact, and $`\lceil\binom m2/b\rceil`$ bits suffice. Certificates for different collisions overlap. The deterministic-tree output lower bound would be false under this substitution. This example concerns arbitrary exact decoding. It does not claim a single call to the decision slice with this output length.

A weaker count still survives for certificates. Use the same $`t\lt m/8`$, embedding, witnesses and $P$ as in the [boundary proof](boundary.md). Assign each pair to one deviating bit. Every assigned bit has an exceptional certificate through that witness, which by the very same affine-cell argument covers the entire corresponding equality space of free inputs. At any fixed clean distinct input, a certificate for its yes value must therefore avoid all assigned equality spaces. Its codimension on the free inputs is at most $b$.

For each assigned pair, the projection of this yes certificate onto their word difference is an affine space missing zero. Some nonzero linear mask is identically one on that projection, by extending a basis of its directions by one representative. Thus the defining row span of the certificate contains an equation mask supported exactly on that pair. On the edges of any forest these masks are independent by leaf deletion. A spanning forest of the assigned graph therefore has at most $b$ edges. Components of sizes $`s_j`$ contribute at most
```math
\sum_j \binom{s_j}{2}
\le \binom{1+\sum_j(s_j-1)}{2}
\le \binom{b+1}{2}
```
assigned pairs in total. This gives at least $`P/\binom{b+1}{2}`$ bits. The grouping upper bound and this lower bound leave a factor of order $b$ in the certificate model. For prescribed deterministic trees disjointness removes this slack.
