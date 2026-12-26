# Every sound choice on a minimum producer can be expensive

**Negative answer for both cover budgets.** The [previous counterexample](https://github.com/amcnamara/research-complexity/blob/ced355db59f0d970b2753fd2e0915f477cdeb8a8/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-sandwich/controls.md#what-changes-on-the-explicit-source) allowed a cheap new language. Here the producer is a read-once AND of disjoint ORs. The maximal sound language has linear total rectangle count. Even replacing it by any other sound covering language, without a price limit, leaves a superpolynomial positive cost. One extra binary gate in the **producer** suffices to escape on these same inputs.

## Model and parameters

Use exact nonuniform circuits on the full cube. Pay once per binary AND, binary OR and unary NOT including input complements, with all their ancestors counted. Wires, constants and fan-out are free. Write $`S_0`$ for minimum positive size with unrestricted redesign, depth and reuse. Let $s$ be the total source size. For the supplied one-NOT source let $`A=H(x,0)`$ and $`B=H(x,1)`$. An unfolded proof of a positive producer takes one child at OR, both ordered children at AND, independently at repeated uses. A one leaf supplies empty support and zero supplies no proof. The support is the set of distinct raw labels used. A proof is enabled on every input containing its support. Write $`J_K`$ for the existence of an enabled proof in $K$. At each physical node the one-hole matrix tests membership of a filled proof, with subproofs as rows and all complete contexts having one hole there as columns.

For primes $`q\ge2^{400}`$ put

```math
 r=\lfloor q^{1/5}\rfloor,\qquad h=200r,\qquad
 d=(2h+1)r,\qquad L=\lfloor q/(2d)\rfloor .
```

Use $2d$ disjoint groups of $L$ points each in $`\mathbb F_q`$, taking consecutive residues starting at zero and dropping leftover points. For each used point $i$ and every field value $v$, give the label $`(i,v)`$ its own input bit. Include two more independent bits $`u_0,u_1`$. There are $`n=2dLq+2=\Theta(q^2)`$ inputs.

A group is occupied if it contains any present label. A **word** selects exactly one label in each group. A set of labels *fits* if some polynomial of degree less than $d$ agrees on all of them. For each such polynomial $p$, let $`Y_p`$ contain exactly the label $`(i,p(i))`$ at every used point. These sets have many labels per group.

## The decision and the physical producer

Let $D$ require occupancy of every group, and let $C$ test whether any group has two distinct labels present. Use

```math
\begin{aligned}
 B&=D(u_0\lor u_1),& H(x,z)&=B(C\lor u_1\lor z),\\[0pt]
 A&=B(C\lor u_1),& f&=H(x,\neg G(x)).
\end{aligned}
```

Take a positive $G$ agreeing with the fit predicate on words. Both the predicate and its opposite on words have linear-size positive implementations as detailed below. Off words the answer is settled by $B$ or $A$. Thus replacing $`\neg G`$ by the positive non-fit test on words gives an exact positive circuit for $f$ on the entire cube. This proves monotonicity. Both constant pins fail at the singleton selector $`(1,0)`$, using a non-fitting word for the zero pin and a fitting word for the one pin. Both kinds exist since any $d$ chosen positions with values determine a unique polynomial and the remaining positions can agree or disagree.

The fixed producer $Q$ computes $B$ with a read-once formula. Use a balanced value OR at each point, then a balanced OR of the point results in each group. Combine the first $d$ groups by a balanced AND, do the same for the last $d$, and conjoin the two halves for $D$. Finally AND with the selector OR. Every input is essential to $B$. Thus the $`b=n-1`$ binary gates of $Q$ are optimal even among DAGs. Indeed a connected output cone with $n$ distinct input vertices and $b$ binary gates has at least $`n+b-1`$ wires and at most $2b$.

## What changing the language cannot change

Each proof of $Q$ is a word and one selected selector label. It is the only proof enabled on its own support. At selector zero, meaning $`(u_0,u_1)=(1,0)`$, the zero cofactor vanishes on these supports. Therefore **every** language $`K^\ast`$ satisfying $`A\lor J_{K^\ast}=f`$ must accept precisely the non-fitting words in this branch. With selector one every proof is optional because its support satisfies $A$. This characterization is sufficient on the entire cube. Every accepted support has true answer, and every positive missed by $A$ is itself a non-fitting word with selector zero.

In general a proof can belong to a sound language only if $f$ is true on its support, by evaluating there. Conversely this condition guarantees soundness by monotonicity. Use this maximal language as the supplied $K$. It accepts all selector-one proofs in addition to the forced proofs. The [cover calculation](covers.md) gives $`R=O(n)`$ including every physical leaf. Indeed exponentially many different choices for the optional part still have linear covers.

Let $J$ be **any** positive circuit with $`J\le J_{K^\ast}`$ and $`A\lor J=f`$. Fix the selector to zero. Then

* $J$ accepts every non-fitting word, since these are misses.
* $J$ rejects every $`Y_p`$. Every word it enables fits $p$ and only selector zero is available, so no accepted proof can occur. In fact $`A(Y_p,1,0)=1`$. The upper constraint on $J$ still matters there.

This is exactly the [marker separation problem](separator.md). Thus for every choice of the new language, including the maximal one,

```math
 s+b+R+1=O(n),\qquad S_0(f)=O(n),\qquad
 S_0(J)\gt q^{r/40}=n^{\Omega(n^{1/10})}.
```

The last inequality is a lower bound along the displayed lengths. In particular it survives requiring polynomial new cover counts. The separator proof uses no assumption on the syntax of $J$.

In this example, on the selector-zero restriction the upper and lower requirements actually determine the whole answer. With $D$ true, existence of a non-fitting word is equivalent to the present labels having no common fit. Choose one word. If it fits $p$ but some present label violates $p$, replace the choice in that label's group. The unchanged $`2d-1\ge d`$ positions force the old polynomial, which the new label violates. Thus even the exact enabled bit for the maximal language has an ordinary polynomial-time test on raw inputs.

## Linear source accounting

A prefix OR and a running second-hit test implement $C$ in linear size. To evaluate $G$ on words, read the point and value in binary from each group. Pad the local point index and value dimensions individually to powers of two with constant-zero leaves. This uses fewer than $`4Lq`$ slots per group. The tree of subtree ORs and the OR of all left children, respectively right children, at each level give both rails of each index bit on one-hot inputs. The sum of the level costs is linear in the number of slots. Add a fixed group offset to get the actual point.

Interpolate the first $d$ evaluations and compare at the remaining $d$ positions. For example, evaluate the Lagrange formula by precomputing the $d$ denominator products and using the product tree or prefix and suffix products of differences at each new point. This takes $`O(d^2)`$ field operations. All denominators are nonzero on words. Binary addition, multiplication and reduction by a fixed modulus use polynomially many gates in $`\log q`$ by school arithmetic. Inversion on nonzero inputs uses exponent $`q-2`$ by repeated squaring. Define any total continuation off the valid encodings. Thus this part costs $`O(d^2\,\mathrm{polylog}(q))=o(n)`$. Given both input rails, compute both values of each Boolean gate by the two De Morgan rules, swapping rails for internal negations. This uses only positive gates and at most twice the binary gates. The rails need be correct only on words. The single source NOT is paid separately.

The same arithmetic can test the whole raw label set for a fit, using an ordinary circuit to pick an arbitrary present label at each group and then checking all present labels against the resulting polynomial. That computation uses no free data about the input.
