# Simulating a selector without knowing the flips

For any even size compare the [hidden matching experiment](prediction.md) with independent flips at the same crossover. In the independent model omit the matching. In either direction a protocol of pointwise error at most $e$ can be run in the other model at error at most

```math
e+\sqrt{d/n}\le e+\sqrt{3/(2n)}, \qquad (5)
```

where $d$ is the divergence in [equation (1)](transport.md). It uses the same report length, menu bound and maximum path budget. The cost of the coupling is paid only in error. This applies at every fixed width and crossover in the experiment, with no requirement that the selector operate separately on the ladders.

Call the experiment actually available **real** and the protocol to be run **virtual**. Either may be the hidden one. Use independent extra coins on the public tape. The original maps ignore these coins except for the explicit input and output transformations below.

## First list and commitment

For every given word, permute the ladder labels uniformly and XOR every site with an independent uniform bit. The transformed word is uniform independently of the permutation. We can read this word through the physical experiment. Undo the permutation on each read address, then XOR the reply by the mask bit or the two mask bits' parity. Apply the same change to the early and late parities. Noise is unchanged, and a uniform hidden matching in the new labels remains uniform independently of the permutation.

Use the virtual protocol's actual first list and menu, relabelled as above. Fix its original coins. At the first stage observe the real transformed record vector. Sample the virtual first records from the first-stage coupling in [equation (4)](transport.md), conditional on the real records. Run the virtual selector on these sampled records and its original coins. Commit to **exactly that list** and take all its reads. The coupling needs only the distribution of first records, specified by the known experiment, tape and uniform prior. It does not consume a late bit.

The menu depends only on the original tape and the permutation. No second list is edited after commitment, even on ladders whose first records differ. The sampled virtual first record lies in its protocol's support. At every real path the entire paid cost is the cost on a permitted virtual path. Unused replies still count. Empty lists need no exception. One can restrict finite conditional samplers to their positive support, with arbitrary allowed choices on null input branches.

## After commitment

The XOR of each real early hint and its now exact top parity gives the real flip. Because the virtual first record was sampled only from the real first record, the real flip distribution given both first records is still its own conditional law. This is precisely the marginal of the second-stage coupling. Sample the virtual flip vector from that coupling conditional on both first records and the real flips. This works in **both directions**, including when a real product sample has odd weight.

The matching itself is needed only in the hidden experiment. Given the flip vector, every compatible matching has the same probability. Indeed, for weight $`2k`$ its flip likelihood is $`p^k(1-p)^{n/2-k}`$, and all incompatible matchings have zero likelihood. The matching is then conditionally independent of the words and all paid observations. Ignore a real matching. If the virtual experiment is hidden, independently draw a uniform compatible matching now, by pairing within each of the two flip classes. This recovers its exact joint law with the virtual data. In particular the calculation does **not** condition the preselection experiment on the eventual matching.

## Why the observer can supply the rest of the virtual data

Given the real first records and flips, the transformed true words have independent conditional laws across ladders. The local law for first record $a$ and flip $f$ on ladder $i$ is

```math
\pi_i(z\mid a,f)\ \propto\space
2^{-2B}\mathbf 1\{h(a)=P_i(z)\oplus f\}
\prod_{\ell\in \mathcal L_i}
\Pr(\text{paid reply }a_\ell\mid z).
\qquad (6)
```

Here $`\mathcal L_i`$ indexes first paid occurrences, $`h(a)`$ is the hint, and $`P_i(z)`$ is the top endpoint XOR. These local laws agree in both models. The coupling samplers use no additional information about the real word. In this calculation the mask is integrated out. After transforming the observations, the simulation kernels and the virtual protocol ignore the mask and permutation. Thus their extra conditioning leaves the product posterior (6) intact. The selected list is fixed given the two first vectors and the original tape.

* On each ladder where both records and flips agree, use the **actual** transformed second replies and the two exact row parities. In the probability space take its virtual word equal to the real transformed word. The observer never needs to see that word.
* Else independently draw a fresh virtual word from (6) for that ladder's virtual data. Compute its late parities, and simulate all its already purchased second occurrences with fresh independent noise. Discard the corresponding actual replies.

Conditional on both first vectors and both flip vectors, the resulting virtual words have the product of the correct virtual local posteriors. That product depends only on the virtual data. Fresh second noise is independent on retained and resampled ladders alike. Consequently the virtual protocol sees exactly its own joint experiment for an independent uniform word. This includes any dependence of the requested list on the entire first vector. It holds for an arbitrary global encoder.

## Pointwise guarantee for the single report

Send the one virtual report, unchanged. For the requested late site the reader uses the corresponding permuted index, applies the virtual decoder and removes the site's mask. Neither the changed set nor the matching is sent. For a fixed original word and site the virtual error has probability at most $e$, by averaging the pointwise guarantee for the virtual word. More precisely, conditional on each permutation the virtual experiment still has the uniform-word law, with a fixed virtual query.

The entire changed set in virtual labels is independent of which ladder the fixed real query maps to, since the transformed experiment and the sampling rules in these labels have the same law for every permutation. That ladder is uniform. Its probability of being charged is $`\mathbb E U/n\le\sqrt{d/n}`$. If uncharged its queried bit agrees with the virtual bit. A union bound proves (5), with no need to permute rows or columns. A bound on **average** bit error alone without this symmetry argument would not meet the pointwise requirement.
