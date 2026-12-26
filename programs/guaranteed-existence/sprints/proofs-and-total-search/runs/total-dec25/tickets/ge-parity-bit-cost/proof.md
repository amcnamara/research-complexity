# A lower bound from the number of possible decoder calls

**Claim.** Let $W$ be the public label set and $`L=|W|`$. In the model below every correct graph satisfies

```math
t \le r+\ell+1+\frac{\log_2(L-1)+\log_2(2^\ell+1)}{\log_2(4/3)}. \qquad (1)
```

In particular, for $`c=1/\log_2(4/3)`$,

```math
\log_2 L+q+a+r+\ell+1\ \ge\ \log_2 L+r+\ell+1
\ \ge\ \frac{t}{1+c}. \qquad (2)
```

This holds even for arbitrary, input-dependent pointer names. The reason is that on a uniform input, a fixed label's decoder seldom produces **any** valid tag. Regardless of how a graph selects its endpoints, the decoders at all nonroot labels must cover the input space.

## Exact encoding

Keep the [whole-pointer model](../ge-parity-mobile/proof.md#model-and-reduction-to-a-signed-identity) at `eb4a39e6bbd1deb9cebe4b6dffb1bc2cf4c52cfd`, except for the cost of a name. At each of $`t\ge1`$ sites the input contains a two-bit target $`b_i`$ and arbitrary binary two-by-three blocks $`B_{ij}`$ for $`j\ne i`$. Set $`B_{ii}=0`$. Each tag $z$ has a three-bit word at each site. Write

```math
R(z)=b+Bz,\qquad V_z=[\forall i,\ (z_i\ne0)\Longleftrightarrow(R_i(z)=0)] .
```

Arithmetic inside the residual is over the binary field. Any tag passing all sites on the same input is an acceptable answer.

Index labels by integers one through $L$ with one distinguished. Use $`h=\lceil\log_2(L+1)\rceil`$ public bits per name. Zero means null. Any unused code can also be treated as null. Each label has a fixed public observation tag, with repetitions allowed. For each label, direction and bit position there is a separate deterministic tree. It gets the residual of that label's tag. It can then interleave $q$ row queries and $a$ further residual queries adaptively before returning one bit. These calls have no access to the other bits' transcripts. Retain a directed edge exactly when the successor and predecessor name one another.

The distinguished label has no predecessor and must always be a proper source. Charge each bit of its successor. At **every** other proper source and **every** proper sink the decoder must be correct. There is a single decoder tree per label, receiving its own initial residual and using up to $r$ rows and $`\ell`$ further residuals, interleaved adaptively, before returning the entire tag. There is no sign bit, neighbor view, pointer transcript, other input-dependent advice or error. Computation and fixed nonuniform data are unrestricted. Trees may be completed arbitrarily within budget on unused branches.

Each retained in-degree and out-degree is at most one. Every edge contributes zero in total to in-degree minus out-degree, and the root contributes minus one. Thus $`L\ge2`$ and the other labels have sum one on every input. In particular there is a reporting label. We use only this existence consequence of orientation. We never sample a random input conditioned on a particular label being a reporting endpoint.

## Probability on a prefix

Take all input bits independent and uniform. This distribution is a proof device. Fix a single decoder with initial tag $w$. Write $`u=R(w)`$. Since $b$ is uniform independently of $B$, the change of variables

```math
(b,B)\longmapsto (u,B)=(b+Bw,B)
```

is a bijection. Fix $u$ temporarily. A residual at $`w+d`$ now reveals $`Bd`$ since the initial offset $u$ is known. A row reveals the entire corresponding block row. Its target follows from $u$ and that row.

Let $S$ be the binary span of the directions already queried after the initial view, and let $T$ be the set of previously queried rows. At the current node the input matrices are precisely the matrices giving those replies at the fixed addresses along this path. This follows by replay from the root. Consequently the prefix fixes the maps on $S$ and the rows in $T$, with no further restriction. Conditioning leaves different rows independent.

For a direction $`d\notin S`$ fixed **before** another reply, put $`U=S+\langle d\rangle`$. Write $`p_i`$ for zeroing site $i$. At most $`\dim S+1`$ sites fail to be injective on $U$ under $`p_i`$. Indeed, a nonzero lost vector for each such site lives only at that site. They are linearly independent. In every other row outside $T$ we have $`p_i d\notin p_i S`$. A uniform row map conditioned on its restriction to $`p_i S`$ has uniform two-bit value on $`p_i d`$. Extend a basis by this vector, or translate the value by any pair while fixing the restriction. The addition of the fixed offset $`u_i`$ preserves uniformity.

At a nonzero word the row accepts one of the four pairs. At a zero word it accepts three. With $`\rho=3/4`$ and $`x_+=\max(x,0)`$ this proves

```math
\Pr[V_{w+d}=1\mid\text{prefix}]
\le \rho^{(t-|T|-\dim S-1)_+}. \qquad (3)
```

## Charge a direction at its first appearance

Suppose the decoder is about to obtain extra residual number $j$. Before the reply the address $`w+d`$ is fixed. The directions newly entering the span are either absent or the coset $`d+S`$. There are at most $`2^{j-1}`$ of them, all outside $S$. Thus the conditional probability of any newly covered valid answer is at most

```math
2^{j-1}\rho^{(t-r-j)_+}.
```

The nodes just before extra residual number $j$ have disjoint prefix events. Sum their conditional bounds with the corresponding event probabilities. These probabilities sum to at most one, independently of how many preceding row choices or residual values were possible. In particular a tag that becomes known valid upon seeing this reply is counted using the distribution **before** seeing it.

At each leaf an output outside $`w+S`$ is one fixed candidate to which (3) still applies. Sum over the disjoint leaves. An output inside $`w+S`$ other than $w$ was counted when its direction entered the span, even if later replies controlled which answer was selected. This proves, uniformly in $u$,

```math
\Pr[\text{decoder succeeds with an answer other than }w\mid u]
\le D(t,r,\ell)
=\rho^{(t-r-\ell-1)_+}
+\sum_{j=1}^{\ell}2^{j-1}\rho^{(t-r-j)_+}. \qquad (4)
```

Repeated or dependent directions create no new candidates. In fact one may take $`\ell`$ to bound the rank of the extra directions and $r$ to bound the number of distinct rows on reporting paths. Skip dependent queries by computing their replies from the previous directions, and reuse rows already seen. Truncate a path just before it would exceed one of the bounds. Such a path is never needed at that label. The compressed analysis does not assume that any call can recognize when it is at an endpoint.

## Covering all inputs

Let $A$ be the set of distinct observation tags on nonroot labels. Write $`n(w)`$ for the number of nonzero words of $w$. Without conditioning, the validity probability for a fixed tag is exactly $`3^{t-n(w)}/4^t`$. If any decoder succeeds on its own tag then some member of $A$ is valid. Charge each such event only once, and use (4) for all other successes. Thus

```math
1 \le \sum_{w\in A}\frac{3^{t-n(w)}}{4^t}
       +(L-1)D(t,r,\ell)
  \le (L-1)(2^\ell+1)\rho^{(t-r-\ell-1)_+}. \qquad (5)
```

All nonroot decoders are evaluated counterfactually on the same input. Their success events need not be independent. The last inequality uses $`|A|\le L-1`$ and the geometric sum of the new coset sizes. Taking logarithms gives (1), including when the positive part is zero. Then $`\log_2(2^\ell+1)\le\ell+1`$ proves (2).

The method uses the [earlier fresh-tag estimate](../ge-parity-groups/proof.md#an-adaptive-decoder-cannot-escape-in-few-observations) at `e5261a4265701768630c0cb4427c7cf1a926e530`. That argument preserves invalidity along one path from a signed cell. Here we sum the success probabilities across all decoder paths and then all labels. The price for completely discarding the pointer budgets is the logarithm of the number of labels.
