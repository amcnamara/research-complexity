import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace JointBound

/-- Score identity with joint entropies x,y,xy and conditional entropies
h=H(X|YZ), k=H(Z|X). -/
theorem raw (t l x y xy h k : ℝ) :
    (1-t)*h + t*(xy-x) + l*k - t*((xy-y)-h) =
    h+l*k+t*(y-x) := by ring

/-- Each nonconstant product basis term loses half its squared mass
or more. p is the probability the coefficient is retained. -/
theorem remove (s p : ℝ) (hs : 0 ≤ s) (hp : p ≤ 1/2) :
    s ≤ 2*((1-p)*s) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hp) hs]

/-- Upper bound after conditioning the second experiment on the first observation. -/
theorem partner {t j j₁ j₂ i i₂ : ℝ} (ht : 0 ≤ t)
    (hs : j ≤ j₁+j₂) (hi : i₂ ≤ i) :
    j - t*i ≤ j₁ + (j₂ - t*i₂) := by
  linarith [mul_le_mul_of_nonneg_left hi ht]

#print axioms raw
#print axioms remove
#print axioms partner
end JointBound
