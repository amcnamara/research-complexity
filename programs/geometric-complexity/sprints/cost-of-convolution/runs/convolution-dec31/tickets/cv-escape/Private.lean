import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Matrix.Rank

/-! Finite part of the exterior incidence test. A label is a sublist of the
negative rows. Only labels with a nonempty face are in the family. No geometry
or extension complexity estimate is assumed by the matrix lemma. -/

namespace Exterior
open Finset

variable {ι F : Type*}

/-- Every minimum residual cover has a private facet for each of its members.
The selected witness on that facet can be reduced to a minimal sublist. -/
theorem privateMisses (family : Finset (Finset ι)) (miss : F → Finset ι → Prop)
    (down : ∀ I ∈ family, ∀ J ⊆ I, J ∈ family)
    (up : ∀ f I J, I ⊆ J → J ∈ family → miss f I → miss f J)
    (full : ∀ f, ∃ I ∈ family, miss f I)
    (X b k : ℕ)
    (price : ∀ s ⊆ family, (∀ f, ∃ I ∈ s, miss f I) → X ≤ b * s.card) :
    ∃ t ⊆ family, X ≤ b * ((family.filter fun I => I.card ≤ k).card + t.card) ∧
      ∀ I ∈ t, ∃ f J, J ⊆ I ∧ k < J.card ∧ miss f J ∧
        (∀ H ∈ family, H.card ≤ k → ¬ miss f H) ∧
        (∀ H ⊂ J, ¬ miss f H) ∧
        (∀ L ∈ t, L ≠ I → ∀ H ⊆ L, ¬ miss f H) := by
  classical
  let small := family.filter fun I => I.card ≤ k
  let hard (f : F) := ∀ H ∈ small, ¬ miss f H
  let covers (s : Finset (Finset ι)) := ∀ f, hard f → ∃ I ∈ s, miss f I
  let options := family.powerset.filter covers
  have feasible : family ∈ options :=
    mem_filter.mpr ⟨mem_powerset.mpr (Subset.refl _), fun f _ => full f⟩
  obtain ⟨t, ht, best⟩ := options.exists_min_image card ⟨family, feasible⟩
  obtain ⟨ts, tc⟩ := mem_filter.mp ht
  have tf : t ⊆ family := mem_powerset.mp ts
  refine ⟨t, tf, ?_, ?_⟩
  · have allCovered : ∀ f, ∃ I ∈ small ∪ t, miss f I := by
      intro f
      by_cases h : hard f
      · obtain ⟨I, hi, mi⟩ := tc f h
        exact ⟨I, mem_union_right _ hi, mi⟩
      · unfold hard at h
        push_neg at h
        obtain ⟨I, hi, mi⟩ := h
        exact ⟨I, mem_union_left _ hi, mi⟩
    exact (price _ (union_subset (filter_subset _ _) tf) allCovered).trans
      (Nat.mul_le_mul_left _ (card_union_le _ _))
  · intro I hi
    have needed : ¬ covers (t.erase I) := by
      intro c
      have e := mem_filter.mpr
        ⟨mem_powerset.mpr (Subset.trans (erase_subset I t) tf), c⟩
      exact not_le_of_gt (card_erase_lt_of_mem hi) (best _ e)
    unfold covers at needed
    push_neg at needed
    obtain ⟨f, hf, alone⟩ := needed
    obtain ⟨L, hl, ml⟩ := tc f hf
    have eq : L = I := by
      refine Classical.byContradiction fun hne => ?_
      exact alone L (mem_erase.mpr ⟨hne, hl⟩) ml
    subst L
    let parts := I.powerset.filter (miss f)
    have ex : I ∈ parts := mem_filter.mpr ⟨mem_powerset.mpr (Subset.refl _), ml⟩
    obtain ⟨J, hj, least⟩ := parts.exists_min_image card ⟨I, ex⟩
    obtain ⟨js, mj⟩ := mem_filter.mp hj
    have ji : J ⊆ I := mem_powerset.mp js
    have big : k < J.card := lt_of_not_ge fun h =>
      hf J (mem_filter.mpr ⟨down I (tf hi) J ji, h⟩) mj
    refine ⟨f, J, ji, big, mj, fun H h u => hf H (mem_filter.mpr ⟨h, u⟩), ?_, ?_⟩
    · intro H h m
      exact not_le_of_gt (card_lt_card h) (least H
        (mem_filter.mpr ⟨mem_powerset.mpr (Subset.trans h.1 ji), m⟩))
    · intro L hl ne H sub m
      exact alone L (mem_erase.mpr ⟨ne, hl⟩) (up f H L sub (tf hl) m)

/-- Arbitrary nonzero values at the private incidences still have full rank
on the selected square. -/
theorem diagonalRank {α K : Type*} [Fintype α] [Field K]
    (D : Matrix α α K) (pattern : ∀ i j, D i j ≠ 0 ↔ i = j) :
    D.rank = Fintype.card α := by
  classical
  have eq : D = Matrix.diagonal (fun i => D i i) := by
    ext i j
    by_cases h : i = j
    · subst j
      simp
    · rw [Matrix.diagonal_apply_ne _ h]
      by_contra ne
      exact h ((pattern i j).mp ne)
  rw [eq, Matrix.rank_diagonal]
  simp [pattern]

#print axioms privateMisses
#print axioms diagonalRank

end Exterior
