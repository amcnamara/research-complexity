# Four exact labels with a two-bit first code

**Candidate for the [chain obligation](../../../../../../OBLIGATIONS.md).** Yes. Both chain messages can have length $`o(w)`$ uniformly at pointwise error $1/3$. This is a deduction from the [one-bit candidate at the assigned revision](https://github.com/amcnamara/research-complexity/blob/c2666a2b0814c265d8ee36d96849d56bcbd5f7b2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/proof.md) using the [earlier deterministic reduction](https://github.com/amcnamara/research-complexity/blob/a176998921c055660b4904145cffffa205a3b12b/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-labels/proof.md#one-binary-task-one-supplier-map). The reduction below applies to public coins and arbitrary first codes. Its correctness is independent of the proof of the one-bit bound.

A binary chain at lengths $`p,q`$ gives lengths $`p,7q`$ at unchanged error. If it has error at most $1/16$, lengths **$`p,3q`$** suffice at error $1/3$. The supplier uses a single message in both comparisons.

## A failed identification

Let the four labels be the two-bit strings. Two reader questions ask for the first and second bit, respectively. Their two columns have all four ordered pairs of answers on the four labels. In particular no relabeling by an optional sign flip on each question makes the answers coincide on every label. Even a common binary function with an arbitrary unary postprocessing at each question can produce at most two ordered pairs.

This occurs on an actual legal domain. Use one supplier, the observer holding the two-bit string, both questions always legal, and send that string in the exact second code. The first decoder can answer with no message. Thus the failure is in forcing a common sign. With the reader holding the question the chain can just send two bits. The proof must also work when a supplier-dependent exact label is unavailable to the observer.

## A single auxiliary task

Fix finite alphabets and nonempty legality precisely $`P(x,z)\land Q(y,z)`$. Write $w$ for the optimal fractional weight of complete rectangles covering $P$. Denote the Boolean answer by $F$. The separate decoders are $`D_1(\alpha(x),y,z)`$ at pointwise error at most $1/3$ with $`|\alpha|\le2`$, and $`D_2(\beta(x,y),z)`$ exact with $`|\beta|\le2`$. Freeze the exact code on a tape correct everywhere, possible by finiteness. Pad its labels to $`L=\{00,01,10,11\}`$ and extend unused cases arbitrarily. Keep public tapes independent of fixed inputs. Local work and descriptions are free. Count all bits including control at fixed maxima.

Take as $T$ the seven nonzero Boolean functions on $L$ that vanish at $00$. For each $z$ put

```math
s_z=D_2(00,z),\qquad c_z(l)=D_2(l,z)\oplus s_z.
```

If $`c_z\ne0`$, put $`j(z)=c_z`$ and $`g_z(e)=e\oplus s_z`$. Otherwise choose any fixed test $`j(z)\in T`$ and let $`g_z(e)=s_z`$. Then $`D_2(l,z)=g_z(j(z)(l))`$ for every $`l,z`$. Both the index and postprocessing are determined solely by the public decoder and the reader question.

On $`X,(Y\times T),Z`$ keep $P$ on the **same** supplier and reader alphabets. Use

```math
\begin{aligned}
Q'((y,t),z)&=Q(y,z)\land[t=j(z)],\\[0pt]
F'(x,(y,t),z)&=F(x,y,z)\quad\text{on legal triples},\\[0pt]
\alpha'(x)&=\alpha(x),\qquad
D'_1(a,(y,t),z)=D_1(a,y,z),\\[0pt]
\beta'(x,(y,t))&=t(\beta(x,y)),\qquad D'_2(e,z)=g_z(e).
\end{aligned}
\qquad (1)
```

Every original legal triple has exactly one legal lift. The first error event agrees tape by tape with the original one. The new second code is an exact **one-bit** code by the factorization. Its sender knows $t$ as part of its auxiliary observer input. The weight is still exactly $w$, since even unused pairs of $P$ were retained. The auxiliary task is nonempty. Thus the uniform binary hypothesis applies once, with no need for weights of the separate question classes to diverge.

## Decoding on the original domain

Let the auxiliary chain on a public tape $r$ be $`A_r,B_r,D_r`$ at lengths $`p,q`$ and pointwise error at most $`\delta`$. Extend the maps to all arguments with fixed defaults and pad reports to length $q$. Use $`A_r(x)`$ unchanged. On receiving $a$, the observer can form every block

```math
m_t=B_r(a,(y,t)).
```

First send them all in fixed order. The reader returns $`D_r(m_{j(z)},z)`$. For **each tape** this is the actual output of the auxiliary chain on the unique lift, so the error is at most $`\delta`$. Unselected blocks can be arbitrarily correlated, even wrong on every tape. In particular the observer need never infer a common four-valued label from the seven reports. No supplier message is available to the reader. The full cost is $`p,7q`$, with no test name sent.

The [uniform pointwise conclusion of the parent](https://github.com/amcnamara/research-complexity/blob/c2666a2b0814c265d8ee36d96849d56bcbd5f7b2/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-two-bits/proof.md#uniform-pointwise-conclusion) gives $`p,q`$ at most $`(\epsilon/7)w`$ for every fixed $`\epsilon\gt0`$ once $w$ is sufficiently large. Take $`\delta=1/3`$. This proves the claim with exactly the original error allowance. It carries the independent review status of the parent.

## Three reports at lower auxiliary error

Order $T$ cyclically from zero through six. Draw a public uniform integer from zero through 63 independently of all auxiliary coins. Reduce modulo seven and take that index and the next two cyclic indices. Send just the three corresponding blocks in the sampled order. The reader knows the order and uses the desired block if present. Otherwise it returns an independent fair bit.

Each index belongs to three of the seven possible triples. Each start has at least nine preimages, so each fixed desired index is included with probability $`\lambda\ge27/64`$. The auxiliary tape retains its original law conditional on inclusion. For $`\delta\le1/16`$ the success probability is at least

```math
\frac12+\lambda(1/2-\delta)
\ge\frac12+\frac{27}{64}\cdot\frac7{16}
=\frac{701}{1024}\gt\frac23.
\qquad (2)
```

This costs exactly $`p,3q`$ with padding. If starting only with a binary error guarantee of $1/3$, one can first concatenate 51 independent copies of **both** messages and take majority. The bounded independent sample inequality gives error at most $`\exp(-51/18)\lt1/16`$. This changes $`p,q`$ by a constant factor. The three-report comparison at unchanged $p$ assumes the smaller auxiliary error to begin with.

## Scope and control

With one exact bit the test library consists of one nonzero column after normalization, so the full construction costs exactly $`p,q`$. The same full construction works for any fixed second budget $`b\ge1`$ with at most $`2^{2^b-1}-1`$ tests. Indeed fix one base label and choose a nonzero bit pattern on the other $`2^b-1`$ labels. Constant columns require no extra test. Thus sublinearity for any fixed exact second length is equivalent to the one-bit case under the same first-code hypotheses. No uniform claim for growing $b$ follows just from multiplying by this count.

The one-bit linear family with [three first bits](https://github.com/amcnamara/research-complexity/blob/ef31cfb99cff70ebb94736a3347a342b72641640/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-first-three/proof.md) is still allowed by padding the second label. Consequently allowing a second exact bit does not move that candidate bit threshold. The reasoning concerns the specified access order only.
