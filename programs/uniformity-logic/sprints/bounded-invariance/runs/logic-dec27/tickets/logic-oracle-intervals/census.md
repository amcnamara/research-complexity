# From one word to many at the quadratic exponent

There is a sharp size condition for the [singleton control](upper.md#what-fails-in-the-bit-test) in the question. Write $`c_L(h)`$ for the number of words of $L$ of length $h$. Use the same charged oracle and no advice. Let $w$ be any total computable integer bound with $`0\le w(h)\le 2^h`$.

**Claim.** The following guarantee holds exactly when

```math
 \log_2(w(h)+1)=o\bigl((\log_2(h+2))^2\bigr). \qquad (1)
```

At every recursive oracle $A$ with every unary $`\mathrm{NE}^A`$ language in $`\mathrm E^A`$, every binary $`L\in\mathrm{NE}^A`$ with $`c_L(h)\le w(h)`$ admits deterministic first-word output or absence on $`1^h`$ in time $`2^{O((h+1)^2)}`$ with $A$.

The same criterion holds for the corresponding guarantee on **membership** when restricted to final intervals. Indeed the output algorithm suffices by comparison and the negative example below is a final interval. For arbitrary languages the positive proof needs only (1) for $`c_L`$ itself. It requires no description of the bound or rate of convergence and works even at a nonrecursive oracle. In particular it covers every polynomial number of words. When (1) fails the counterexample oracle can depend on $w$.

## Recover a truncated count

Fix a clocked verifier for $L$ as in the [block argument](upper.md#one-fixed-unary-language). We first build a unary test $U$ whose threshold answers reveal the count in blocks. For $`h\ge2`$ set $`\ell=\lfloor\log_2 h\rfloor`$. With a positive integer parameter $B$ define

```math
 m=\lfloor\ell/4\rfloor,\quad r=\lfloor\ell/(4B)\rfloor,\quad M=2^{mr}.
```

Use this code only for $`m,r\ge1`$. There are $r$ blocks of width $m$. For this proof the words to minimize are the $`mr`$-bit encodings of the numbers

```math
 M-1-t,\qquad 0\le t\lt M,\qquad
 \text{there exist }t\text{ distinct accepted words of length }h .
```

The set always contains the encoding for $t=0$. Its minimum is $`M-1-\min\{c_L(h),M-1\}`$. Feasibility has a nondeterministic linear-exponent test in $h$. Guess a strictly increasing list of $t$ words, verifying each by the fixed clocked program with fresh choices. Repeated paths for a single word cannot increase the count. This takes time polynomial in $`M+h+2^{d(h+1)}`$ for fixed $d$, which is $`2^{O(h+1)}`$ since $`mr\le\ell^2=O(h)`$.

The header must now be more economical with the bits of $h$. Use the [previous field convention](upper.md#one-fixed-unary-language) with self-delimiting $c$, a deterministic program description $g$, and $`a=|\mathrm{bin}(\ell)|`$. The binary spelling of the unary length $k$ is

```math
 1\,c(g)\,c(\mathrm{bin}(B))\,c(\mathrm{bin}(\ell))\,
 [h]_{\ell+1}\,[j]_a\,[z]_m\,0^{Bj}.
```

Require the high bit of the $h$ field to be one, $`0\le j\lt r`$ and $`0\le z\lt 2^m`$. The position fits as $`r\le\ell`$. Reject malformed codes, checking field lengths against remaining input before generating any large field. In particular $`h\le k`$.

Apply the [same test definition](upper.md#one-fixed-unary-language) to the feasible count encodings. The program $g$ is simulated at every earlier position and threshold with cap $`2^k`$ steps per call. The cutoffs and feasibility check give $`U\in\mathrm{NE}^A`$ on all unary inputs, even for arbitrary descriptions. The earlier code for position $`i\lt j`$ is shorter in binary by exactly $`B(j-i)`$ bits. After obtaining a decider $D$ for $U$ taking $`2^{C(k+1)}`$ steps, choose $g$ describing $D$ and $`2^{B-1}\ge C`$. The [same clock inequality and induction](upper.md#choosing-the-description-after-the-collapse) hold, since neither needs the number of positions to equal the block width.

For these fixed parameters the maximum code length in bits is at most

```math
 \ell+m+B(r-1)+O_{g,B}(\log_2(\ell+1))
 \le 3\ell/2+O_{g,B}(\log_2(\ell+1)).
```

Consequently the largest unary length queried is $`O_{g,B}((h+1)^2)`$. A deterministic procedure on $`1^h`$ can read the minimum encoded count using $`r2^m`$ calls and recover $`t_*=\min\{c_L(h),M-1\}`$ within quadratic-exponent time including setup. The cap now grows as

```math
 \log_2 M=mr=\ell^2/(16B)+O_B(\ell).
```

By (1), for all sufficiently large $h$ the procedure is defined and $`t_*\lt M-1`$.

## Turn the count into consistent bits

Use a second unary test at length $`k=h^2+j`$ with $`h=\lfloor\sqrt k\rfloor`$. Reject if $`j\gt h`$, if the count code is undefined, or if the computed count is zero or saturated at $M-1$. Otherwise guess $`t_*`$ strictly increasing words of length $h$ with accepting computations. Return yes for $j=0$ or if bit $j$ from the left of the first listed word is one. The count computation is deterministic with the fixed $D,g,B$ above. Its cost and the list test fit $`2^{O(k+1)}`$ on every input. Thus this second language too is deterministically decidable in linear-exponent time by the unary collapse.

The outer transducer first checks the count code and runs the procedure when defined. For count zero return absence. If the code is undefined or the count saturates, enumerate words and all branches of the original verifier directly. These exceptions occur at only finitely many lengths by (1), so even their full cost is absorbed into the global constant. Otherwise $`t_*=c_L(h)`$. Any successful list must now include every accepted word exactly once in increasing order. In particular, if a smaller accepted word existed we could prepend it, contradicting the maximal count below $M$. See the [finite list lemma](Census.lean). The separate bit tests therefore describe the same minimum even if different branches verify the entries. Running the tests through $`h^2+h`$ and writing all $h$ bits meets the claimed bound. No exceptional lengths or numerical advice are supplied.

## Every positive coefficient permits a counterexample

Suppose (1) fails. Choose a positive integer $s$ such that infinitely many $h$ satisfy

```math
 w(h)\ge W(h),\qquad W(h)=2^{\lfloor\ell^2/s\rfloor}.
```

Such an $s$ exists by taking $1/s$ strictly below a positive subsequential lower bound for the ratio in (1). No effective procedure for selecting $s$ from a program for $w$ is required. For fixed $s$ the test is computable, even if slow.

Use the [same oracle construction](intervals.md#which-unary-bits-are-available), with a separate oracle for this bound. Fix $b=8s$ before starting. Replace $`a_e`$ by $`2^b d_e+2^e`$. Each fixed index still gives deterministic linear-exponent unary decisions. The number of addresses through $`p=2^R`$ is still at most $R$. Group addresses by

```math
 2^{bj}\le\log_2\lambda(e,k)\lt 2^{b(j+1)} .
```

Every probe of a summary has length at most $`\lambda(e,k)^{1/2^b}`$, so summary probes go strictly down in these new levels.

Use all pairs of a deterministic bit program and a positive integer $D$, each repeated infinitely often. At such a stage use $`R=D(h+1)^2`$ and $`p=2^R`$. Search past the previous cutoff for an $h$ with $`w(h)\ge W(h)\ge2`$, $`\rho(h)\le p`$, $`(R+1)p\lt 2^{2^h}`$ and

```math
 (R+1)^{1+\lfloor(\log_2 R)/b\rfloor}\lt W(h)/2 .
```

The last condition uses the number of levels and is decidable by integer arithmetic. The logarithm to base two of its left side is at most

```math
 (1+(\log_2 R)/b)\log_2(R+1)
   =(4/b+o(1))\ell^2 .
```

Since $`4/b=1/(2s)\lt 1/s`$, and the address and probe conditions hold eventually for each $D$, the search terminates.

Stop the descending additions after the largest $`W(h)`$ words. Look at rows from $`W(h)/2`$ through $`W(h)`$. Their first words still have values $`2^h-i`$ at row $i$, so the required last bit alternates. The same [product bound](intervals.md#counting-resets-and-fixing-the-oracle) gives fewer runs than rows even after all resets. Retain an erroneous row and freeze the prefix. This keeps at most $w(h)$ words at every length and each selected slice is a final interval with one accepting path per word. All skipped lengths are empty. The oracle is recursive, and every deterministic quadratic-exponent bit procedure fails since one of its paired clocks covers its running time. First-word output and interval membership fail by the same charged reductions.

The guarantee is universal over recursive oracles satisfying the collapse. Its failure needs just one such oracle for the specified bound. No single oracle is asserted to realize every negative case. The main construction in [intervals.md](intervals.md) uses longer trials for its stronger time lower bound.

## Relation to earlier census arguments

Allender's [Theorem 8 and proof, pp. 21–23](https://people.cs.rutgers.edu/~allender/papers/mst.upsep.pdf#page=21) already use threshold counts and bits of sorted lists. The theorem uses classes with time $`T(2^{O(n)})`$ and $`T(d(n)^{O(1)})`$ under stated conditions on $T$ and the density function $d$. For $`T(v)=2^v`$ the former permits $`2^{2^{O(n)}}`$ with an unspecified constant multiplying $n$ in the inner exponent. The unary hypothesis here translates to $`2^{O(2^n)}`$, where a constant multiplying $n$ inside $`2^n`$ would change the premise. Also the requested output time has the fixed quadratic exponent in $h$ even for superpolynomial $w$. Writing an entire count parameter in the binary spelling of a unary input may already exceed that budget.

For the reason the correct count resolves conflicting bit witnesses see also Glasser and Hemaspaandra, [The Parallel Census Technique, pp. 3–5](https://arxiv.org/pdf/cs/0007025v1#page=4), [published record](https://doi.org/10.1145/356458.356459). Their illustration handles polynomially bounded accepting paths by querying across counts. Here there can be many paths per word, and the word count itself can be superpolynomial. We recover its blocks by the compact unary threshold calls before using the sorted-list test. I checked both citation directions under that preprint and publication in the [same limited snapshot](prior.md#search-coverage). Priority remains open.
