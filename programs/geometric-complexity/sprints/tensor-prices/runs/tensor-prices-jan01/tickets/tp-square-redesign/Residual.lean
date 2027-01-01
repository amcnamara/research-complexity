import Mathlib.LinearAlgebra.Dimension.StrongRankCondition
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Residual
open Module

/-- A fixed residual vector feeding any number of copies still bounds
the dimension of an injective input slice after the readout. -/
theorem slice {A B C : Type} [AddCommGroup A] [Module ℝ A]
    [AddCommGroup B] [Module ℝ B] [Module.Finite ℝ B]
    (res : A →ₗ[ℝ] B) (post : B → C)
    (inj : Function.Injective (post ∘ res)) :
    finrank ℝ A ≤ finrank ℝ B :=
  LinearMap.finrank_le_finrank_of_injective (f := res)
    (fun _ _ eq => inj (congrArg post eq))

/-- The pinned output can be padded to a multiple of register size with
strictly less than one extra register. -/
theorem padded {r d : ℕ} (hr : 0 < r) (hd : 0 < d) :
    r ≤ ((r-1)/d+1)*d ∧ ((r-1)/d+1)*d < r+d := by
  have h := Nat.mod_add_div (r-1) d
  have h' := Nat.mod_lt (r-1) hd
  rw [Nat.add_mul, one_mul, Nat.mul_comm ((r-1)/d) d]
  omega

/-- Finite price bound after selecting a subset of sufficiently large slots. -/
theorem inversion {m s b w e t : ℝ}
    (hb : 0 < b) (hs : 0 < s) (ht : 0 < t) (he : 0 ≤ e)
    (sq : t^2 = s) (cost : e^2 ≤ s*b*w*(s-1))
    (usable : 4*w*(s-1) ≤ b)
    (price : t*b-e ≤ m) : s * b^2 ≤ 4*m^2 := by
  have gap : 0 ≤ s*b*(b-4*w*(s-1)) :=
    mul_nonneg (mul_nonneg hs.le hb.le) (sub_nonneg.mpr usable)
  have h : (2*e)^2 ≤ (t*b)^2 := by
    rw [mul_pow t b, sq]
    nlinarith [gap]
  have H : 2*e ≤ t*b := by
    nlinarith [mul_pos ht hb]
  have M : t*b ≤ 2*m := by linarith
  rw [← sq, ← mul_pow]
  nlinarith [mul_pos ht hb]

/-- Separate the exact spoke test from its tangent estimate at two
sites with alphabet 2^30 and output dimension 2^32. The square-root
arguments are given explicitly to make the comparison rational. -/
theorem strict_test (a p e : ℝ) (ha : 0 ≤ a) (h : a^2 = 2)
    (hp : p^2 = 17/16 - a/4) (he : 0 ≤ e) (heq : e^2 = 120*a) :
    120*(1-p) - 16 > 2*a ∧ 30*a-e < 30 := by
  have lower : 1414/1000 < a := by nlinarith
  have upper : a < 1415/1000 := by nlinarith
  have short : p < 843/1000 := by nlinarith
  have penalty : 13 < e := by nlinarith
  constructor <;> linarith

#print axioms slice
#print axioms padded
#print axioms inversion
#print axioms strict_test
end Residual
