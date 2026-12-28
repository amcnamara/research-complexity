import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite sums over the positive support and an omission-count comparison. -/
namespace FiniteCounts
open Finset Real

/-- w is the original mass on spanning matrices. Y and Z are the log products
for the long and the thinned lists on that support. -/
theorem thinning {X : Type} [Fintype X] (w Y Z : X → ℝ) (a l : ℝ)
    (pos : ∀ i, 0 ≤ w i) (hl : 0 ≤ l) (ha : 0 ≤ a) (hb : a ≤ 1/2)
    (mass : ∑ i, w i ≤ exp (-l))
    (long : ∑ i, w i * exp (Y i) ≤ exp (l/8))
    (approximation : ∀ i, Z i ≤ l/8 + a*Y i) :
    ∑ i, w i * exp (Z i) ≤ exp (-(5*l/16)) := by
  have h : 0 ≤ 1-a := by linarith
  have point (i : X) :
      w i * exp (Z i) * exp (5*l/16) ≤
      (1-a) * (w i * exp l) + a * (w i * exp (Y i) * exp (-(l/8))) := by
    have u := convexOn_exp.2 (Set.mem_univ l) (Set.mem_univ (Y i + -(l/8)))
      h ha (by ring)
    simp only [smul_eq_mul] at u
    have le : Z i + 5*l/16 ≤ (1-a)*l + a*(Y i + -(l/8)) := by
      nlinarith only [approximation i, mul_le_mul_of_nonneg_right hb hl]
    have v := mul_le_mul_of_nonneg_left ((exp_le_exp.mpr le).trans u) (pos i)
    rw [exp_add, exp_add] at v
    linarith only [v]
  have sum := sum_le_sum (s := univ) fun i _ ↦ point i
  rw [sum_add_distrib, ← mul_sum, ← mul_sum, ← sum_mul, ← sum_mul, ← sum_mul] at sum
  have m := mul_le_mul_of_nonneg_right mass (exp_pos l).le
  have n := mul_le_mul_of_nonneg_right long (exp_pos (-(l/8))).le
  rw [← exp_add, neg_add_cancel, exp_zero] at m
  rw [← exp_add, add_neg_cancel, exp_zero] at n
  apply le_of_mul_le_mul_right _ (exp_pos (5*l/16))
  rw [← exp_add, neg_add_cancel, exp_zero]
  linarith only [sum, mul_le_mul_of_nonneg_left m h, mul_le_mul_of_nonneg_left n ha]

/-- The two double counts imply coefficient order for a long fresh tail.
D, E are the means for d-1, d omissions, P, Q the unscaled numerators.
Here m = N-d+1, and c is the lower bound for an extra omission. -/
theorem omission (d w m c D E P Q : ℝ) (width : 0 < d-w)
    (dp : 0 < d) (mp : 0 ≤ m) (hp : 0 ≤ P) (hd : 0 ≤ D)
    (slack : d-w ≤ d*c) (upper : d*E ≤ m*D)
    (lower : m*c*P ≤ (d-w)*Q) :
    P*E ≤ Q*D := by
  apply le_of_mul_le_mul_left _ (mul_pos dp width)
  have u := mul_le_mul_of_nonneg_left upper (mul_nonneg width.le hp)
  have v := mul_le_mul_of_nonneg_right slack (mul_nonneg (mul_nonneg mp hd) hp)
  have z := mul_le_mul_of_nonneg_left lower (mul_nonneg dp.le hd)
  linarith only [u,v,z]

/-- A mixed pair has weight one, a singleton weight one half. The total
weight of a coset with x and y positions of the two colors is (x+y)^2/2. -/
theorem mixture (x y : ℝ) :
    x*y ≤ (x*(x-1)/2 + y*(y-1)/2 + x*y + (x+y)/2)/2 := by
  nlinarith [sq_nonneg (x-y)]

/-- Summing the table lower bound 2 minus the number of mixed pairs.
Each m is the mixed weight, each p the corresponding total weight. -/
theorem balance (p q r a b c : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (hr : 0 ≤ r)
    (ha : a ≤ p/2) (hb : b ≤ q/2) (hc : c ≤ r/2) :
    p*q*r/2 ≤ 2*p*q*r - a*q*r - p*b*r - p*q*c := by
  linarith only [mul_le_mul_of_nonneg_right ha (mul_nonneg hq hr),
    mul_le_mul_of_nonneg_right hb (mul_nonneg hp hr),
    mul_le_mul_of_nonneg_right hc (mul_nonneg hp hq)]

#print axioms mixture
#print axioms balance
#print axioms thinning
#print axioms omission
end FiniteCounts
