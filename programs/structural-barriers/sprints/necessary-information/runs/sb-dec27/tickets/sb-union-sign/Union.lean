import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Arithmetic after counting the last-row unions, and the one-variable
averaging step used to compare their actual products. -/
namespace UnionSign
open Finset

/-- H is the count Q normalized by the ways to pick one from each class. -/
def H (s : ℚ) : ℚ := 5 + 11*s + 21*s*(s-1)/8

theorem familyNegative (s weight : ℚ) (hs : 5 ≤ s) (hw : 0 < weight) :
    weight * (8 - 13/6*(s-1)) < 0 := by
  apply mul_neg_of_pos_of_neg hw
  linarith only [hs]

/-- In the application t is 6 to the power s-1. -/
theorem allUnionsNegative (s t : ℚ) (hs : 5 ≤ s) (ht : 0 < t) :
    2*((6*t)*(6*t*(6+4*s)+s*t*H (s-1)) - (s*t)*(6*t*H s)) < 0 := by
  have f : 6+4*s-s/6*(H s-H (s-1)) =
      -(2/3)-(s-5)*(21*s+32)/24 := by unfold H; ring
  have n : 6+4*s-s/6*(H s-H (s-1)) < 0 := by
    rw [f]
    have aux := mul_nonneg (sub_nonneg.mpr hs) (show (0:ℚ) ≤ 21*s+32 by linarith)
    linarith only [aux]
  calc
    _ = 72*t^2*(6+4*s-s/6*(H s-H (s-1))) := by ring
    _ < 0 := mul_neg_of_pos_of_neg (mul_pos (by norm_num) (pow_pos ht 2)) n

/-- Finite averaging over a centered scalar. Each factor is nonnegative and
the slopes have the same weak sign. The center and scale can depend on the
data fixed before this averaging step. -/
theorem strip {X I : Type} [Fintype X] (J : Finset I)
    (p z : X → ℚ) (a b : I → ℚ)
    (mass : ∑ x, p x = 1) (prob : ∀ x, 0 ≤ p x)
    (centered : ∑ x, p x * z x = 0)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (pos : ∀ i x, 0 ≤ a i - b i * z x) :
    (∏ i ∈ J, a i) ≤ ∑ x, p x * ∏ i ∈ J, (a i - b i * z x) := by
  classical
  induction J using Finset.induction_on with
  | empty => simp [mass]
  | @insert i J hi ih =>
    let P (x : X) := ∏ j ∈ J, (a j - b j * z x)
    let A := ∏ j ∈ J, a j
    have point (x : X) : z x * P x ≤ z x * A := by
      rcases le_total 0 (z x) with h|h
      · exact mul_le_mul_of_nonneg_left (prod_le_prod
          (fun j _ ↦ pos j x)
          (fun j _ ↦ sub_le_self _ (mul_nonneg (hb j) h))) h
      · exact mul_le_mul_of_nonpos_left (prod_le_prod
          (fun j _ ↦ ha j)
          (fun j _ ↦ (le_sub_self_iff _).mpr (mul_nonpos_of_nonneg_of_nonpos (hb j) h))) h
    have loss := sum_le_sum (s := univ) fun x _ ↦
      mul_le_mul_of_nonneg_left (point x) (prob x)
    simp only [← mul_assoc, ← sum_mul, centered, zero_mul] at loss
    rw [prod_insert hi]
    calc
      _ ≤ a i * (∑ x, p x * P x) := mul_le_mul_of_nonneg_left ih (ha i)
      _ ≤ a i * (∑ x, p x * P x) - b i * (∑ x, p x * z x * P x) :=
        (le_sub_self_iff _).mpr (mul_nonpos_of_nonneg_of_nonpos (hb i) loss)
      _ = _ := by
        rw [mul_sum, mul_sum, ← sum_sub_distrib]
        apply sum_congr rfl
        intro x _
        rw [prod_insert hi]
        change _ = p x * ((a i - b i * z x) * P x)
        ring

#print axioms familyNegative
#print axioms allUnionsNegative
#print axioms strip
end UnionSign
