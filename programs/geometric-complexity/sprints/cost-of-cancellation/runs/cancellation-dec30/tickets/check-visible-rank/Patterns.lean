import Mathlib.Combinatorics.SetFamily.Shatter
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Dual.Lemmas
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

/-! Bounds for threshold sign patterns on a low dimensional subspace.
Including the constant direction implements variable thresholds. -/
namespace VisibleRank.Patterns
noncomputable section
open Finset Module
variable {I E : Type*} [DecidableEq I] [AddCommGroup E] [Module ℝ E]
  (e : I → Module.Dual ℝ E) (F : Finset (Finset I))
  (rep : ∀ S ∈ F, ∃ v, ∀ i, i ∈ S ↔ 0 ≤ e i v)

include rep in
theorem realize (U : Finset I) (sh : F.Shatters U) (P : U → Prop) :
    ∃ v, ∀ i : U, 0 ≤ e i v ↔ P i := by
  classical
  let B := (univ.filter P).image (fun i : U => i.val)
  have sub : B ⊆ U := by
    intro i hi
    obtain ⟨j, _, rfl⟩ := mem_image.mp hi
    exact j.property
  obtain ⟨S, mem, eq⟩ := sh sub
  obtain ⟨v, hv⟩ := rep S mem
  refine ⟨v, ?_⟩
  intro i
  have h : i.val ∈ B ↔ P i := by
    constructor
    · intro a
      obtain ⟨j, hj, he⟩ := mem_image.mp a
      have eqv : j = i := Subtype.ext he
      rw [← eqv]
      exact (mem_filter.mp hj).2
    · intro a
      exact mem_image.mpr ⟨i, mem_filter.mpr ⟨mem_univ _, a⟩, rfl⟩
  rw [← hv, ← h, ← eq, mem_inter, and_iff_right i.property]

include rep in
/-- Opposite patterns remove ties. Any nonzero relation would give a
strictly positive scalar product after subtracting the two realizations. -/
theorem independent (U : Finset I) (sh : F.Shatters U) :
    LinearIndependent ℝ (fun i : U => e i) := by
  rw [Fintype.linearIndependent_iff]
  intro a ha j
  obtain ⟨p,hp⟩ := realize e F rep U sh (fun i => 0 ≤ a i)
  obtain ⟨q,hq⟩ := realize e F rep U sh (fun i => a i < 0)
  have pos (i : U) (h : a i ≠ 0) : 0 < a i * e i (p-q) := by
    rw [map_sub]
    rcases lt_or_gt_of_ne h with neg | plus
    · have x : e i p < 0 := lt_of_not_ge (fun t => not_le_of_gt neg ((hp i).mp t))
      exact mul_pos_of_neg_of_neg neg (sub_neg.mpr (x.trans_le ((hq i).mpr neg)))
    · have y : e i q < 0 := lt_of_not_ge (fun t => not_lt.mpr plus.le ((hq i).mp t))
      exact mul_pos plus (sub_pos.mpr (y.trans_le ((hp i).mpr plus.le)))
  have nn (i : U) (_ : i ∈ univ) : 0 ≤ a i * e i (p-q) := by
    by_cases h : a i = 0
    · simp [h]
    · exact (pos i h).le
  have zero : (∑ i : U, a i * e i (p-q)) = 0 := by
    have ev := congrArg (fun f : Module.Dual ℝ E => f (p-q)) ha
    simpa only [LinearMap.sum_apply, LinearMap.smul_apply, smul_eq_mul, LinearMap.zero_apply] using ev
  by_contra ne
  exact (sum_pos' nn ⟨j,mem_univ _,pos j ne⟩).ne' zero

include rep in
theorem count [FiniteDimensional ℝ E] [Fintype I] :
    F.card ≤ ((univ : Finset I).powerset.filter (fun s => s.card ≤ finrank ℝ E)).card := by
  apply (card_le_card_shatterer F).trans
  apply card_le_card
  intro U hU
  have h := (independent e F rep U (mem_shatterer.mp hU)).fintype_card_le_finrank
  rw [Fintype.card_coe, Subspace.dual_finrank_eq] at h
  exact mem_filter.mpr ⟨mem_powerset.mpr (subset_univ U), h⟩

#print axioms realize
#print axioms independent
#print axioms count
end
end VisibleRank.Patterns
