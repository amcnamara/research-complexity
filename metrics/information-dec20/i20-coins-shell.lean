import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace FixedShell

/-- For each higher harmonic factor, shifting the numerator and denominator
by a common index can only decrease the cross product. -/
theorem factor {m j i : ℝ} (hm : m ≤ j) (hi : 0 ≤ i) :
    (m-i)*j ≤ (j-i)*m := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hm) hi]

/-- The size-j conditioning set occurs outside a j-set and inside a
(j+1)-set. Summation leaves a bounded variation error. -/
theorem adjacent (n j M Mprev outside inside : ℝ) :
    M*((n-j-1)*outside+(j+1)*inside)
      - (Mprev*(n-j)*outside + M*(j+1)*inside)
        = ((M-Mprev)*(n-j)-M)*outside := by ring

/-- Charge the count-entropy error against the spectral and local costs.
B is the message length and J the encoder conditional entropy. -/
theorem charge {B J input target gap weight spectral localCost err : ℝ}
    (hw : 1 ≤ weight) (hs : 0 ≤ spectral) (hl : 0 ≤ localCost)
    (hf : -err ≤ input)
    (chain : target + J + input ≤ B + err)
    (dual : weight * (gap-J) + spectral + localCost ≤
      input + (spectral + localCost)/2 + err) :
    target + gap ≤ B + 2*err := by
  rcases le_total gap J with h|h
  · linarith
  · nlinarith [mul_nonneg (sub_nonneg.mpr hw) (sub_nonneg.mpr h)]

#print axioms factor
#print axioms adjacent
#print axioms charge
end FixedShell
