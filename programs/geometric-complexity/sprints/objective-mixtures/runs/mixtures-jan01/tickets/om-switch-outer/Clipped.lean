import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SwitchClip
open Finset

/-- The conditional mean contracts the 3/2 norm to the 3 norm on
    one coordinate with joint law uniform on 00, 01 and 10. -/
theorem coordinate (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (2*((a^2+b^2)/2)^3+(a^2)^3)/3 ≤ ((2*a^3+b^3)/3)^2 := by
  have p := mul_nonneg (pow_nonneg (sq_nonneg (a-b)) 2)
    (add_nonneg (add_nonneg (sq_nonneg a)
      (mul_nonneg (mul_nonneg (by norm_num : (0:ℝ) ≤ 4) ha) hb)) (sq_nonneg b))
  linarith

/-- A column cannot straddle the threshold on two ordered buckets. -/
theorem one (y a b : ℝ) (hy : 0 ≤ y) (order : a ≤ b)
    (x : 1 < a*y) (z : b*y < 1) : False :=
  (not_lt.mpr (mul_le_mul_of_nonneg_right order hy)) (lt_trans z x)

/-- In the two noncrossing cases retain one bounded product. -/
theorem keep (a b x y : ℝ) (hy : 0 ≤ y) (lo : a ≤ x) (hi : x ≤ b)
    (ok : b*y ≤ 1 ∨ 1 ≤ a*y) :
    (if b*y ≤ 1 then x*y else 1) = min (x*y) 1 := by
  split
  · rename_i h
    exact (min_eq_left ((mul_le_mul_of_nonneg_right hi hy).trans h)).symm
  · rename_i h
    exact (min_eq_right ((ok.resolve_left h).trans
      (mul_le_mul_of_nonneg_right lo hy))).symm

/-- If q_i = u_i^3 and m=t^3, the sum of q_i^(2/3) is at most t. -/
theorem buckets {m : ℕ} (u : Fin m → ℝ) (t : ℝ)
    (pos : ∀ i, 0 ≤ u i) (ht : 0 < t) (size : (m:ℝ) = t^3)
    (small : ∑ i, (u i)^3 ≤ 1) : ∑ i, (u i)^2 ≤ t := by
  have bound : ∀ i, 3*t^2*(u i)^2 ≤ 2*t^3*(u i)^3+1 := by
    intro i
    have z := mul_nonneg (sq_nonneg (t*u i-1))
      (add_nonneg (mul_nonneg (mul_pos (by norm_num : (0:ℝ) < 2) ht).le (pos i)) zero_le_one)
    linarith
  have v := sum_le_sum (s := univ) fun i _ => bound i
  rw [sum_add_distrib, ← mul_sum, ← mul_sum, sum_const, card_univ, Fintype.card_fin,
    nsmul_eq_mul, size] at v
  apply le_of_mul_le_mul_left _ (show 0 < 3*t^2 by
    exact mul_pos (by norm_num) (pow_pos ht 2))
  linarith [mul_le_mul_of_nonneg_left small (pow_pos ht 3).le]

theorem clip (v x : ℝ) (hx : 0 ≤ x) (hv : |v| ≤ 1) :
    |v| - |x-v| ≤ min x 1 := by
  apply le_min
  · rw [abs_sub_comm]
    linarith [abs_sub_abs_le_abs_sub v x, abs_of_nonneg hx]
  · linarith [abs_nonneg (x-v)]

/-- In these inequalities all layer means are multiplied by d. -/
theorem gap (m0 m1 m2 n0 n1 n2 e dc : ℝ)
    (e0 : e ≤ 1/2000) (diam : dc ≤ 1/2064)
    (mass : 1/43 ≤ m0+m1+m2)
    (tight : n1+n2 ≤ 4*dc+2*e) (approx : m1+m2 ≤ n1+n2+2*e)
    (hit : 0 ≤ n2) (miss : m0-e ≤ n0) :
    1/200 ≤ n0/2-n1 := by linarith

#print axioms coordinate
#print axioms one
#print axioms keep
#print axioms buckets
#print axioms clip
#print axioms gap
end SwitchClip
