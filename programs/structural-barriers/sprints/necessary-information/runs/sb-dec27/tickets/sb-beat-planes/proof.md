# Sharing excluded letters beats the plane rate

**Candidate theorem.** For the [pinned four-direction problem](https://github.com/amcnamara/research-complexity/blob/7908c4cca50c1baf0ec2891f0f1485e51e246716/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-directions/proof.md) there are protocols with

```math
b=0,\qquad \limsup_{D\to\infty}q/h\le d=0.55199\lt 2^{-6/7}.
\qquad (1)
```

At most three intervals of $`O(D^2)`$ supplier bits suffice for each request. The intervals can be chosen from the public tape and request alone. The [one-interval lower bound](https://github.com/amcnamara/research-complexity/blob/aae99be6696798671b207dc0ce2d59ca3be3a11d/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/one_interval.md) therefore separates two access models if that bound holds. The construction here is independent of the lower bound.

For clarity, $D$ tends to infinity through primes, $`h=D^3`$ and the rows are $`(v,z)=(x,y,z)\in\mathbb F_D^3`$. The requests are singletons, lines of slopes $`j=1,2,3`$ inside horizontal layers, and vertical lines. The supplier sees any word $`X\in[h]^h`$ and sends $h$ bits to the observer before demand. The observer also sees the request and a binary table on the letters. The reader gets the request, its addressed letters and a fixed report of $q$ bits including control. Computation and descriptions are free. For each fixed word, table and request the independent public coins must give probability at least $2/3$ of answering the entire request correctly.

## Idea

Use a list of letters for each layer. Select some vertical planes, called strips below. Each strip also gets a set of letters **excluded** everywhere in the strip. A horizontal line inside a selected strip can discard those letters from its layer list. All such lines of the same layer spend the freed space on the **same** extra letters. Where three strips meet, every horizontal demand through the point can use this larger choice.

The exclusions have a cost. The same sets also shrink the alphabet that each selected vertical has to cover. These two costs cancel exactly to leading order, even on a vertical in three strips. The gain at the triple intersections remains.

## Geometry and coverage

All decimals in the parameters are exact. Set

```math
p=0.05822,\qquad t=0.40017,\qquad b_0=0.16645,\qquad
e=1/6,\qquad s=1-e=5/6.
```

Use public choice A with probability $t$ and choice B otherwise. In A translate the base plane uniformly at random. In the translated coordinates use three labels

```math
w_1=y-x,\qquad w_2=-2(y-2x),\qquad w_3=y-3x.
```

Each is constant on its own slope. Any pair is a bijective coordinate system for large primes and $`w_1+w_2+w_3=0`$. Put $`M=\lfloor pD/2\rfloor`$ and select the strips $`w_j=r`$ for $`-M\le r\le M`$, each including all heights. Let $`k(v)`$ be the number of selected strips at $v$, $U$ the set of base points with $`k(v)\ge1`$, and $G$ the set with $`k(v)=3`$. Write $`a_D=|U|/D^2`$ and $`c_D=|G|/D^2`$. We have

```math
\begin{aligned}
p_D&=(2M+1)/D,\\[0pt]
c_D&=(3M^2+3M+1)/D^2\longrightarrow c=3p^2/4=0.0025421763,\\[0pt]
a_D&=3p_D-3p_D^2+c_D\longrightarrow a=0.1670334711 .
\end{aligned}
\qquad (2)
```

Indeed $`3M\lt D`$, so three selected labels sum to zero as ordinary integers. For a fixed first one $r$ there are $`2M+1-|r|`$ second labels that work. Inclusion–exclusion now gives the union size.

In A serve all horizontal requests and the verticals at $U$. In B choose one slope uniformly and use all $D$ parallel vertical planes of that slope, together with $`\lceil b_0D\rceil`$ uniformly chosen distinct horizontal layers. Serve each line contained in one of these planes or layers. Both choices serve all singletons. Uniform translation gives every vertical the same probability in A. In B a horizontal line is served if its slope was selected or its layer chosen. Thus the limiting coverage probabilities, before encoding failures, satisfy

```math
\begin{aligned}
P_V&=1-t(1-a)\gt 2/3+0.000005,\\[0pt]
P_H&=1-\tfrac23(1-t)(1-b_0)\gt 2/3+0.000005.
\end{aligned}
\qquad (3)
```

## Fixed fields and random names

Write $`L=\log_2(1/d)`$, $`J=\log_2(1/s)`$, and $`B=\log_2(1+e)`$. We use separate public arrays of independent candidates. If conditions on the fixed word are met by a candidate with probability at least $`2^{-w}`$, allocate a field of

```math
n(w)=\lceil w+3\log_2 h\rceil
```

bits and take the first successful index among $`2^{n(w)}`$ candidates. The chance of failure is at most $`\exp(-h^3)`$. All field boundaries, array laws and weights $w$ are fixed by geometry and size alone. A failed search can use index zero and count the whole tape as a failure. No failure bit is needed. For a fixed word, conditional on finding an index, the selected candidate has the underlying law conditioned on the required entries. This follows by summing over the possible first success. It also holds after conditioning on earlier stages when using fresh arrays.

### The three types of fields in choice A

**Strip exclusions.** In each selected strip $T$ find a set $`F_T`$ avoiding all letters used by the word in that strip. In a candidate each letter enters $`F_T`$ independently with probability $e$. There are at most $`D^2`$ distinct required letters, so use $`w=D^2J`$. The choices are independent across strips. Upon success, the entries on required letters are zero and all other entries remain independent with their original probabilities.

**Layer names.** At each height $z$ find two disjoint sets $`A_z,E_z`$ by a single index. Independently per letter, assign it to the base set $`A_z`$ with probability $d$, to the extension $`E_z`$ with probability $de$ and otherwise to neither. Require words at $`v\notin G`$ to belong to $`A_z`$ and those at $`v\in G`$ to belong to $`A_z\cup E_z`$. Use

```math
w=D^2(L-c_D B).
\qquad (4)
```

Indeed the probability of success is at least $`d^{D^2-|G|}(d(1+e))^{|G|}`$. For a repeated letter its requirements are nested, so the probability of meeting all of them is the smallest corresponding probability, at least their product. This search is independent of the strip searches.

For a horizontal request in a selected strip $T$ of its own slope use

```math
(A_z\setminus F_T)\cup E_z.
\qquad (5)
```

Otherwise use $`A_z`$. A point off $G$ has its letter in the base set, and no selected strip through it excludes that letter. A point in $G$ is on a selected strip of every slope, so all three lines can also use its extension. For a singleton use the rule for the horizontal line of slope one through that row.

**Vertical names.** At each $`v\in U`$ form the allowed alphabet

```math
C_v=[h]\setminus\bigcup_{T\ni v}F_T.
```

A candidate includes each allowed letter independently with probability $`d/s^{k(v)}`$. Equivalently use independent uniform public priorities and a threshold on $`C_v`$. This is feasible because $`d\lt s^3`$. The vertical's letters all lie in $`C_v`$ on strip success. There are at most $D$ distinct letters, so use

```math
w=D\big(L-k(v)J\big).
\qquad (6)
```

Fresh arrays for these searches are independent of earlier choices. Their success guarantee holds for every admissible earlier outcome.

### List lengths after choosing names

It is important to check lengths **after** all forced entries. Use the cap $`\ell=\lceil dh+6D^2\rceil`$. For each base set, each expression (5) and each $`C_v`$ the unforced membership indicators are independent across letters. They have probabilities $d$, $`ds+de=d`$ and $`s^{k(v)}`$ respectively. At most $`D^2`$, $`2D^2`$ and $`3D^2`$ entries respectively can be affected by the word. The bounds allow every affected entry to be included.

For a precise order, first condition only on the strip and layer searches succeeding. The probability of any base or horizontal list above $`\ell`$, or any $`C_v`$ above $`s^{k(v)}h+4D^2`$, is $o(1)$ by Hoeffding with deviation $`D^2`$ and a union bound over $`O(D^2)`$ sets. In each bound the failure probability per list is at most $`\exp(-2D^4/h)`$.

Now fix any successful earlier choices with these size bounds. Conditional on finding a vertical name, at most $D$ entries are forced. The other allowed entries retain independent inclusion with probability $`d/s^{k(v)}\le1`$. The expected size is at most $`dh+4D^2+D`$. The same deviation bound gives the claimed cap simultaneously except with probability $o(1)$. This order of conditioning avoids assuming that later success leaves the earlier law invariant. All failure bounds are uniform in the word and the chosen geometry.

### Cost and access

Count the strip bits before rounding and search overhead. Their contribution is $`D^2 J`$ per strip. The negative term in (6) sums to its exact opposite since every strip contains $D$ base points. Thus the combined strip and vertical cost is $`a_D h L`$. Adding (4) gives

```math
\frac{\text{private bits in A}}h
=(1+a_D)L-c_D B+O(D^2\log h/h).
\qquad (7)
```

Store each layer name separately. Assign each vertical name to its first incident strip in fixed order. Give each strip one field containing its exclusion name followed by its assigned vertical names. Each strip has at most $D$ verticals, so each field is $`O(D^2)`$ bits. An ordinary horizontal line uses one layer field. A selected one uses a layer field and a strip field. Each served vertical reads the fields of its at most three incident strips, including its vertical name. A request can determine all these addresses without any message bits.

## Choice B and the report

In B find one ordinary list for each chosen plane or layer by including letters independently with probability $d$, requiring every letter of the word on it. Use $`w=D^2L`$ per plane or layer. The same bounds on searches and lengths apply, including repetitions. Store names separately and use the first containing block in fixed order. A singleton can always use its chosen slope's plane. One field suffices. The cost is

```math
\frac{\text{private bits in B}}h
=\left(1+\frac{\lceil b_0D\rceil}D\right)L+O(D\log h/h).
\qquad (8)
```

Both limiting costs are strictly below one, separately. In fact

```math
(1+a)L-cB\lt0.999917,\qquad
(1+b_0)L\lt0.999982.
\qquad (9)
```

One way to verify the numerical inequalities is to bound each of $`\ln(1/d),\ln(7/6),\ln 2`$ using $`z=(x-1)/(x+1)`$ and

```math
0\le\ln x-2\sum_{j=0}^{11}\frac{z^{2j+1}}{2j+1}
\le\frac{2z^{25}}{25(1-z^2)}
\qquad (x\ge1).
```

This follows by integrating the geometric series for $`2/(1-z^2)`$. In particular $`0.857285\lt L\lt0.857287`$ and $`B\gt0.222392`$. The strict comparison in (1) also follows from $`2^6d^7\lt1`$. Equations (7)–(9) permit padding to exactly $h$ bits for all sufficiently large sizes.

For the fixed report use the [parent's common table array](https://github.com/amcnamara/research-complexity/blob/7908c4cca50c1baf0ec2891f0f1485e51e246716/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-four-directions/proof.md#upper-bound-by-two-types-of-planes). Fix $`2^q`$ tables with

```math
q=\ell+\lceil\log_2(1+h\ln 3)\rceil
```

such that every partial assignment on at most $`\ell`$ letters extends to one of them. Uniform random tables give failure probability at most $`3^h\exp(-2^{q-\ell})\lt1`$ by a union bound. The observer sends the name of a table agreeing with the input on its selected list, using a default name for an unserved request or an oversized list. The reader evaluates this table on all addressed letters. This includes all control in $q$ bits. The observer need never inspect other fields to learn whether a search failed.

Whenever the intended coverage event holds and the construction succeeds, every answer is right for **every** table. The chance of a search or size failure is $o(1)$ for each fixed input, including every word with repetitions. The strict margins in (3) absorb both these failures and finite rounding. Singleton coverage tends to one. Use the full table on finitely many initial sizes if necessary. Since $`q/h\to d`$, this proves (1).
