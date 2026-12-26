# One proof language for a whole suffix

**SYNTH · reuse · sufficient test on the original circuit.** The [one-step test](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md) can be applied to one positive producer for a whole suffix of NOTs. This bypasses the cost of constructing a new description after each deletion. The required *joint* language has its own width and product failures. The test does not infer either quantity from the widths of the individual deletions.

## Setup and construction

Use a deterministic Boolean DAG on $N$ free input bits, one total answer $f$, $B$ binary AND and OR gates, $h$ charged unary NOTs including at inputs, free constants, arbitrary depth and sharing. Keep the first $k$ NOTs in a topological ordering, $`0\le k\lt h`$. Write $`u_i(x)`$ for the output of NOT $i$, indexed from zero. Require

```math
s\le x,\quad u_{\lt k}(s)=u_{\lt k}(x)\quad\Longrightarrow\quad f(s)\le f(x). \qquad (1)
```

This holds for every increasing $f$. Make **all** $h$ NOT outputs formal leaves $`z_i`$. The remaining positive circuit gives the inputs $`g_i(x,z_{\lt i})`$ to those NOTs and the answer $H(x,z)$. In particular $`u_i(x)=1-g_i(x,u_{\lt i}(x))`$. Build the positive producer

```math
Q(x,z)=H(x,z)\ \land\ \bigwedge_{i\lt h}\bigl(z_i\lor g_i(x,z_{\lt i})\bigr). \qquad (2)
```

Charge $`b\le B+2h`$ binary gates, making only one copy of each original positive gate in this producer. Preserve the labeled proof syntax, including the OR alternatives. A proof takes one tagged child at an OR and both children at an AND, ending at input labels or one. A zero leaf has no proof. For each complete proof let $s$ be its raw support vector and $t$ its formal support vector. Use the single language

```math
\mathcal L=\{P:f(s(P))=1\}. \qquad (3)
```

After making proof tables, feed $`z_i=u_i(x)`$ for $`i\lt k`$ and **one** to every remaining formal input. Keep these values common to all occurrences. Output the existence bit of an enabled complete proof belonging to $`\mathcal L`$. The language is a nonuniform specification of which contexts to accept. Its definition does not give the compiled circuit free evaluations of $f$.

## Why it works

First evaluate (2) on **the actual full history**. When $f(x)=1$ there exists an enabled proof, and every such proof has $`s\le x`$ and $`t\le u(x)`$. The retained-history argument of [transfer (5)](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#certifying-the-history) now applies to all $h$ positions. For clarity, at $(s,t)$ the proof still certifies $H=1$ and every factor. Induct on $i$. If $`u_i(x)=1`$, then the smaller word $s$ with the same preceding history also gives $`g_i=0`$. If $`u_i(x)=0`$, then $`t_i=0`$ and its factor certifies $`g_i(s,t_{\lt i})=1`$. Raising the formal inputs to the actual preceding history at $s$ preserves that one. Thus $u(s)=u(x)$, and $H(s,u(s))=1$. This proof lies in (3). Raising a suffix of formal bits to one preserves enablement. This proves coverage.

Conversely consider **any** enabled proof in (3) after raising the suffix. The identical induction through just $`i\lt k`$ gives $`u_{\lt k}(s)=u_{\lt k}(x)`$. It uses no suffix flag, since no such flag feeds an earlier NOT. Hence (1) and $f(s)=1$ give $f(x)=1$. There is no need to certify consistency of the deleted flags of this particular proof. The same language works for every $k$ satisfying (1). For increasing $f$ the test with (3) even works at $k=0$. To use the retained prefix more economically one can seek a **different** language sound and covering only at the specified $k$.

## What gets paid

Any single proof language giving exactly $f$ under this evaluation suffices. Use one table per physical gate as in [the row and column rules](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/transfer.md#two-kinds-of-table). All consumers of a gate share the chosen table. A row gate has row children. A column AND with two column children tests products of prime columns. Let $`w\ge1`$ bound the chosen widths and $`t_{\rm miss}`$ count failed parent queries at such products, once per gate and prime parent column. Write $`M_w=\binom{w}{\lfloor w/2\rfloor}`$. Applying [the repair rule (14)](https://github.com/amcnamara/research-complexity/blob/d0df0b59d09178c47b79b656cfde1475f31d56b6/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-common-wire/price.md) to the table computation alone gives

```math
B_k(f)\ \le\ B_{\rm pre}+ b(w^2+w^3)+ C t_{\rm miss} M_w,\qquad B_{\rm pre}\le B. \qquad (4)
```

Here $`B_k`$ is the binary minimum over all redesigns with at most $k$ NOTs, $`B_{\rm pre}`$ pays for the actual positive ancestors of the retained NOTs, and $C$ is an absolute constant. The output is the root query itself. All leaves and all uses of a retained wire are shared. This construction charges any separate gates for generating the prefix and for the tables, even when they could coincide. Choosing different physical proof producers requires charging their actual $b$ and proving the same soundness and coverage. This is one use of the table compiler, with no factor for the number of suffix assignments.

**Consequence.** At $h=2p$ and $k=p$ for $`p=\lfloor\log_2\log_2 N\rfloor`$, use [the reviewed HOST language](https://github.com/amcnamara/research-complexity/blob/e01b75a2b5c729205a7c7b29f0e980a2262d03b3/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-uniform/review.md) under its external premises. Put $`K=2^p`$. The minimum target size is $`N^{\Theta(K/(p+1))}`$ at every large length. Up to the $p$ NOTs and two constants this is the binary minimum. Thus for **every** polynomial-size source implementing this bit, every retained prefix and every joint certificate with polynomial $b$, necessarily

```math
b(w^2+w^3)+ C t_{\rm miss} M_w\ \ge\ N^{\Omega(K/(p+1))}.
```

Here and below polynomial bounds have fixed degrees. If no query fails then $`w\ge N^{\Omega(K/(p+1))}`$. Even with repairs, $`t_{\rm miss}\le bw`$ implies $`w=\Omega(K\log N/(p+1))`$. In particular uniformly logarithmic joint width would be too small, even if every eligible column needed repair. For the specific support language (3), (4) can be tested against the positive minimum by taking $k=0$. The bound at $k=p$ also covers other languages that work only with those retained NOTs.

## Two distinctions

* **The deleted factors matter.** On one raw bit $x$, let $`u_0=\neg x`$, $`u_1=\neg u_0`$ and $`H=z_1`$. Delete both NOTs. Omitting the factor $`z_0\lor x`$ leaves no raw input in the producer. Even an arbitrary language cannot recover $x$. With that factor the proof taking $x$ has raw support one and is enabled precisely when needed.
* **Separate witnesses need not be common.** On the producer $`x\lor x`$ with different tags, the language selecting only the left proof and that selecting only the right proof each compute $x$ at width one. Their intersection accepts nothing. An argument combining stage languages must justify its output semantics. This example only rejects the intersection rule.

Finally, if arbitrary positive producers on $`(x,u_{\lt k})`$ are admitted, any positive realization on those wires can serve as its own producer with the all-proofs language, width one and no failures. Conversely the tables in (4) build just such a realization. The least total price with freely chosen producers, including their binary gates and the retained prefix, therefore measures that positive realization cost up to absolute factors and unit overhead. The useful content of (2) is that a specified original-size producer always exists. Small compatible tables for it are an additional hypothesis.
