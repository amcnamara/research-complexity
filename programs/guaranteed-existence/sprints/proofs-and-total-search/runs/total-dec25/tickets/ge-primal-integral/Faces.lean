import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Max

namespace CentralFaces
open Finset
variable {E R : Type*} [DecidableEq E] [AddCommMonoid R]

omit [DecidableEq E] in
theorem invert (f : Finset E → R) (t : Finset E)
    (vanish : ∀ u ⊆ t, ∑ a ∈ u.powerset, f a = 0) : f t = 0 := by
  induction t using Finset.strongInductionOn with
  | _ t ih =>
    have eq := vanish t (Subset.refl _)
    rw [sum_eq_single_of_mem t (mem_powerset.mpr (Subset.refl _))] at eq
    · exact eq
    intro a ha ne
    have sub := mem_powerset.mp ha
    exact ih a ⟨sub, fun h => ne (Subset.antisymm sub h)⟩ fun u hu =>
      vanish u (hu.trans sub)

/-- Write a multilinear polynomial as the sum over monomials contained
    in its input. A complete face in each maximal direction suffices
    to test vanishing, even with different fixed bits on each face. -/
theorem detects (s : Finset (Finset E)) (c : Finset E → R)
    (nonzero : ∀ t ∈ s, c t ≠ 0)
    (faces : ∀ t ∈ s, ∃ a : Finset E, Disjoint a t ∧
        ∀ u ⊆ t, ∑ e ∈ s with e ⊆ a ∪ u, c e = 0) :
    s = ∅ := by
  by_contra ne
  obtain ⟨t, ht, max⟩ := exists_max_image s card (nonempty_iff_ne_empty.mpr ne)
  obtain ⟨a, ha, face⟩ := faces t ht
  let v := s.filter (fun e => e ⊆ a ∪ t)
  let d := fun e : Finset E => e ∩ t
  let f := fun u => ∑ e ∈ v with d e = u, c e
  have zero : f t = 0 := by
    apply invert
    intro u hu
    unfold f
    rw [sum_fiberwise_eq_sum_filter v u.powerset d c]
    suffices h : v.filter (fun e => d e ∈ u.powerset) =
        s.filter (fun e => e ⊆ a ∪ u) by rw [h, face u hu]
    ext e
    simp only [v, d, mem_filter, mem_powerset]
    constructor
    · rintro ⟨⟨he, he'⟩, he''⟩
      refine ⟨he, fun i hi => ?_⟩
      rcases mem_union.mp (he' hi) with h | h
      · exact mem_union_left _ h
      · exact mem_union_right _ (he'' (mem_inter.mpr ⟨hi, h⟩))
    · rintro ⟨he, he'⟩
      refine ⟨⟨he, he'.trans (union_subset_union (Subset.refl _) hu)⟩, ?_⟩
      intro i hi
      obtain ⟨hi', hit⟩ := mem_inter.mp hi
      exact (mem_union.mp (he' hi')).resolve_left (disjoint_left.mp ha · hit)
  apply nonzero t ht
  unfold f at zero
  rw [sum_eq_single_of_mem t] at zero
  · exact zero
  · simp [v, ht, d]
  · intro e he h
    obtain ⟨hev, het⟩ := mem_filter.mp he
    have sub : t ⊆ e := het ▸ inter_subset_left
    exact False.elim (h (eq_of_subset_of_card_le sub
      (max e (mem_filter.mp hev).1)).symm)

#print axioms detects
end CentralFaces
