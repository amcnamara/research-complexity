import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace ProbeCharge

variable {T J : Type} [Fintype T] [Fintype J]

/-- Both output probabilities predict the base verdict. Couple the same tape
    on the base and the word differing at name j. -/
theorem necessary (p a : T → ℝ) (b visit : T → J → ℝ)
    (hp : ∀ i, 0 ≤ p i)
    (base : 2/3 ≤ ∑ i, p i * a i)
    (flipped : ∀ j, ∑ i, p i * b i j ≤ 1/3)
    (coupled : ∀ i j, a i - b i j ≤ visit i j) :
    (Fintype.card J : ℝ)/3 ≤ ∑ i, p i * ∑ j, visit i j := by
  have one (j : J) : (1:ℝ)/3 ≤ ∑ i, p i * visit i j := by
    have h := Finset.sum_le_sum (s := Finset.univ)
      (fun i _ => mul_le_mul_of_nonneg_left (coupled i j) (hp i))
    simp only [mul_sub, Finset.sum_sub_distrib] at h
    linarith only [h, base, flipped j]
  have h := Finset.sum_le_sum (s := Finset.univ) (fun j _ => one j)
  rw [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, Finset.sum_comm] at h
  simp only [Finset.mul_sum]
  linarith only [h]

#print axioms necessary
end ProbeCharge
