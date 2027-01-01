import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.LinearAlgebra.Dimension.DivisionRing
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace NearWinner
open Finset Module

variable {I A V : Type} [Fintype I] [AddCommGroup V] [Module ℝ V] [Module.Finite ℝ V]

-- A can be infinite. It indexes the rows on which a given column is required.
-- Each v a contains the support value and the visible price coordinates.
theorem select (v : A → V) (g : I → V →ₗ[ℝ] ℝ) (r : ℕ)
    (exceptions : A → Finset I)
    (outside : ∀ a i, i ∉ exceptions a → g i (v a) = 0)
    (sparse : ∀ a, (exceptions a).card ≤ r)
    (many : finrank ℝ V * r < Fintype.card I) :
    ∃ i, ∀ a, g i (v a) = 0 := by
  classical
  obtain ⟨J, f, _, span_eq, ind⟩ := exists_linearIndependent' ℝ v
  letI := ind.finite
  letI := Fintype.ofFinite J
  let bad := (univ : Finset J).biUnion (fun j => exceptions (f j))
  have small : bad.card < Fintype.card I := by
    calc
      _ ≤ ∑ j : J, (exceptions (f j)).card := card_biUnion_le
      _ ≤ ∑ _j : J, r := sum_le_sum fun j _ => sparse (f j)
      _ = Fintype.card J * r := by simp
      _ ≤ finrank ℝ V * r := Nat.mul_le_mul_right r ind.fintype_card_le_finrank
      _ < _ := many
  have spare : ∃ i, i ∉ bad := by
    by_contra! hall
    have hsub : (univ : Finset I) ⊆ bad := fun i _ => hall i
    exact (Nat.not_le_of_lt small) (by simpa using card_le_card hsub)
  obtain ⟨i, hi⟩ := spare
  have hker : Submodule.span ℝ (Set.range v) ≤ LinearMap.ker (g i) := by
    rw [← span_eq, Submodule.span_le]
    rintro _ ⟨j, rfl⟩
    exact outside (f j) i fun hm => hi (mem_biUnion.mpr ⟨j, mem_univ j, hm⟩)
  exact ⟨i, fun a => hker (Submodule.subset_span (Set.mem_range_self a))⟩

-- Edge directions in two copies cannot be parallel: apply the
-- separating functional to the visible part, and use the extra slot.
theorem uniqueSlope (s t x y c : ℝ) (hx : x ≠ 0)
    (visible : x = c*y) (extra : s*x = c*(t*y)) : s = t := by
  apply mul_right_cancel₀ hx
  calc
    s*x = c*(t*y) := extra
    _ = t*(c*y) := mul_left_comm _ _ _
    _ = t*x := by rw [visible]

-- A path of length r changes at most r components. Further components
-- (e.g. an extra Minkowski summand) are deliberately omitted from I.
omit [Fintype I] in
theorem fewChanges [DecidableEq I] (lost : ℕ → Finset I) (initial : lost 0 = ∅)
    (step : ∀ n, (lost (n+1) \ lost n).card ≤ 1) (r : ℕ) :
    (lost r).card ≤ r := by
  classical
  induction r with
  | zero => simp [initial]
  | succ n ih =>
    have incl : lost (n+1) ⊆ lost n ∪ (lost (n+1) \ lost n) := by
      intro i hi
      by_cases h : i ∈ lost n
      · exact mem_union_left _ h
      · exact mem_union_right _ (mem_sdiff.mpr ⟨hi, h⟩)
    exact (card_le_card incl).trans ((card_union_le _ _).trans (Nat.add_le_add ih (step n)))

-- The selected approximation pays the word loss once. The remaining
-- exact deficits enter as u. Equality at t = 0 survives the substitution.
theorem addRest (m t u b δ : ℝ) (hu : 0 ≤ u) (hδ : 0 ≤ δ)
    (lo : (1 - δ)*(m+t) ≤ b) (hi : b ≤ m+t) (agree : t = 0 → b = m) :
    (1 - δ)*(m+t+u) ≤ b+u ∧ b+u ≤ m+t+u ∧ (t = 0 → b+u = m+t+u) := by
  refine ⟨?_, add_le_add_right hi _, ?_⟩
  · linarith [mul_nonneg hδ hu]
  · intro ht
    rw [agree ht, ht, add_zero]

#print axioms select
#print axioms uniqueSlope
#print axioms fewChanges
#print axioms addRest
end NearWinner
