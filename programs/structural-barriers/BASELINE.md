# When two cheap messages cannot be used in sequence

**Opening hand argument, 27 December 2026 UTC.** Candidate for independent review. Priority unresolved. [Finite tests](control.py) · [Closest results](LITERATURE.md) · [Obligations](OBLIGATIONS.md)

Suppose a supplier knows which questions might be asked. An observer then sees data. The final reader knows the actual question but receives only the observer's report. Can the supplier compress its description enough to let the observer prepare a short report? This is a statement about all deterministic implementations with this access order. Nothing charges local computation.

## Contract

All alphabets are finite and nonempty. A partial Boolean function $f(x,y,z)$ is required on exactly the triples satisfying

```math
P(x,z)\land Q(y,z),\qquad
P=\bigcup_{i=1}^{r} A_i\times C_i.
```

The rectangles are complete and need not be disjoint. The description, including $Q$, is public. Use fixed binary lengths, padding, and base-two logs. Require zero error on legal inputs. The two separate cuts have codes

```math
f(x,y,z)=D_1(\alpha(x),y,z)=D_2(\beta(x,y),z),
\quad |\alpha|=a,\quad|\beta|=b.
```

Here $a\ge0$, $b\ge1$ and $r\ge1$ are integers. Only the next recipient sees each message. A single chain must have

```math
f(x,y,z)=D(B(A(x),y),z).
```

Write $p,q$ for the respective lengths of $A,B$. Count the larger length, in **bits**. No shared transcript, interaction, charged codebook or uniform generation requirement. In particular the observer cannot consult $x$ again.

**Candidate bound.** There exists a chain with

```math
p\le a+48\sqrt{rb},\qquad
q\le a+b+48\sqrt{rb}.
```

For every $h\ge2$ and $b\ge1$ there is a family with $r=bh^2$, optimal separate lengths $0,b$, and $`\max(p,q)\ge bh/2`$. The lower family still works with disjoint rectangles. Thus the excess can be of square-root order for fixed $b$ as $r$ grows. The constants in the upper estimate are deliberately loose.

## Why the upper bound holds

Within each value of $\alpha$ group inputs into classes. Each final class $G$ will have a short public list of representatives $x_i$ with that same value of $\alpha$. They need not lie in $G$. Write $`S(x)=\{i:x\in A_i\}`$. Require

```math
\bigcup_{x\in G}S(x)\subseteq\bigcup_i S(x_i).
```

Send the first code and a class identifier. The observer repeats that header and sends $\beta(x_i,y)$ for each representative in public order. Given $z$, the reader chooses the first representative satisfying $P(x_i,z)$ and applies $D_2$ to that entry. A legal triple guarantees a choice. Since $Q(y,z)$ is unchanged, the representative triple is also legal. Its answer agrees by $D_1$. A default bit suffices off the promise. No index of a representative depending on $y$ needs to be transmitted.

If $b\ge r$, use the entire incidence mask and one representative with that mask. Then $p=a+r$ and $q=a+r+b$. Otherwise pad $r,b$ up to the next powers of four $R_0,B_0$ respectively, allowing equality. Padded rectangles are empty. At a node maintain a public universe of size $R$ covering all indices still needed by that class. Initially $R=R_0$. Apply these steps in the order given.

1. When $R\le4B_0$, record the exact residual mask in $R$ bits. Use one final representative per nonempty child class with that mask.
2. Otherwise set $`k=\sqrt{RB_0}`$. While any input in the class covers at least $k$ remaining indices, take it as a representative and remove all indices it covers. This makes at most $R/k$ choices. Use a fixed public tie order. The choices depend only on the class and the public universe.
3. Divide the remaining universe, padded back to $R$, into $4k$ equal buckets. This is integral because $R/B_0$ is a power of four at least 16. Each remaining mask hits fewer than $k$ buckets. Record the hit buckets in $4k$ bits. Extend that set deterministically to exactly $k$ buckets. Recurse in their union of size $R/4$, retaining the earlier representatives. Removed indices stay covered, even if padding brings back a slot.

