import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace LocalReview
open Finset

/-- Each centered monomial occurs in at most L query expansions. -/
theorem energy {ι κ : Type*} (terms : Finset κ) (hit : κ → Finset ι)
    (v : ι → ℝ) (mass : κ → ℝ) (L : ℝ)
    (hm : ∀ j ∈ terms, 0 ≤ mass j)
    (cap : ∀ j ∈ terms, ((hit j).card : ℝ) ≤ L) :
    (∑ j ∈ terms, mass j * (∑ i ∈ hit j, v i)^2) ≤
      L * ∑ j ∈ terms, mass j * ∑ i ∈ hit j, (v i)^2 := by
  rw [mul_sum]
  apply sum_le_sum
  intro j hj
  have cs := sum_mul_sq_le_sq_mul_sq (hit j) (fun _ => (1:ℝ)) v
  simp only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one] at cs
  rw [mul_left_comm L]
  exact mul_le_mul_of_nonneg_left
    (cs.trans (mul_le_mul_of_nonneg_right (cap j hj)
      (sum_nonneg (fun i _ => sq_nonneg (v i))))) (hm j hj)

/-- Modal pruning at a supported tuple. -/
theorem keep {a p t w : ℝ} (ha : 0 < a) (ht : 0 ≤ t) (hp : a ≤ p)
    (hw : t < w) : a*t < p*w := by
  exact lt_of_le_of_lt (mul_le_mul_of_nonneg_right hp ht)
    (mul_lt_mul_of_pos_left hw (ha.trans_le hp))

#print axioms energy
#print axioms keep
end LocalReview
