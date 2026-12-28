import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
For two i.i.d. halves of a parity sum, the mass at a prescribed value
is their shifted overlap. The zero target is ordinary collision.
-/

namespace RankCheck

variable {V : Type} [Fintype V]

theorem shift (f : V → ℚ) (e : V ≃ V) :
    (∑ x, f x * f (e x)) ≤ ∑ x, f x * f x := by
  have bound : (∑ x, 2 * (f x * f (e x))) ≤
      ∑ x, (f x * f x + f (e x) * f (e x)) := by
    apply Finset.sum_le_sum
    intro x _
    nlinarith [sq_nonneg (f x - f (e x))]
  rw [← Finset.mul_sum, Finset.sum_add_distrib] at bound
  have same : (∑ x, f (e x) * f (e x)) = ∑ x, f x * f x :=
    Equiv.sum_comp e (fun x => f x * f x)
  rw [same] at bound
  linarith

theorem paired [DecidableEq V] (f : V → ℚ) (e : V ≃ V) :
    (∑ x : V, ∑ y : V, if y = e x then f x * f y else 0) ≤
    (∑ x : V, ∑ y : V, if y = x then f x * f y else 0) := by
  simpa using shift f e

-- Integers measured in units of a common denominator.
-- A gate makes a loss on a plant or a gain on a hyperplane.
-- N = 2^w. One output term has noise mass at least 1/N.
theorem incompatible (N size : ℕ) (enough : 2 ≤ N) (hsize : size ≤ N)
    (mass loss gain err term : ℚ) (pos : 0 < mass) (hl : 0 ≤ loss) (hg : 0 ≤ gain)
    (plant : (N : ℚ)^4 * loss ≤ mass) (noise : (N : ℚ)^4 * gain ≤ mass)
    (except : (N : ℚ)^2 * err ≤ mass)
    (root : (size : ℚ) * loss < mass → mass ≤ (N : ℚ) * term)
    (union : term ≤ err + (size : ℚ) * gain) : False := by
  have hn : (2 : ℚ) ≤ N := by exact_mod_cast enough
  have hs : (size : ℚ) ≤ N := by exact_mod_cast hsize
  have nn : (0 : ℚ) < N := by linarith
  have sq : 2 * (N : ℚ) ≤ (N : ℚ)^2 := by nlinarith
  have four : 4 * (N : ℚ)^2 ≤ (N : ℚ)^4 := by
    nlinarith [mul_nonneg (show 0 ≤ (N : ℚ)^2 - 4 by nlinarith) (sq_nonneg (N : ℚ))]
  have low : (size : ℚ) * loss < mass := by
    have f : 2 * (size : ℚ) ≤ (N : ℚ)^4 := by linarith
    nlinarith [mul_le_mul_of_nonneg_right f hl]
  have high := root low
  have gainCost : 4 * (N : ℚ) * size ≤ (N : ℚ)^4 := by
    nlinarith [mul_le_mul_of_nonneg_left hs nn.le]
  have errBound : 2 * (N : ℚ) * err ≤ mass := by
    by_cases h : 0 ≤ err
    · exact (mul_le_mul_of_nonneg_right sq h).trans except
    · exact (mul_nonpos_of_nonneg_of_nonpos (by linarith) (le_of_not_ge h)).trans pos.le
  nlinarith [mul_le_mul_of_nonneg_left union nn.le,
    mul_le_mul_of_nonneg_right gainCost hg]

#print axioms shift
#print axioms paired
#print axioms incompatible

end RankCheck
