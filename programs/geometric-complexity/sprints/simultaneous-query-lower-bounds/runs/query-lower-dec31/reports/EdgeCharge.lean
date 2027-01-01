import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace EdgeCharge

open Finset

/-- Sum the charges only over different events on the two sides.
    The two incidence lists need not be disjoint. -/
theorem crossing {I J : Type*} [Fintype I] [Fintype J]
    (p c : I → ℚ) (q d : J → ℚ) (cross : I → J → ℚ) (a : ℚ)
    (hc : ∀ i, 0 ≤ c i) (hd : ∀ j, 0 ≤ d j)
    (hp : ∑ i, p i ≤ a) (hq : ∑ j, q j ≤ a)
    (pair : ∀ i j, cross i j ≤ c i * q j + d j * p i) :
    (∑ i, ∑ j, cross i j) ≤ a * ((∑ i, c i) + ∑ j, d j) := by
  have L : 0 ≤ ∑ i, c i := sum_nonneg fun i _ => hc i
  have R : 0 ≤ ∑ j, d j := sum_nonneg fun j _ => hd j
  calc
    _ ≤ ∑ i, ∑ j, (c i * q j + d j * p i) :=
      sum_le_sum fun i _ => sum_le_sum fun j _ => pair i j
    _ = (∑ i, c i) * (∑ j, q j) + (∑ j, d j) * ∑ i, p i := by
      simp_rw [sum_add_distrib, ← mul_sum, ← sum_mul, ← mul_sum]
    _ ≤ (∑ i, c i) * a + (∑ j, d j) * a :=
      add_le_add (mul_le_mul_of_nonneg_left hq L) (mul_le_mul_of_nonneg_left hp R)
    _ = _ := by ring

/-- The number discarded by keeping a largest incident group is
    controlled by unordered crossing pairs. -/
theorem trim {I : Type*} [Fintype I] (w : I → ℚ) (r m a k : ℚ)
    (hw : ∀ i, 0 ≤ w i) (cap : ∀ i, w i ≤ a)
    (total : ∑ i, w i = m) (big : r ≤ 2*m) (le : a ≤ m)
    (count : 2*k = m^2 - ∑ i, (w i)^2) :
    r * (m-a) ≤ 4*k := by
  have h : ∑ i, (w i)^2 ≤ m*a := by
    calc
      _ ≤ ∑ i, w i * a := sum_le_sum fun i _ => by
        rw [pow_two]
        exact mul_le_mul_of_nonneg_left (cap i) (hw i)
      _ = _ := by rw [← sum_mul, total]
  have t := mul_le_mul_of_nonneg_right big (sub_nonneg.mpr le)
  linarith

/-- Lower-bound the second moment of the retained fraction. -/
theorem second {I : Type*} [Fintype I] (p g : I → ℚ)
    (hp : ∀ i, 0 ≤ p i) (one : ∑ i, p i = 1)
    (lower : 11/32 ≤ ∑ i, p i * g i) :
    1/16 < (2/3) * ∑ i, p i * (g i)^2 := by
  have h : (∑ i, (p i * (g i)^2 - (11/16)*(p i * g i) + (121/1024)*p i)) ≥ 0 := by
    apply sum_nonneg
    intro i _
    have z := mul_nonneg (hp i) (sq_nonneg (g i - 11/32))
    linarith
  rw [sum_add_distrib, sum_sub_distrib, ← mul_sum, ← mul_sum, one] at h
  linarith

/-- The two independent corrections leave the desired three parts. -/
theorem split (a b c h k : ℚ) :
    ((a+b+h)+(a+b-h)+(a+k+c)-(a+k-c))/2 = a+b+c := by ring

#print axioms crossing
#print axioms trim
#print axioms second
#print axioms split

end EdgeCharge
