import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace RandomReveal

/-- Conditional averaging over unread sets at fixed reveal time. -/
theorem reveal {ι : Type*} [Fintype ι] (p gap loss : ι → ℝ)
    (g b : ℝ) (hp : ∀ i, 0 ≤ p i) (hn : ∑ i, p i = 1)
    (hb : ∑ i, p i * loss i = b)
    (ht : ∀ i, g ≤ gap i + loss i) :
    (max (g-b) 0)^2 ≤ ∑ i, p i * (gap i)^2 := by
  let t := max (g-b) 0
  have ht0 : 0 ≤ t := le_max_right _ _
  have eq : t^2 = 2*t*g - t^2 - 2*t*b := by
    dsimp [t]
    rcases le_total (g-b) 0 with h | h
    · rw [max_eq_right h]
      ring
    · rw [max_eq_left h]
      ring
  change t^2 ≤ _
  calc
    _ = ∑ i, ((2*t*g - t^2) * p i - (2*t) * (p i * loss i)) := by
      rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hn, hb, mul_one]
      exact eq
    _ ≤ _ := by
      apply Finset.sum_le_sum
      intro i _
      have a := mul_le_mul_of_nonneg_left (ht i) (show 0 ≤ 2*t by positivity)
      have z : 2*t*g - t^2 - 2*t*loss i ≤ (gap i)^2 := by
        linarith [sq_nonneg (gap i - t)]
      linarith [mul_le_mul_of_nonneg_left z (hp i)]

/-- A conditional affinity can pay the exponential charge at a prefix. -/
theorem step (a d : ℝ) (h : a ≤ 1 - d^2/2) :
    a * Real.exp (d^2/2) ≤ 1 := by
  have z : a ≤ Real.exp (-(d^2/2)) := by
    linarith [Real.add_one_le_exp (-(d^2/2))]
  apply (mul_le_mul_of_nonneg_right z (Real.exp_pos _).le).trans
  rw [← Real.exp_add, neg_add_cancel, Real.exp_zero]

#print axioms reveal
#print axioms step
end RandomReveal