The class identifier is the concatenation of these masks. All lengths are public. Each path covers its class by induction. Let $R_j=R_0/4^j$ before termination. The nonterminal masks cost at most $`8\sqrt{R_0B_0}`$ bits by the geometric series. The last mask costs at most $`4B_0\le4\sqrt{R_0B_0}`$. At most $`2\sqrt{R_0/B_0}+1`$ representatives are used. The bound on $p$ follows from $R_0\lt4r$ and $B_0\lt4b$. For $q$ use the sharper terminal estimate $`R_{\rm last}\le2\sqrt{R_0B_0}`$ since $`R_{\rm last}\le4B_0`$ and $`R_{\rm last}\le R_0`$. The header beyond $a$ and all nonterminal entries together cost at most $`12\sqrt{R_0B_0}`$ since $b\le B_0$. Allow another $b$ bits for the terminal entry. Shorter paths of representative lists can be padded. This proves both bounds.

## A family attaining the scale

Let $t=bh$. Use $`[m]=\{1,\ldots,m\}`$. The supplier has $x\in[h]^t$. The observer sees a row $u\in[t]$ and a table $V$ of $h$ freely chosen $b$-bit strings. The reader gets $z=(u',i,j)$ with $u'\in[t],i\in[h],j\in[b]$. The promise is $`x_{u'}=i`$ and $u=u'$. Return bit $V_i[j]$.

* For each $(u',i)$ one rectangle pairs the words having that entry with questions having those first two coordinates. There are $th$ disjoint rectangles. Any cover needs at least $t(h-1)$ rectangles. For each row and value below $h$ take the word with just that entry changed from the constant $h$ word, paired with its own question at $j=1$. Cross pairs fail, so a rectangle cannot contain two such entries.
* Knowing $y,z$ suffices. Knowing $x,y$ the sender can transmit $`V_{x_u}`$, and varying that row through all strings for fixed $x,u$ forces all $b$ bits because every $j$ is allowed.
* In any chain some first message has a fiber $F$ of at least $`h^t2^{-p}`$ words. Write $`I_u=\{x_u:x\in F\}`$. Since $`|F|\le\prod_u|I_u|`$, some $`|I_u|\ge h2^{-p/t}`$. For this $u$ the second message must distinguish all assignments to the rows in $I_u$. Indeed a differing bit has a witness $x\in F$ selecting that row and a legal reader question. Thus $`q\ge bh2^{-p/t}`$. Either $p\ge t$ or $q\ge bh/2$.

**Matched easy control.** Keep the same domain and separate costs but return $V_1[j]$. Now $p=0,q=b$ suffice. A theorem using only the two cut costs and the domain cannot predict the optimum for each instance. The upper estimate above is a worst-case statement.

## Why the support factorization matters

Replace the domain by $x_u=v_i$, where $x,v$ are arbitrary binary words of length $n$, the observer has $(u,v)$ and the reader has $i$. Return their common bit. The separate lengths are zero and one. The domain across $x$ versus $(u,v,i)$ is a union of $2n$ rectangles indexed by $(u,x_u)$. It need not factor as required above. For fixed $i$ the admissible pairs are not a product.

Here $p\ge n$ or $q\ge n$. If a first message merges two different words, fix a differing position $u$. For every $v,i$ one of those words makes the triple legal. The reader must therefore recover every bit of every $v$ from the second message. This elementary deterministic control is **Chained Index** with two strings. [Sundaresan, Theorem 3](https://doi.org/10.4230/LIPIcs.ITCS.2025.89) gives a much stronger randomized lower bound. Do not count this separation as new.

## Limits of the comparison

The argument controls information at two named boundaries with free local transformations. It prices neither the transformation circuitry nor motion between cells. Encoding the three inputs as three atomic stream items is a restatement of the same model. A transfer to bit streams must pay for all internal cuts. An unrestricted computation may change order, wire around the boundary, or exploit another valid answer. No decision lower bound for arbitrary circuits, priority claim or independent proof follows.
