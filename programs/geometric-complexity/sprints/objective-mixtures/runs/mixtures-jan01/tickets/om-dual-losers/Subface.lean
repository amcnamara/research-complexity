import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DirectSubface
open Finset

/-- Changing the other endpoint of a pair in the integer loss. -/
theorem exchange (r p i j : ℝ) :
    (2-r*(p+i)+r*(r-1)*p*i) - (2-r*(p+j)+r*(r-1)*p*j) =
      r*(i-j)*((r-1)*p-1) := by ring

/-- The integral normal separates at the specified endpoint. -/
theorem strict (r d t H : ℝ) (hr : 3 ≤ r)
    (ht : 4*d*t = 1) (h : (r-1)*H = -(r-2)*t) :
    r*(r-1)/2 + 16*d*r*(r-1)*H < 0 := by
  have e : 16*d*r*(r-1)*H = -4*r*(r-2) := by
    calc
      _ = 16*d*r*((r-1)*H) := by ring
      _ = -4*r*(r-2)*(4*d*t) := by rw [h]; ring
      _ = _ := by rw [ht, mul_one]
  rw [e]
  nlinarith [mul_nonneg (show 0 ≤ r by linarith) (show 0 ≤ r-3 by linarith)]

/-- The charge forces a loss at every point with positive spare mass,
using the zero word in the common payment. -/
theorem gap (T H M : ℝ) (hm : 0 < M) (hp : 0 < H)
    (hpay : 0 ≤ M*T-H) : 0 < T := by
  apply pos_of_mul_pos_right _ hm.le
  linarith

/-- A linear charge below a profile, tight on a positive average of
a facet of the mixture cone, must vanish on its whole displayed support. -/
theorem onSupport {I : Type*} (s : Finset I) (c a : I → ℝ)
    (hc : ∀ i ∈ s, 0 ≤ c i) (ha : ∀ i ∈ s, 0 < a i)
    (hz : (∑ i ∈ s, a i * c i) ≤ 0) : ∀ i ∈ s, c i = 0 := by
  intro i hi
  have h := single_le_sum (f := fun j => a j * c j)
    (fun j hj => mul_nonneg (ha j hj).le (hc j hj)) hi
  refine le_antisymm ?_ (hc i hi)
  exact nonpos_of_mul_nonpos_right (le_trans h hz) (ha i hi)

/-- The same one-dimensional factor pays a whole family of columns. -/
theorem pay (M T G H U : ℝ) (h : M*U = M*T+G-H) :
    M*T+G = M*U+H := by linarith

#print axioms exchange
#print axioms strict
#print axioms gap
#print axioms onSupport
#print axioms pay
end DirectSubface
