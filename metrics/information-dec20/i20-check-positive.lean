import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Entropy after replacing a proposal by a normalized power.
The posterior may have zeros. The proposal and its power are positive.
The affine log identity encodes normalization on the current section. -/
noncomputable section
namespace PositiveReview
open Real Finset
variable {X : Type} [Fintype X]

def D (u q : X → ℝ) := ∑ i, u i * (log (u i) - log (q i))
def H (u : X → ℝ) := -(∑ i, u i * log (u i))

theorem nonneg (u q : X → ℝ) (hu : ∀ i, 0 ≤ u i)
    (hq : ∀ i, 0 < q i) (mu : ∑ i, u i = 1) (mq : ∑ i, q i = 1) :
    0 ≤ D u q := by
  have step (i : X) : u i - q i ≤ u i * (log (u i) - log (q i)) := by
    rcases (hu i).eq_or_lt with h | h
    · simp only [← h, zero_mul]
      linarith [hq i]
    have a := mul_le_mul_of_nonneg_left
      (log_le_sub_one_of_pos (div_pos (hq i) h)) h.le
    rw [log_div (hq i).ne' h.ne', mul_sub (u i) (_ / u i),
        mul_div_cancel₀ _ h.ne'] at a
    linarith only [a]
  have a := sum_le_sum (s := univ) fun i _ => step i
  rwa [sum_sub_distrib, mu, mq, sub_self] at a

theorem powerIdentity (u q v : X → ℝ) (t c : ℝ)
    (mu : ∑ i, u i = 1) (mv : ∑ i, v i = 1)
    (power : ∀ i, log (v i) = t * log (q i) - c) :
    (1-t) * (H v - H u) = D u v - t * D u q + t * D v q := by
  have step (i : X) :
      (1-t) * (-(v i * log (v i)) - -(u i * log (u i))) =
      u i * (log (u i) - log (v i)) - t * (u i * (log (u i) - log (q i))) +
      t * (v i * (log (v i) - log (q i))) + c * (v i - u i) := by
    rw [power]
    ring
  have all := sum_congr (s₁ := univ) rfl fun i _ => step i
  simp only [sum_add_distrib, sum_sub_distrib, ← mul_sum, sum_neg_distrib, mu, mv,
    sub_self, mul_zero, add_zero] at all
  exact all

theorem retained (u q v : X → ℝ) (t c : ℝ) (ht : 0 ≤ t)
    (hu : ∀ i, 0 ≤ u i) (hq : ∀ i, 0 < q i) (hv : ∀ i, 0 < v i)
    (mu : ∑ i, u i = 1) (mq : ∑ i, q i = 1) (mv : ∑ i, v i = 1)
    (power : ∀ i, log (v i) = t * log (q i) - c) :
    (1-t) * (H u - H v) ≤ t * D u q := by
  have a := powerIdentity u q v t c mu mv power
  have b := nonneg u v hu hv mu mv
  have e := mul_nonneg ht (nonneg v q (fun i => (hv i).le) hq mv mq)
  linarith only [a, b, e]

#print axioms PositiveReview.powerIdentity
#print axioms PositiveReview.retained
end PositiveReview
