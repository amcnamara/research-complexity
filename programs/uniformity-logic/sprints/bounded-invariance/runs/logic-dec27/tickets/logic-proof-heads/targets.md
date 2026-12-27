# Where can the common target live?

**PROOF · candidate consequence.** The [history compiler](compiler.md#an-exact-proof-map-at-every-fixed-power) makes the target restriction precise. Let $B$ denote the squared-logarithmic gap and $`D_d`$ the gap $`\lfloor m^{1/d}\rfloor`$. As before $P$ asks for a common unrestricted TAUT system with polynomial-time exact translation of **every proof** of each sound competitor.

Suppose $`\mathcal F`$ is any collection of competitors of the form in this ticket, including any of the pinned fixed-crossing or arbitrary-reread competitors. They need only share the fixed branches and satisfy the custom output syntax, name and polynomial clock bounds, with constants per description. If a common unrestricted translating system exists for $`\mathcal F`$, then

```math
 \forall d\ge2\quad \exists E_d\in D_d\ \text{sound}\quad
 \forall A\in\mathcal F\quad\exists T_{A,d}\in\mathrm{FP}\quad
 \forall z\quad E_d(T_{A,d}(z))=A(z).
```

Here $`\mathrm{FP}`$ means deterministic polynomial time including writing the answer. The gap of the constructed target holds intrinsically on every string. The converse follows by taking any one of these targets. This result also gives a target inside $R$ by the [identity proof simulation](compiler.md#enforcing-the-cap-and-simulating-a-supplied-proof).

## Filter a target before compiling it

Let $V$ be the hypothesized unrestricted system. Define a polynomial-time function $f$ on framed strings $`p=1^{|y|}0y1^N`$ with $`N\ge1`$. Reject bad framing to $`\tau`$. Compute $`F=V(y)`$, and return $F$ exactly if it is a legal negated flat CNF with bit length at most $N$, all names below $N$ and every retreat strictly less than $`L(N)^2`$. Otherwise return $`\tau`$. These are syntactic tests. Soundness of $V$ guarantees that every returned string is a tautology. This is the shape filter from the [padded language comparison](../logic-proof-rereads/rereads.md#a-single-padded-language-suffices).

Every actual name and the length of the answer are polynomial in $`|p|+1`$, including fallback. The retreat fits $`L(|p|)^2`$. The construction in [the compiler](compiler.md#form-the-history-of-the-filtered-function) only needs a clocked deterministic computation of the final custom function and these output bounds. Use a clock for $f$ in place of the computation of a filtered $R$ source. The ordinary machine **inside the encoded history** may use polynomial work. It need not be a legal two-head producer. A polynomial bound exists because $V$ is a fixed polynomial-time system. This existence argument does not extract clocks from unannotated machines.

Apply that construction once per $d$ to get $`E_d`$. Every custom output is a value of $f$ or $`\tau`$. Add the prescribed common and empty branches, giving soundness and surjectivity. No source description or individual translator occurs in $`E_d`$.

For an invalid description with the constant custom fallback, take any equivalent trivial valid realization. Given $A$ in the collection, use its translator into $V$ on $1x$ to produce $y$. Write $`m=|x|`$, $`F=A(1x)=V(y)`$, and choose

```math
 N=(m+2)^{2k}+q_A(m)+|F|+2
```

using the source's name coefficient $k$ and original clock $`q_A`$. Since $`L(m)\le 2\log_2(m+2)`$, this ensures $`L(N)\ge kL(m)`$. The filter therefore returns the exact $F$, even if $A$ encountered an error and returned $`\tau`$. The translator constructs $p$ and then the canonical history $`J_f(p)`$, returning $`1J_f(p)`$. Writing $N$ ones, running $f$ and printing the entire padded history all cost polynomial time in $m+1$ per fixed $A,d$ and chosen translator. Copy the empty and common proofs as they stand. In particular a common-branch tautology of unrestricted syntax never has to pass the shape filter.

## An exchange of quantifiers fails

Let $`A_*`$ be the [one sound two-sweep producer](outputs.md#a-formula-with-a-cut-in-the-middle) with decreasing order in the second half. No **single proof function** realizable in $`D_e`$ for every fixed $`e\ge2`$ can translate even $`A_*`$ in polynomial time. Allow a different description and constants for each realization.

Indeed a polynomial translator into such a function would have output length at most $`C(n+1)^h`$ for fixed $C,h$ on the canonical source proofs with $n$ data bits. Choose one integer $`e\gt h`$ with $e\ge2$. For its realization the [cut bound](outputs.md#consequences-of-the-count) forces proof length above $`(n-KL(n)^2)^e`$ for almost all source labels at large powers of two $n$, with fixed $K$ for that realization. This exceeds the translator bound. It is immaterial whether the translator was originally obtained for some other realization, because the proof function is identical on all inputs.

Consequently the target in the first result may be chosen inside any **one** fixed power class. For a collection containing $`A_*`$, the same function cannot serve inside their intersection, even if the original unrestricted target exists. In particular no sound $B$ target suffices for that collection. The upper and lower statements already coexist unconditionally for the singleton collection containing just $`A_*`$, whose unrestricted target can be $`A_*`$ itself.

For the full set of $R$ competitors the unrestricted premise is exactly $P(R)$. For the union of fixed-crossing classes with any fixed bound per description, the premise is $`H_2`$ by the single guarded target in the [pinned fixed-crossing argument](../logic-proof-rereads/rereads.md#a-fixed-number-of-sweeps-suffices). The quantifier obstruction applies to both. It makes no claim about a target inside $B$ for just the $B$ competitors.
