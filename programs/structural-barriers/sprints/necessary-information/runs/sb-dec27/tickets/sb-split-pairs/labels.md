# Put the endpoint set first

The two schemes below disclose **the same edges by the time of selection**. Only their first messages differ in what the observer can infer. The matching remains unknown outside those edges until commitment. The [assignment](prediction.md) permits any joint channel from the matching, including each deterministic code below.

Let $`8\mid n`$, $`h=n/8`$, $`k=2h`$, and

```math
C=2^{\lfloor h\log_2 n\rfloor},\qquad
A=\prod_{i=0}^{h-1}(n-2i-1),\qquad
B_*=\prod_{i=h}^{k-1}(n-2i-1),\qquad
N=A B_* . \qquad (1)
```

Write $D$ for the record of the first $k$ pairs obtained by matching the least remaining vertex to its actual partner, and deleting the two. Every such record extends to a complete matching. Each step needs just the partner's rank among the remaining choices. Hence $N$ is the number of distinct records, each of the $A$ possible first halves has exactly $`B_*`$ continuations, and the residual perfect matching is uniform after either half or both halves are specified in order. This follows by counting completions on the remaining vertices.

## Rounding in the direct control

The first label needs $A$ values. The second needs $`B_*`$ values since the observer knows the first half. The same index can be reused after every first half. If either range exceeds $C$, disclosing those pairs exactly at the prescribed time is impossible, even using independent randomization.

Using $`1-u\le\exp(-u)`$ and summing odd integers,

```math
B_*\le A\le n^h\exp(-n/64),\qquad
N\le n^{2h}\exp(-n/16),\qquad C\gt n^h/2 . \qquad (2)
```

Thus both direct labels fit from $`n=48`$ on. The [integer check](control.py) gives the smaller cases.

| $n$ | $C$ | $A$ | $`B_*`$ |
|---:|---:|---:|---:|
| $8$ | $8$ | $7$ | $5$ |
| $16$ | $256$ | $195$ | $99$ |
| $24$ | $8192$ | $9177$ | $3315$ |
| $32$ | $1048576$ | $606825$ | $156009$ |
| $40$ | $67108864$ | $51666615$ | $9454725$ |

**At $`n=24`$ the direct control is infeasible.** We leave its optimum undefined there. All sufficiently large admissible sizes satisfy both floors, so this exception has no effect on the comparison.

## A finite rule for two descriptions

Let $D$ be a finite record. Require a function $`S(D)`$ to be known from the first label and $D$ to be recovered from both. Let $`f_S`$ be the number of records with value $S$. If the late alphabet has size $C$, the minimum early alphabet size is

```math
P=\sum_{S:f_S\gt0}\left\lceil f_S/C\right\rceil
\le \#\{S:f_S\gt0\}+\frac{\sum_S f_S}{C}. \qquad (3)
```

Each early value determines $S$ and can support at most $C$ records. Conversely order the records in each class and cut into groups of at most $C$. Send the global group number early and the position within the group late. The early number can carry partner information as well as membership. The late number has meaning relative to it. This is a single joint code. Nothing is conditioned on paid replies or actual flips. Independent randomization cannot defeat the lower bound since for each record some pair of labels must work and incompatible records cannot share that pair.

## The same direct edges with all endpoints known before design

Use $`S(D)`$ equal to the $`2k`$ endpoints in the direct record. Every possible $S$ contains the first $k$ vertices, since the least unmatched vertex increases at each step. Conversely, pair the first $k$ bijectively with any $k$ further vertices to realize each such set. There are $`G=\binom{3k}{k}`$ classes.

For a more explicit count let $r$ be the initial run of vertices in $S$, ending just before its first missing vertex. Necessarily $`k\le r\le2k`$. A pairing of $S$ is a valid direct record precisely when every one of its pairs touches this run. Otherwise an outside vertex must be processed before that record finishes. Conversely if every pair touches the run, the least remaining vertex stays inside it until all those pairs are processed. Match the $`2k-r`$ later members injectively into the run, then match the remaining $`2(r-k)`$ run vertices arbitrarily. This gives the record count per class and the number of classes at each $r$,

```math
f(r)=\frac{r!}{2^{r-k}(r-k)!},\qquad
g(r)=\binom{n-r-1}{2k-r},\qquad
P=\sum_{r=k}^{2k}g(r)\left\lceil f(r)/C\right\rceil . \qquad (4)
```

In particular $`\sum_r g(r) f(r)=N`$. For the large-size bound use the term with $k$ successes in a binomial law on $`3k`$ trials at probability $`1/3`$ to obtain $`G\le(27/4)^k`$. By (2) and (3),

```math
\frac PC\le\frac GC+\frac N{C^2}
\le 2\left(\frac{729}{16n}\right)^{n/8}+4\exp(-n/16)\lt1
\qquad(n\ge64). \qquad (5)
```

Indeed $`729/1024\lt3/4`$, $`(3/4)^8\lt1/8`$ and $`\exp(4)\gt16`$. Direct evaluation of (4) checks the remaining sizes.

| $n$ | Endpoint sets $G$ | Early values $P$ | Fits $C$ |
|---:|---:|---:|---|
| $8$ | $15$ | $15$ | No |
| $16$ | $495$ | $495$ | No |
| $24$ | $18564$ | $18655$ | No |
| $32$ | $735471$ | $740316$ | Yes |
| $40$ | $30045015$ | $31514164$ | Yes |
| $48$ | $1251677700$ | $1506308140$ | Yes |
| $56$ | $52860229080$ | $77420326557$ | Yes |

Hence **every allowed size from $32$ on** admits the reorganization with no lost pairs and no failure event. At $`n=8`$, even though $`N=35\le C^2=64`$, the $15$ possible endpoint sets alone already exceed $C$. This refutes using the combined range test as sufficient at finite size. The impossibility here concerns preserving the specific direct record and revealing all its endpoints early. Other records at those small sizes are unrestricted.

For every size where the code fits, the pair of labels and $D$ determine each other. Thus the observation after the second label has exactly the same matching information as direct disclosure. The labels do not have to be independent. Neither the group number nor the later position is sent to the reader.
