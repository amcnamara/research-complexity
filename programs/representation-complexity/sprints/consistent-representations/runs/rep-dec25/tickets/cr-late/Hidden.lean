import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

/-! Fix the independent tapes and a finite transcript. The hidden world
can include arbitrary decoder side information. Only the physical input
is passed to the acquisition likelihood. All logarithms are natural. -/

namespace LateDisclosure
open Finset Real

-- The exponential tilt also used in SignedConversation.charge.
private theorem tilt (k m t : ℝ) (hk : 0 ≤ k) (hm : 0 < m) :
    k * t ≤ k * log (k / m) + m * exp t - k := by
  rcases hk.eq_or_lt with h|h
  · simpa [← h] using (mul_pos hm (exp_pos t)).le
  have e := mul_le_mul_of_nonneg_left
    (log_le_sub_one_of_pos (div_pos (mul_pos hm (exp_pos t)) h)) h.le
  rw [log_div (mul_pos hm (exp_pos t)).ne' h.ne',
      log_mul hm.ne' (exp_pos _).ne', log_exp,
      mul_sub, mul_sub, mul_div_cancel₀ _ h.ne', mul_one] at e
  rw [log_div h.ne' hm.ne']
  linarith

variable {Ω S : Type*} [Fintype Ω] [Fintype S]

/-- The contribution at one transcript to an information lower bound.
The physical prior is the pushforward of the hidden world. The success
predicate may inspect more than the acquisition likelihood can see. -/
theorem hidden (p : Ω → ℝ) (π K : S → ℝ) (physical : Ω → S)
    (hp : ∀ w, 0 ≤ p w) (mass : ∑ w, p w = 1)
    (push : ∀ f : S → ℝ, ∑ w, p w * f (physical w) = ∑ s, π s * f s)
    (hk : ∀ s, 0 ≤ K s)
    (m : ℝ) (hm : 0 < m) (mix : ∑ s, π s * K s = m)
    (hit : Ω → Prop) [DecidablePred hit] (δ t : ℝ) (ht : 0 ≤ t)
    (small : (∑ w, if hit w then p w else 0) ≤ δ) :
    t * (∑ w, if hit w then p w * K (physical w) else 0) ≤
      (∑ s, π s * (K s * log (K s / m))) + m * (exp t - 1) * δ := by
  have point (w : Ω) :
      t * (if hit w then p w * K (physical w) else 0) ≤
      p w * (K (physical w) * log (K (physical w) / m)) +
      m * (exp t - 1) * (if hit w then p w else 0) +
      (p w * m - p w * K (physical w)) := by
    by_cases h : hit w
    · simp only [if_pos h]
      linarith only [mul_le_mul_of_nonneg_left (tilt _ m t (hk (physical w)) hm) (hp w)]
    · simp only [if_neg h]
      have b := mul_le_mul_of_nonneg_left (tilt _ m 0 (hk (physical w)) hm) (hp w)
      rw [exp_zero] at b
      linarith only [b]
  have r := sum_le_sum (s := univ) fun w _ => point w
  rw [← mul_sum, sum_add_distrib, sum_add_distrib, sum_sub_distrib,
    ← sum_mul, mass, one_mul, push K, mix, sub_self, add_zero,
    push (fun s => K s * log (K s / m)), ← mul_sum] at r
  exact r.trans (add_le_add_left (mul_le_mul_of_nonneg_left small
    (mul_nonneg hm.le (sub_nonneg.mpr (one_le_exp ht)))) _)

#print axioms hidden
end LateDisclosure
