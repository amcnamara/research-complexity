import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace RepeatedTotals

/-- Solving for the Fourier input z that maps to phase w. -/
theorem phase {𝕜 : Type*} [CommRing 𝕜] (q w : 𝕜) :
    q*((1-q)-q*w)+(1-q)*((1-q)*w-q) =
    w*((1-q)*((1-q)-q*w)+q*((1-q)*w-q)) := by ring

/-- Cleared difference of neighboring binomial masses represented
relative to the mass after adding one trial. -/
theorem shift (t q i : ℝ) :
    q*(t-i)-(1-q)*i = t*q-i := by ring

/-- A common noise term of mass A and its shift B appear in opposite
mixtures. Replacing one success probability costs this squared numerator. -/
theorem numerator (q A B : ℝ) :
    ((1-q)*A+q*B-(q*A+(1-q)*B))^2 =
    (1-2*q)^2*(A-B)^2 := by ring

/-- Two terms on rays making angle theta. c is |cos(theta/2)|. -/
theorem cancellation (a b c : ℝ) (ha : 0 ≤ a) (hb : a ≤ b)
    (hc : 0 ≤ c) (hu : c ≤ 1) :
    a^2+b^2+2*a*b*(2*c^2-1) ≤ (a+b-2*(1-c)*a)^2 := by
  have h := mul_nonneg (mul_nonneg ha (sub_nonneg.mpr hb))
    (mul_nonneg hc (sub_nonneg.mpr hu))
  linarith

#print axioms phase
#print axioms shift
#print axioms numerator
#print axioms cancellation
end RepeatedTotals
