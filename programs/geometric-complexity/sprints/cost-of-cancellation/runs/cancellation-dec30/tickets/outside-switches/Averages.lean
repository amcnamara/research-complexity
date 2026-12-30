import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace OutsideAverages
open Finset

/-- Subtract arbitrary outside prices and an arbitrary common background.
Only the difference of the selector coefficients is left. -/
theorem cross (base x a b v : ℝ) :
    (base + (x-a)*v) - (base + (x-b)*v) = (b-a)*v := by ring

/-- Simultaneous averaging keeps one common weight per changed term. -/
theorem readings {ι : Type} [Fintype ι] (r w : ℝ) (a b u v : ι → ℝ)
    (h : ∀ i, v i = (b i - a i)*(r*u i)) :
    (∑ i, w*v i) = w*r*(∑ i, (b i - a i)*u i) := by
  rw [mul_sum]
  apply sum_congr rfl
  intro i _
  rw [h i]
  ring

/-- The two powers in the excess budget account for price scaling
and the crossed-response range. n denotes the bank alphabet size. -/
theorem scale (b p n w r cost excess : ℝ) (hb : 0 < b) (hp : 0 < p)
    (hn : 0 < n) (hw : 0 < w) (hr : 0 < r)
    (low : excess ≤ w*r/(128*b^3*p*n^2))
    (paid : cost*(w*r) ≤ 2*n*excess) :
    cost ≤ 1/(64*b^3*p*n) := by
  apply le_of_mul_le_mul_right _ (mul_pos hw hr)
  refine paid.trans ((mul_le_mul_of_nonneg_left low (by positivity)).trans ?_)
  apply le_of_eq
  field_simp
  ring

/-- A common box margin survives every convex mixture. -/
theorem margin {ι : Type} [Fintype ι] (lam s : ι → ℝ) (m : ℝ)
    (hn : ∀ i, 0 ≤ lam i) (total : ∑ i, lam i = 1)
    (h : ∀ i, m ≤ s i) : m ≤ ∑ i, lam i * s i := by
  calc
    m = (∑ i, lam i)*m := by rw [total, one_mul]
    _ = ∑ i, lam i*m := by rw [sum_mul]
    _ ≤ _ := sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (h i) (hn i)

/-- If an affine equation holds at the designated average and at one
nonzero displacement, its restriction in that direction is constant. -/
theorem preserve (v a c x y : ℝ) (hx : x ≠ 0)
    (h : a*v = c) (h' : a*(v+x) = c) : a*(v+y) = c := by
  have hx' : a*x = 0 := by linarith
  have ha := (mul_eq_zero.mp hx').resolve_right hx
  rw [mul_add, h, ha, zero_mul, add_zero]

#print axioms cross
#print axioms readings
#print axioms scale
#print axioms margin
#print axioms preserve
end OutsideAverages
