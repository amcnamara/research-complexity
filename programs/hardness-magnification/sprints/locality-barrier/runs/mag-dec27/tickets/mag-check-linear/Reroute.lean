import Mathlib.Data.Finset.Max
import Mathlib.Data.Fintype.Card

/-!
For one corner, index the entries into opposite-type trees by I. The leaves
of each entry subtree are L i. The original path from i ends at old i.
The review derives the leaf-set and path hypotheses from the two traces.
-/

namespace LinearReview

open Finset

variable {I W : Type*} [Fintype I] [DecidableEq W]

/-- A common set of old ordinary endpoints can be avoided by every entry.
A new path can end at an exceptional wire only if it was an old endpoint. -/
theorem avoidOld (L : I → Finset W) (old : I → W) (cut : Finset W)
    (many : ∀ i, 1 < (L i).card)
    (inside : ∀ i, old i ∈ L i)
    (inj : Function.Injective old)
    (nested : ∀ i j w, w ∈ L i → w ∈ L j → L i ⊆ L j ∨ L j ⊆ L i)
    (paths : ∀ i j, i ≠ j → old j ∈ L i → L j ⊂ L i) :
    ∃ avoid : Finset W,
      Fintype.card I ≤ avoid.card + 2 * cut.card ∧
      (∀ w ∈ avoid, w ∈ univ.image old ∧ w ∉ cut) ∧
      (∀ i, ∃ w ∈ L i, w ∉ avoid ∧ (w ∈ cut → w ∈ univ.image old)) := by
  classical
  let bottom (j : I) := ∀ k, ¬ L k ⊂ L j
  have minimal (i : I) : ∃ j, L j ⊆ L i ∧ bottom j := by
    let candidates := univ.filter (fun k => L k ⊆ L i)
    have ne : candidates.Nonempty := ⟨i, mem_filter.mpr ⟨mem_univ _, Subset.rfl⟩⟩
    obtain ⟨j, hj, hsmall⟩ := exists_min_image candidates (fun k => (L k).card) ne
    have sub := (mem_filter.mp hj).2
    refine ⟨j, sub, fun k hlt => ?_⟩
    have hk : k ∈ candidates := mem_filter.mpr
      ⟨mem_univ _, Subset.trans (ssubset_def.mp hlt).1 sub⟩
    exact (not_lt_of_ge (hsmall k hk)) (card_lt_card hlt)
  choose alt hmem hdiff using fun i => exists_mem_ne (many i) (old i)
  let keep := univ.filter (fun j => bottom j ∧ alt j ∈ cut)
  have small : keep.card ≤ cut.card := by
    refine card_le_card_of_injOn alt (fun j hj => (mem_filter.mp hj).2.2) ?_
    intro i hi j hj he
    by_cases eq : i = j
    · exact eq
    have bi := (mem_filter.mp hi).2.1
    have bj := (mem_filter.mp hj).2.1
    rcases nested i j (alt i) (hmem i) (he.symm ▸ hmem j) with hij | hji
    · exact False.elim (bj i (paths j i (Ne.symm eq) (hij (inside i))))
    · exact False.elim (bi j (paths i j eq (hji (inside j))))
  let allowed := cut ∪ keep.image old
  let avoid := univ.image old \ allowed
  refine ⟨avoid, ?_, ?_, ?_⟩
  · have h := le_card_sdiff allowed (univ.image old)
    rw [card_image_of_injective _ inj, card_univ] at h
    have ha : allowed.card ≤ cut.card + cut.card :=
      (card_union_le _ _).trans (Nat.add_le_add_left (card_image_le.trans small) _)
    change Fintype.card I - allowed.card ≤ avoid.card at h
    omega
  · intro w hw
    exact ⟨(mem_sdiff.mp hw).1, fun hc => (mem_sdiff.mp hw).2 (mem_union_left _ hc)⟩
  · intro i
    obtain ⟨j, sub, bot⟩ := minimal i
    by_cases hc : alt j ∈ cut
    · have hk : j ∈ keep := mem_filter.mpr ⟨mem_univ _, bot, hc⟩
      have ha : old j ∈ allowed := mem_union_right _ (mem_image_of_mem old hk)
      exact ⟨old j, sub (inside j), fun h => (mem_sdiff.mp h).2 ha,
        fun _ => mem_image_of_mem old (mem_univ _)⟩
    · refine ⟨alt j, sub (hmem j), ?_, fun h => (hc h).elim⟩
      intro h
      obtain ⟨k, _, eq⟩ := mem_image.mp (mem_sdiff.mp h).1
      by_cases same : j = k
      · exact hdiff j (eq.symm.trans (congrArg old same.symm))
      · exact bot k (paths j k same (eq.symm ▸ hmem j))

/-- Finite range needed to lower bound the two-flip denominator, after
clearing the positive factors. -/
theorem sphereRange {n : ℕ} (hn : 48 ≤ n) :
    2 * 8192 + 2 * 8192^2 * n ≤ 2^n := by
  induction n, hn using Nat.le_induction with
  | base => decide
  | succ n hn ih =>
    rw [pow_succ]
    omega

/-- The input is the comparison of expected fixed coordinates for the
selected seed after multiplying by 64 and moving the negative term left. -/
theorem slope {N m g : ℕ} (size : 2^48 ≤ N) (radius : 8192 * m = N)
    (pins : 63 * (N - m) + 64 * 168 * N ≤
      64 * (6 * m + 84 * (g + 1 + 2 * m)) + 56 * N) :
    2001 * N ≤ 1000 * g := by
  omega

#print axioms LinearReview.avoidOld
#print axioms LinearReview.sphereRange
#print axioms LinearReview.slope

end LinearReview
