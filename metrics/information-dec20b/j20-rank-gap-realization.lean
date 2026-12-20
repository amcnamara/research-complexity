import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace GapRealization
open Finset

/-- Determinant sign controls the larger root of the observed zero matrix,
    scaled by the reciprocal of the off-symbol observation probability. -/
theorem bracket (d : ℝ) (hd : 0 < d) :
    (149 - (1-d)) * (149-149) - d/2 < 0 ∧
    0 < (149+d - (1-d)) * (149+d-149) - d/2 := by
  constructor <;> nlinarith only [hd, sq_nonneg d]

/-- Projection deficit of any wrong destination in the cyclic indexing. -/
theorem deficit (x y a b t : ℝ)
    (hz : x^2+y^2 ≤ 1) (hw : a^2+b^2 = 1)
    (hd : (3*t)^2 ≤ (x-a)^2+(y-b)^2) :
    9*t^2/2 ≤ 1-(a*x+b*y) := by
  nlinarith only [hz, hw, hd]

/-- Average projection and pointwise deficit force a designated successor
    with probability greater than 99/100. Here t = 1/m. -/
theorem successor {ι : Type*} [Fintype ι] [DecidableEq ι]
    (p v : ι → ℝ) (j : ι) (t : ℝ) (ht : 0 < t)
    (hp : ∀ i, 0 ≤ p i) (hs : ∑ i, p i = 1)
    (hj : v j ≤ 1) (hd : ∀ i, i ≠ j → 9*t^2/2 ≤ 1-v i)
    (ha : 1-t^2/500 ≤ ∑ i, p i*v i) : 99/100 < p j := by
  have h : ∑ i ∈ univ.erase j, p i*(9*t^2/2) ≤
      ∑ i ∈ univ.erase j, (p i - p i*v i) := by
    refine sum_le_sum ?_
    intro i hi
    have he := hd i (mem_erase.mp hi).1
    nlinarith only [mul_le_mul_of_nonneg_left he (hp i)]
  rw [← sum_mul, sum_sub_distrib, sum_erase_eq_sub (mem_univ j),
      sum_erase_eq_sub (mem_univ j), hs] at h
  by_contra! hb
  nlinarith only [h, ha, sq_pos_of_pos ht,
    mul_le_mul_of_nonneg_left hj (hp j), mul_le_mul_of_nonneg_right hb (sq_nonneg t)]

/-- Choose the sign of the small real eigenvector so its largest coordinate
    in modulus is +1 and use the row before that coordinate. -/
theorem excludeSmall {ι : Type*} [Fintype ι] [DecidableEq ι]
    (p v : ι → ℝ) (j : ι)
    (hp : ∀ i, 0 ≤ p i) (hs : ∑ i, p i = 1)
    (hj : 99/100 < p j) (hv : ∀ i, -1 ≤ v i) (hjv : v j = 1)
    (he : ∑ i, p i*v i ≤ 1/149) : False := by
  have h : ∑ i ∈ univ.erase j, p i*(-1) ≤ ∑ i ∈ univ.erase j, p i*v i :=
    sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (hv i) (hp i))
  rw [← sum_mul, sum_erase_eq_sub (mem_univ j), sum_erase_eq_sub (mem_univ j),
      hs, hjv] at h
  linarith only [h, he, hj]

#print axioms bracket
#print axioms deficit
#print axioms successor
#print axioms excludeSmall
end GapRealization
