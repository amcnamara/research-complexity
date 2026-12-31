import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace Completion

/-- The mixed difference of an absolute linear form, multiplied by four. -/
noncomputable def mixed (a b r : ℝ) :=
  |r+a+b| + |r-a-b| - (|r+a-b| + |r-a+b|)

theorem absPair (x y : ℝ) : |x+y| + |x-y| = 2 * max |x| |y| := by
  rcases le_total |y| |x| with h | h
  · rw [max_eq_left h]
    rcases le_total 0 x with hx | hx
    · rw [abs_of_nonneg hx] at *
      obtain ⟨l, u⟩ := abs_le.mp h
      rw [abs_of_nonneg (by linarith : 0 ≤ x+y), abs_of_nonneg (by linarith : 0 ≤ x-y)]
      linarith
    · rw [abs_of_nonpos hx] at *
      obtain ⟨l, u⟩ := abs_le.mp h
      rw [abs_of_nonpos (by linarith : x+y ≤ 0), abs_of_nonpos (by linarith : x-y ≤ 0)]
      linarith
  · rw [max_eq_right h]
    rcases le_total 0 y with hy | hy
    · rw [abs_of_nonneg hy] at *
      obtain ⟨l, u⟩ := abs_le.mp h
      rw [abs_of_nonneg (by linarith : 0 ≤ x+y), abs_of_nonpos (by linarith : x-y ≤ 0)]
      linarith
    · rw [abs_of_nonpos hy] at *
      obtain ⟨l, u⟩ := abs_le.mp h
      rw [abs_of_nonpos (by linarith : x+y ≤ 0), abs_of_nonneg (by linarith : 0 ≤ x-y)]
      linarith

theorem formula {a b : ℝ} (hab : b ≤ a) (hb : 0 ≤ b) (r : ℝ) :
    mixed a b r = 2 * max |r| (a+b) - 2 * max |r| (a-b) := by
  unfold mixed
  rw [show r+a+b = r+(a+b) by linarith, show r-a-b = r-(a+b) by linarith,
    show r+a-b = r+(a-b) by linarith, show r-a+b = r-(a-b) by linarith,
    absPair, absPair, abs_of_nonneg (by linarith : 0 ≤ a+b),
    abs_of_nonneg (by linarith : 0 ≤ a-b)]

/-- The two residual assignments force different mixed differences whenever
    four entries are nonzero and the largest does not dominate. -/
theorem notQuadratic {a b r t : ℝ} (hab : b ≤ a) (hb : 0 < b)
    (h1 : |r| < |t|) (h2 : a-b < |t|) (h3 : |r| < a+b) :
    mixed a b t < mixed a b r := by
  rw [formula hab hb.le, formula hab hb.le, max_eq_right h3.le, max_eq_left h2.le]
  rcases le_total |t| (a+b) with h | h <;>
    rcases le_total |r| (a-b) with h' | h'
  · rw [max_eq_right h, max_eq_right h']; linarith
  · rw [max_eq_right h, max_eq_left h']; linarith
  · rw [max_eq_left h, max_eq_right h']; linarith
  · rw [max_eq_left h, max_eq_left h']; linarith

/-- The retained mass invariant at the next rank. -/
theorem nextRank {c w s r : ℝ} (hc : 3 ≤ c)
    (hs : s ≤ max (8*c) 19 * w) (hr : w ≤ c*r) :
    s ≤ (8*c*c)*r := by
  rw [max_eq_left (by linarith : 19 ≤ 8*c)] at hs
  rw [mul_assoc]
  exact hs.trans (mul_le_mul_of_nonneg_left hr (by linarith))

/-- If at least half the words win, every missing residual word consumes
    at least one doubly winning fiber. A nonzero quartic would miss too many. -/
theorem noMissedFiber {total empty single double tied : ℕ}
    (partition : total = empty + single + double)
    (many : total ≤ single + 2 * double)
    (both : double ≤ tied) (rare : 16 * tied < total)
    (quartic : empty = 0 ∨ total ≤ 16 * empty) : empty = 0 := by
  omega

/-- The squared factor in the elementary central-binomial product bound. -/
theorem factor {n : ℝ} (h : 1 ≤ n) : (2*n-1)^2 * (n+1) ≤ (2*n)^2 * n := by
  nlinarith

#print axioms absPair
#print axioms formula
#print axioms notQuadratic
#print axioms nextRank
#print axioms noMissedFiber
#print axioms factor
end Completion
