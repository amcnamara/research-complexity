import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LoopTrace

/- The two indices are i and i+d. The last n trials remain after i+d.
   The binomial factors a,b are the same in the two products. -/
theorem orderedMinor (i d n : ℕ) (x y a b : ℝ)
    (hx : 0 ≤ x) (hxy : x ≤ y) (hy : y ≤ 1) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (b * x^(i+d) * (1-x)^n) * (a * y^i * (1-y)^(d+n)) ≤
    (a * x^i * (1-x)^(d+n)) * (b * y^(i+d) * (1-y)^n) := by
  have hy0 := hx.trans hxy
  have hx1 := hxy.trans hy
  have hu := sub_nonneg.mpr hy
  have hv := sub_nonneg.mpr hx1
  have hxy' : x * (1-y) ≤ y * (1-x) := by linarith
  have step := pow_le_pow_left₀ (mul_nonneg hx hu) hxy' d
  have scale : 0 ≤ a*b*(x*y)^i*((1-x)*(1-y))^n :=
    mul_nonneg (mul_nonneg (mul_nonneg ha hb) (pow_nonneg (mul_nonneg hx hy0) _))
      (pow_nonneg (mul_nonneg hv hu) _)
  have h := mul_le_mul_of_nonneg_left step scale
  simp only [mul_pow] at h
  simp only [pow_add]
  convert h using 1 <;> ring

theorem traceBound {T : Type} [Fintype T] (K : T → T → ℝ)
    (minor : ∀ i j, K i j * K j i ≤ K i i * K j j) :
    (∑ i, ∑ j, K i j * K j i) ≤ (∑ i, K i i)^2 := by
  rw [pow_two, Finset.sum_mul]
  exact Finset.sum_le_sum (fun i _ => by
    rw [Finset.mul_sum]
    exact Finset.sum_le_sum (fun j _ => minor i j))

end LoopTrace
#print axioms LoopTrace.orderedMinor
#print axioms LoopTrace.traceBound
