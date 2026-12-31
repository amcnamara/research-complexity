import Mathlib.Algebra.BigOperators.GroupWithZero.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

/-! Local steps for the physical row relations on a selector flag. -/
namespace FlagRelations
open Finset

/-- Homogeneous indicator at a binary point with a common denominator. -/
theorem indicator {ι : Type*} [Fintype ι] (x y : ι → Bool)
    (u : ι → ℝ) (d : ℝ) (bits : ∀ i, u i = if y i then d else 0) :
    (∏ i, if x i then u i else d - u i) =
        if x = y then d ^ Fintype.card ι else 0 := by
  classical
  split
  · next he =>
      subst x
      have step : ∀ i, (if y i then u i else d - u i) = d := by
        intro i
        rw [bits]
        cases y i <;> simp
      simp [step]
  · next hn =>
      have ex : ∃ i, x i ≠ y i := by
        exact not_forall.mp (fun h => hn (funext h))
      obtain ⟨j, hj⟩ := ex
      apply Finset.prod_eq_zero (Finset.mem_univ j)
      rw [bits]
      revert hj
      cases x j <;> cases y j <;> simp

/-- The total of the projected overlaps counts only the new dependencies
    when the originally selected rows were independent. -/
theorem projected_overlap (size visible hidden localSum lost : ℕ)
    (basis : size = visible + hidden)
    (blocks : localSum = size) (tel : hidden + lost = localSum) :
    lost = visible := by omega

theorem exponent (p s L q : ℕ) (scale : 8 * L ≤ p)
    (budget : 32 * L * q ≤ p * s) :
    2 * (2 * s * L + 5 * q * L) ≤ p * s := by
  have big := Nat.mul_le_mul_right s scale
  nlinarith

theorem cost (p t r count c width : ℕ)
    (num : p * count ≤ 4 * c) (bound : t * r ≤ count * width) :
    p * (t * r) ≤ 4 * c * width := by
  apply le_trans (Nat.mul_le_mul_left p bound)
  rw [← mul_assoc]
  exact Nat.mul_le_mul_right width num

end FlagRelations

#print axioms FlagRelations.indicator
#print axioms FlagRelations.projected_overlap
#print axioms FlagRelations.exponent
#print axioms FlagRelations.cost
