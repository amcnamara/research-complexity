import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseCover.Pairs

/-- Distinct dangerous mates give independent vectors by the mate coordinate. -/
theorem mates_independent {I : Type} (s : Finset I) (v : I → I → ℝ)
    (a : I → ℝ) (pivot : ∀ i ∈ s, v i i ≠ 0)
    (other : ∀ i ∈ s, ∀ j ∈ s, i ≠ j → v i j = 0)
    (rel : ∀ j ∈ s, ∑ i ∈ s, a i * v i j = 0)
    (j : I) (hj : j ∈ s) : a j = 0 := by
  have h := rel j hj
  rw [Finset.sum_eq_single_of_mem j hj] at h
  · exact (mul_eq_zero.mp h).resolve_right (pivot j hj)
  · intro i hi hne
    rw [other i hi j hj hne, mul_zero]

theorem sign (x y : ℝ) (hx : x ≠ 0) : x-y ≠ 0 ∨ x+y ≠ 0 := by
  by_contra! h
  exact hx (by linarith)

/-- A second bound by induction on the number of remaining coordinates. -/
theorem step (n r p a b : ℝ) (hr : 1 ≤ r) (hn : 8*r^2 < n)
    (pa : a ≤ 8*r^2/(n-2)) (pb : b ≤ 8*(r-1)^2/(n-2))
    (hs : p ≤ r/(n-1)+(a+b)/2) : p ≤ 8*r^2/n := by
  have hp : 2 < n := by nlinarith
  have h2 : 0 < n-2 := by linarith
  have h0 : 0 < n := by linarith
  have small := div_le_div_of_nonneg_left (by linarith : 0 ≤ r) h2
    (by linarith : n-2 ≤ n-1)
  have cap : p*(n-2) ≤ r+(8*r^2 + 8*(r-1)^2)/2 := by
    have u := (le_div_iff₀ h2).mp pa
    have v := (le_div_iff₀ h2).mp pb
    have w := mul_le_mul_of_nonneg_right
      (show p ≤ r/(n-2)+(a+b)/2 by linarith) h2.le
    rw [add_mul, div_mul_cancel₀ _ h2.ne'] at w
    linarith
  have frac := (div_lt_one h0).mpr hn
  have identity : (8*r^2/n)*(n-2) = 8*r^2 - 2*(8*r^2/n) := by
    rw [mul_sub, div_mul_cancel₀ _ h0.ne']
    ring
  apply le_of_mul_le_mul_right _ h2
  rw [identity]
  linarith

theorem losses (d x r a b : ℝ) (hx : 0 < x) (hd : d = x^3)
    (lo : x ≤ r) (up : r ≤ 2*x) (early : a*r ≤ 2*d)
    (ha : 0 ≤ a) (later : b ≤ 20*r^2) :
    a + b ≤ 82*x^2 := by
  have one : a ≤ 2*x^2 := by
    apply le_of_mul_le_mul_right _ hx
    nlinarith
  nlinarith

theorem rectangular (k b w t f v u m : ℝ)
    (shared : f ≤ k+u) (extra : u ≤ v+(b+1))
    (covered : v ≤ t+m) (support : m ≤ (b+1)*w) :
    f ≤ k+(b+1)*(1+w)+t := by linarith

#print axioms mates_independent
#print axioms sign
#print axioms step
#print axioms losses
#print axioms rectangular

end DenseCover.Pairs
