import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace WinnerPadding

/-- The coefficient of the separate lower-bound slack is forced. The
two support identities are evaluations at 0 and 1, with all other
variables fixed at a lifted optimum. The second endpoint bound is L. -/
theorem mandatory (c w v L rest : ℝ) (restNN : 0 ≤ rest)
    (vNN : 0 ≤ v) (length : 1 ≤ L)
    (atZero : 0 = v * L + rest)
    (atOne : c = w + v * (L - 1) + rest) : w = c := by
  have : v = 0 := by nlinarith
  rw [this] at atZero atOne
  linarith

/-- The gaps to a vertex of the first polygon and the two nearest
vertices of the second. The argument is in grid units. -/
theorem gaps (K a : ℝ) (k : ℤ) (hk : 0 < K) :
    (K * a^2 - (-(K * (a + k)^2) + a * (2*K*(a+k))) = K * (k:ℝ)^2) ∧
    (K * (a^2 - 1/4) - (-(K * (a + k + 1/2)^2) + a * (2*K*(a+k+1/2)))
      = K * k * (k+1)) ∧ 0 ≤ K * k * (k+1) := by
  refine ⟨by ring, by ring, ?_⟩
  rcases (show k ≤ -1 ∨ 0 ≤ k by omega) with h|h
  · have e : (k:ℝ) ≤ -1 := by exact_mod_cast h
    exact mul_nonneg_of_nonpos_of_nonpos
      (mul_nonpos_of_nonneg_of_nonpos hk.le (by linarith)) (by linarith)
  · have e : 0 ≤ (k:ℝ) := by exact_mod_cast h
    exact mul_nonneg (mul_nonneg hk.le e) (by linarith)

/-- At the two endpoints, the sum and difference of the horizontal
coordinates are coupled. All interpolates use this same linear rule. -/
theorem interval (K a t : ℝ) (lower : -K ≤ t) (upper : t ≤ K) :
    2*K*(a-1/2) ≤ 2*K*a+t ∧ 2*K*a+t ≤ 2*K*(a+1/2) ∧
    (2*K*a+t)-(2*K*a) = t ∧ (2*K*a)+(2*K*a+t) = 4*K*a+t ∧
    -K*(a-1/2)^2 + a*(2*K*(a-1/2)) = K*(a^2-1/4) ∧
    -K*(a+1/2)^2 + a*(2*K*(a+1/2)) = K*(a^2-1/4) := by
  exact ⟨by linarith, by linarith, by ring, by ring, by ring, by ring⟩

/-- Unit slack on the second level is not multiplied by the scale
of the third. These are score changes of a translated column. -/
theorem translate (a b c s ε η : ℝ) (first : a = 0)
    (second : b = -s) (third : c = -1) :
    -a = 0 ∧ -b - s = 0 ∧ -c - 1 = 0 ∧
    -(a + ε * (b + η * c)) = ε * s + ε * η := by
  rw [first, second, third]
  exact ⟨by ring, by ring, by ring, by ring⟩

#print axioms mandatory
#print axioms gaps
#print axioms interval
#print axioms translate
end WinnerPadding
