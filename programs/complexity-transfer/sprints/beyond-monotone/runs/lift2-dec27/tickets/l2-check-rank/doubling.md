# Independent check by doubling the number of coordinates

I derived this construction from the statement after freezing the short-dependency test and before reading the parent's argument. I had looked at the earlier binary rank input and then at Sheshadri's bounded-independence parameters. The goal here is one matrix that meets **both** of two code conditions and the physical cost limit. This is a nonuniform existence argument. All random choices disappear before the Boolean inputs are presented.

Use the assigned $`L=\lceil\log_2 w\rceil`$, $`r=2^{17}wL`$, $`p=2^{50}wr`$. Set $`k=404w`$. I will require

1. Every nonzero $`z\in\mathbb F_2^r`$ gives an output of weight between $`p/4`$ and $`3p/4`$. In particular the matrix has full row rank.
2. Every nonempty set of at most $k$ **labelled** output columns has nonzero sum.

The [monotone comparison](compression.md) only needs the lower weight bound and the second condition. Sparse rows would threaten the first. A zero output, two copies of the same output or an equality of two pair sums would destroy the second. Invertible row operations preserve both the set of codewords and every column relation. Making the source coordinates look dense by a basis change cannot fix either defect.

## One experiment for both conditions

Start with $`b_0=64r`$ independent uniform linear forms in the $r$ bits. Repeatedly increase length $b$ to $`b'=\min(2b,p)`$ until the length is $p$. Each new position is the sum of sixteen independent draws with replacement from the $b$ old positions. Use fresh draws at each site and each layer. Before simplification even repeated summands count. The number of increases is $`44+L`$, and every predecessor length is a multiple of 256.

**Forward weights.** At the first length each fixed nonzero input has independent unbiased coordinates. Later, condition on the whole previous computation and suppose its present fraction of ones is $`a\in[1/4,3/4]`$ on that input. The new bits are conditionally independent with mean

```math
 \frac{1-(1-2a)^{16}}2 .
```

This is within $`2^{-17}`$ of one half. For any one output layer of length $m$, the probability of a first departure from the required interval at this layer is at most $`2\exp(-m/32)`$ by the two-sided Hoeffding bound with deviation $`1/8`$. The union over all inputs and layers is at most $`(45+L)2^{r+1}\exp(-2r)=o(1)`$. No independence across inputs is needed.

**Backward column sums.** A nonempty set of at most $k$ final labels gives a mask. Trace it backward through the transposes of the layers. A nonzero mask of weight $h$ at length $`b'`$ becomes the parity vector of $`16h`$ independent uniform positions at length $b$. This description is conditional on layers **closer to the output only**. In particular it is valid for a random mask determined by those layers. I do not condition on forward success.

Put $`t=b/256`$. For $`1\le h\le t`$, zero parity requires a pairing of the $`16h`$ draws into equal values. There are at most $`(16h)^{8h}`$ pairings and each specified matching has probability $`b^{-8h}`$. Union over all masks at this layer with this weight gives at most

```math
 \binom{b'}h(16h/b)^{8h}
 \ \le\ \left[32e(16h/b)^7\right]^h .
```

For $`h\le\sqrt b`$ the sum is $`O(b^{-7/2})`$ by the geometric bound with ratio $`32e(16/\sqrt b)^7`$. For larger $h$ up to $t$ the ratio is at most $`32e/16^7\lt1/2`$. The tail is $`O(2^{-\sqrt b})`$. These bounds sum to $`o(1)`$ over all layers.

For $`h\gt t`$, keep just $t$ of the selected output positions and condition on the other draws. The kept $`16t`$ draws have to hit one particular parity vector $a$. Let $f$ be the probability mass function of the parity vector of half the kept draws. The two halves are independent with the same law. Translation permutes the potential sums, so

```math
 \Pr[\text{kept sum}=a]=\sum_x f(x) f(x+a)
 \le\sum_x f(x)^2
 =\Pr[\text{kept sum}=0].
```

This follows by summing $`2uv\le u^2+v^2`$. The pairing bound at size $t$ gives $`(16t/b)^{8t}=2^{-b/8}`$. Here it would be too expensive to union over all intermediate masks. Instead count only the original final sets. Listing their indices in increasing order and padding with zeros gives at most $`(p+1)^k`$ possibilities. For all sufficiently large $w$,

```math
 \log_2(p+1)\le 68+2L+\log_2 L\le4L,\qquad
 k\log_2(p+1)\le1616wL\lt r/64 .
```

Thus the probability of losing any such set at a step with large intermediate weight is at most $`2^{r/64-b/8}`$. This also sums to $`o(1)`$. At the first dense layer each nonzero surviving mask maps to a uniform vector of $r$ bits by independence from the subsequent layers. The final loss is at most $`2^{r/64-r}`$. Counting the **first** step backward where a nonzero mask becomes zero covers every possible dependence. No bound on the growth of the mask while it stays nonzero was assumed.

All failure probabilities together tend to zero. This supplies simultaneous choices at every sufficiently large integer $w$, including at the last partial doubling. Proving two separate marginal existence statements without the intersection estimate would leave open whether the same matrix works.

## Physical accounting

Partition the inputs into $`r/L=2^{17}w`$ groups of length $L$. For each group form every subset sum by appending one summand to a previously formed sum, with the empty sum available as a zero source. This uses at most $`2^L\le 2w`$ sites per group apart from the input sites. Each of the $`64r`$ dense forms combines at most $`r/L`$ such values. Thus the initial cost is

```math
 O\big(r+(r/L)2^L+64r(r/L)\big)=O(p).
```

The sum of the layer lengths, including the last length $p$, is below $`3p`$ by backward geometric summation up to the penultimate length. Each new coordinate uses at most fifteen binary sums. Include $p$ distinct output terminals. Count every use of a signal separately, even repeated uses in one sum. The initial wire count is linear in this site count since every consuming site has fan-in at most two. Replace a fan-out of $b$ by a binary tree with at most $b$ extra copy sites and at most $`2b`$ wires for positive $b$. This also handles inputs, zeros and table entries. All dependencies go forward, so the resulting acyclic circuit has absolute bounded degree and total sites plus wires $`O(p)`$. This fixed circuit computes the actual matrix transpose on every input.

[Overlap.lean](Overlap.lean) verifies the translated overlap estimate for rational masses. The distribution argument, the pairing count and the physical construction above are hand checks.
