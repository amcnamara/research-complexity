import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SuffixSigned

/-- Two roots one step apart on a single parity lattice. -/
theorem paired (x t : ℝ) :
    (x-(t-1))*(x-(t+1)) = ((x-1)-t)*((x+1)-t) := by ring

/-- Opposite evaluations of a symmetric two-bit slice. The final term
is the two-point Fourier energy in a specified coordinate. -/
theorem twoBit (a b c : ℝ) :
    (a^2+2*b^2+c^2)/2 - 5*(b^2+c^2) ≤ (a-2*b+c)*(a+2*b+c) := by
  nlinarith [sq_nonneg (a+2*c), sq_nonneg c]

/-- Averaging the slice is positive at low degree. -/
theorem average (norm influence corr : ℝ)
    (degree : 10*influence ≤ norm)
    (slices : norm/2-5*influence ≤ corr) : 0 ≤ corr := by
  linarith

/-- Opposite parity classes have the same second moment when the
missing character has zero coefficient in the square. -/
theorem balance (a b : ℝ) (orth : a - b = 0) : a = b := sub_eq_zero.mp orth

/-- A strict trace margin remains after the diagonal blocks are paid. -/
theorem reserve (h k : ℝ) (hh : 1 ≤ h) (many : 2*h^2 ≤ k) :
    h*(k-1+2*h) < (h+1)*k := by
  linarith

/-- A negative trace of the completed list would contradict the
common nonnegative average over all products. -/
theorem diagonal (n e t p c : ℝ) (hn : 0 < n) (he : 0 < e)
    (bound : t^2 < (n*e)^2) (eq : p = t - n*e) (hc : 0 ≤ c) :
    p - c < 0 := by
  by_contra h
  have h₁ : n*e ≤ t := by linarith
  have h₂ : 0 ≤ n*e := (mul_pos hn he).le
  exact (not_le.mpr bound) (pow_le_pow_left₀ h₂ h₁ 2)

#print axioms paired
#print axioms twoBit
#print axioms average
#print axioms balance
#print axioms reserve
#print axioms diagonal
end SuffixSigned
