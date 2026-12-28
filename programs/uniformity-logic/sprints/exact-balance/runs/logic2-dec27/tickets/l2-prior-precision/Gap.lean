import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Algebraic components of the marginal precision control.
"active" excludes the common bypass. The last theorem allows a
positive error on each of the two comparisons of the paired masses.
-/

namespace MarginalGap
open Finset

theorem chain (p : ℕ → ℚ) (L : ℕ)
    (h : ∀ i < L, p (i+1) = p i + p i) :
    p L = 2^L * p 0 := by
  induction L with
  | zero => simp
  | succ L ih =>
    rw [h L (Nat.lt_succ_self L), ih (fun i hi => h i (Nat.lt_succ_of_lt hi)),
      pow_succ]
    ring

theorem precision (p : ℕ → ℚ) (L : ℕ) (active flag : ℚ)
    (h : ∀ i < L, p (i+1) = p i + p i) (terminal : p L = active)
    (readout : flag = 1 - active + p 0) (part : active ≤ 1) :
    1 ≤ 2^L * flag := by
  have hpow : (1 : ℚ) ≤ 2^L := one_le_pow₀ (by norm_num)
  have aux := mul_nonneg (sub_nonneg.mpr hpow) (sub_nonneg.mpr part)
  linarith [chain p L h, congrArg (fun t : ℚ => (2:ℚ)^L * t) readout]

theorem cheapWitness (p : ℕ → ℚ) (L : ℕ)
    (h : ∀ i < L, p (i+1) = p i + p i) (terminal : p L = 1)
    (W : ℚ) (bound : 1 ≤ W * p 0) : (2:ℚ)^L ≤ W := by
  have hp : 0 < p 0 := by
    by_contra! bad
    have hz := mul_nonpos_of_nonneg_of_nonpos (show (0:ℚ) ≤ 2^L by positivity) bad
    linarith [chain p L h]
  by_contra! hlt
  have bad := mul_lt_mul_of_pos_right hlt hp
  linarith [chain p L h]

theorem mixed {ι κ : Type*} [Fintype ι] [Fintype κ]
    (h : ι → κ → ℚ) (r : ι → ℚ) (z : κ → ℚ) (loss₁ loss₂ : ℚ)
    (rows : ∑ i, ∑ j, h i j ≤ (∑ i, r i) / 4 + loss₁)
    (cols : (∑ j, z j) / 2 ≤ (∑ j, ∑ i, h i j) + loss₂) :
    (∑ j, z j) ≤ ((∑ i, r i) - ∑ j, z j) + 4 * (loss₁ + loss₂) := by
  rw [sum_comm] at cols
  linarith

#print axioms chain
#print axioms precision
#print axioms cheapWitness
#print axioms mixed
end MarginalGap
