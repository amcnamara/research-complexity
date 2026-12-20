import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace LikelihoodTests

theorem progress (g s z score : ℝ) (hg : 0 ≤ g) (hg' : g ≤ 1)
    (hs' : 32*s ≤ g) (hz : 1 + g/2 ≤ z)
    (hscore : z-1 - g/8*z - s ≤ score) : g/4 ≤ score := by
  nlinarith [mul_nonneg hg (sub_nonneg.mpr hg'), mul_nonneg (show 0 ≤ 1-g/8 by linarith) (sub_nonneg.mpr hz)]

theorem stopped (d e g root errors signed : ℝ) (hd : d ≤ 1)
    (he : 0 ≤ e) (hr : (1-2*e)*(1+d/2) ≤ root+signed)
    (hu : root ≤ 1+g/2+errors) :
    d ≤ g + 2*errors + 6*e + 2*signed := by
  nlinarith [mul_nonneg he (sub_nonneg.mpr hd)]

theorem signedCost (load p a c : ℝ) (hp : 0 ≤ p)
    (ha : -a ≤ load) (hc : p*(-a) ≤ c) (hc' : 0 ≤ c) :
    p * max (-a) 0 ≤ p * max load 0 ∧ p * max (-a) 0 ≤ c := by
  constructor
  · exact mul_le_mul_of_nonneg_left (max_le_max ha le_rfl) hp
  · rcases le_total (-a) 0 with h | h
    · rw [max_eq_right h, mul_zero]
      exact hc'
    · rw [max_eq_left h]
      exact hc

#print axioms progress
#print axioms stopped
#print axioms signedCost
end LikelihoodTests
