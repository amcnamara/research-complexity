import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace StrongPrivate
open Finset

/-- The total mass removed by assigning each letter to the larger law.
A tie goes to the input law. -/
theorem trim (p v : Fin 4 → ℝ) (hp : ∀ i, 0 ≤ p i) (hv : ∀ i, 0 ≤ v i) :
    (∑ i, min (p i) (v i))^2 ≤ 4 * ∑ i, p i * v i := by
  let s := ∑ i, min (p i) (v i)
  have term (i : Fin 4) :
      8*s*min (p i) (v i) ≤ 16*(p i * v i) + s^2 := by
    have a : (min (p i) (v i))^2 ≤ p i * v i := by
      rw [sq]
      exact mul_le_mul (min_le_left _ _) (min_le_right _ _) (le_min (hp i) (hv i)) (hp i)
    nlinarith [sq_nonneg (4 * min (p i) (v i) - s)]
  have bound := sum_le_sum (s := (univ : Finset (Fin 4))) (fun i _ => term i)
  rw [← mul_sum, sum_add_distrib, ← mul_sum] at bound
  have four : (∑ _ : Fin 4, s^2) = 4*s^2 := by simp
  rw [four] at bound
  change s^2 ≤ _
  nlinarith

theorem combine {r target j g deficit err cost weight : ℝ}
    (hm : 1 ≤ weight) (hd : 0 ≤ deficit + err)
    (chain : target - 1/3 + j + deficit ≤ r + cost)
    (dual : weight * (1/3 - j - cost) ≤ deficit + err)
    (rate : g = target - r) :
    g ≤ 2*cost + err := by
  rcases le_total (j + cost) (1/3) with hj | hj
  · nlinarith [mul_nonneg (sub_nonneg.mpr hm)
      (show 0 ≤ 1/3 - j - cost by linarith)]
  · linarith

#print axioms trim
#print axioms combine
end StrongPrivate
