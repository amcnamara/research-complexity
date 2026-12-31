import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

namespace NormalDisplacement
open Finset

-- Every tie makes zero contribution to the change. At a unique strict
-- position the forced bit is the same at its only contributing probe.
theorem uniqueResidual {I : Type*} [Fintype I] (a : I)
    (dg dx : I → ℝ) (s g x : ℝ)
    (tied : ∀ j, j ≠ a → dg j = 0 ∧ dx j = 0)
    (strictSlot : dx a = s * dg a) :
    (x + ∑ j, dx j) - s * (g + ∑ j, dg j) = x - s * g := by
  have hx : ∑ j, dx j = dx a := by
    apply sum_eq_single_of_mem a (mem_univ a)
    exact fun j _ h => (tied j h).2
  have hg : ∑ j, dg j = dg a := by
    apply sum_eq_single_of_mem a (mem_univ a)
    exact fun j _ h => (tied j h).1
  rw [hx, hg, strictSlot]
  ring

-- Subtract two displacements with the same total input and the same
-- residuals at multiply hit slots. Causality kills their difference.
theorem causal (n : ℕ) (y z s : ℕ → ℝ) (mixed : ℕ → Prop)
    (earlier : ∀ i, i < n → (∀ j, j < i → y j = 0) → z i = 0)
    (few : ∀ i, i < n → ¬mixed i → y i = s i * z i)
    (many : ∀ i, i < n → mixed i → y i - s i * z i = 0) :
    ∀ i, i < n → y i = 0 := by
  intro i
  induction i using Nat.strong_induction_on with
  | h i ih =>
    intro hi
    have hz := earlier i hi (fun j hj => ih j hj (lt_trans hj hi))
    by_cases h : mixed i
    · simpa [hz] using many i hi h
    · simpa [hz] using few i hi h

#print axioms uniqueResidual
#print axioms causal
end NormalDisplacement

namespace NormalDisplacement
-- At the all-tied base the second hinge is zero. At the first center
-- only the second hinge contributes, and at the other only the first.
theorem triple (t : ℝ) :
    let H := fun w : ℝ => max w 0
    let base := H (t - H t)
    (0 + H t - H t = 0) ∧ (H t + 0 - base = H t) ∧ (t - H t ≤ 0) := by
  dsimp
  have le : t - max t 0 ≤ 0 := sub_nonpos.mpr (le_max_left t 0)
  simp [max_eq_right le, le]

#print axioms triple
end NormalDisplacement
