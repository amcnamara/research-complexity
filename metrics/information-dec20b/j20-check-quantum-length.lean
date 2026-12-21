import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RenewalCheck
open Finset

/-- Prefix masses p carry an opposite final-bit change of size x. -/
theorem noisyTV {ι : Type} (s : Finset ι) (p : ι → ℝ) (x : ℝ)
    (hn : ∀ i, 0 ≤ p i) (hp : ∑ i ∈ s, p i = 1) (hx : 0 ≤ x) :
    (∑ i ∈ s, (|p i * (199*x-x)/200| + |p i * (x-199*x)/200|))/2 =
      99*x/100 := by
  have h : ∀ i, |p i * (199*x-x)/200| + |p i * (x-199*x)/200| =
      p i * (198*x/100) := by
    intro i
    have v := mul_nonneg (hn i) hx
    rw [abs_of_nonneg (by linarith only [v]),abs_of_nonpos (by linarith only [v])]
    ring
  simp_rw [h]
  rw [← sum_mul, hp]
  ring

/-- Classify the entire word through a censored product experiment. -/
theorem censor (p q p' q' : ℝ) (h : 1 - 1/33 ≤ p-q)
    (h1 : |p-p'| ≤ 1/128) (h2 : |q-q'| ≤ 1/128) :
    61/64 ≤ p'-q' := by
  linarith [(abs_le.mp h1).2, (abs_le.mp h2).1]

/-- Frobenius comparison after squaring and clearing the common scale. -/
theorem margin (m : ℝ) (hm : 1 ≤ m) : 2*m-1 < 4*m := by
  linarith

#print axioms noisyTV
#print axioms censor
#print axioms margin

end RenewalCheck
