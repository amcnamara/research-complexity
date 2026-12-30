import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CommonCorrections

/-- Positive excess over the late cut forces the last included
    middle-half interval to finish. -/
theorem late_test (p x t T : ℝ) (ht : 0 < t) (hx : 16*t ≤ x)
    (late : p-2*t < T) : p-x/4 < T := by linarith

theorem early_test (p x t T : ℝ) (ht : 0 < t) (hx : 16*t ≤ x)
    (early : T < p+2*t) : T < p+x/4 := by linarith

/-- If even the penalized value barely increases, a maximizing
    vertex cannot have a positive half-grid mismatch. -/
theorem frozen (base tilted t miss : ℝ) (ht : 0 < t)
    (grid : miss = 0 ∨ 1/2 ≤ miss)
    (test : tilted < base+t/2)
    (lower : base+t*miss ≤ tilted) : miss = 0 := by
  rcases grid with h | h
  · exact h
  · have := mul_le_mul_of_nonneg_left h ht.le
    linarith

/-- At an accepted selector the shifted singleton is independent
    of the erased price. -/
theorem erased_singleton (a b c r : ℝ) (lo : -r < a+b+c) (hi : a+b+c < r) :
    a - max (-r) (min r (a+b+c)) = -b-c := by
  rw [min_eq_right hi.le, max_eq_right lo.le]
  ring

/-- The active bit has zero coefficient on the frozen face. -/
theorem active_flat (b c x x' : ℝ) :
    (-b-c)*x + b*x + c*x = (-b-c)*x' + b*x' + c*x' := by ring

/-- Support comparison at the same maximizing vertex, including
    the test for strict selection of the added value. -/
theorem same_support (orig shifted bonus dotS dotD r : ℝ)
    (ub : orig ≤ shifted + bonus) (vertex : dotS + dotD ≤ orig)
    (hs : dotS = shifted) (hd : dotD = bonus) (hr : 0 < r) :
    orig = shifted + bonus ∧ shifted + bonus < orig + r := by
  constructor <;> linarith

#print axioms late_test
#print axioms early_test
#print axioms frozen
#print axioms erased_singleton
#print axioms active_flat
#print axioms same_support
end CommonCorrections
