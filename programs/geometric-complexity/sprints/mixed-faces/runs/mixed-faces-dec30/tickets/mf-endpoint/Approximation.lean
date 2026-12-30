import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Approximation

theorem drop (u v : ℝ) (h0 : 1-1/16 ≤ u) (h1 : v ≤ 3/4+1/16) :
    v-u ≤ -1/8 := by linarith

theorem changedWord (w a t v v₀ : ℝ) (hw : 1 ≤ w)
    (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hl : 0 ≤ t) (hu : t ≤ 1 + w/2) (he : |v-t| ≤ a/16)
    (he₀ : |v₀-a| ≤ a/16) :
    -2*w ≤ v-v₀ ∧ v-v₀ ≤ 2*w := by
  rw [abs_le] at he he₀
  constructor <;> linarith

/-- The Markov derivative step on a Bernoulli average at 18 deletions. -/
theorem degree (s a q₀ q₁ K : ℝ) (hs : 0 < s)
    (h0 : q₀ ≤ -a/8) (he : -a/16 ≤ 17*a/16+18*q₁)
    (hM : q₁-q₀ ≤ 4*K*(18/s)) : a*s ≤ 1152*K := by
  have h : a/16 ≤ 4*K*(18/s) := by linarith
  rw [← mul_div_assoc] at h
  have h2 := (le_div_iff₀ hs).mp h
  linarith

theorem approximateIndicator (u v : ℝ) (hu : |u| ≤ 1) (hv : 17 ≤ v) :
    |u/v| ≤ 1/16 := by
  rw [abs_div, abs_of_pos (by linarith : 0 < v)]
  exact (div_le_iff₀ (by linarith : 0 < v)).mpr (by linarith)

/-- Decomposition of nonnegative bit prices on a scaled cube. -/
theorem payment (w u p q : ℝ) (hl : 0 ≤ u) (hu : u ≤ w)
    (hp : 0 ≤ p) (hq : 0 ≤ q) :
    0 ≤ p*(w-u)+q*u ∧ p*(w-u)+q*u = p*w+(q-p)*u := by
  constructor
  · exact add_nonneg (mul_nonneg hp (sub_nonneg.mpr hu)) (mul_nonneg hq hl)
  · ring

#print axioms drop
#print axioms changedWord
#print axioms degree
#print axioms approximateIndicator
#print axioms payment

end Approximation
