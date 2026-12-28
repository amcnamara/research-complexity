import Mathlib.Data.Real.Sqrt
import Mathlib.Tactic.Linarith

/- Real inequalities for the one-bit equality test. -/
namespace UnitEquality

noncomputable section

def c : ℝ := 1 - Real.sqrt 2 / 2
def E : ℝ := (3 + Real.sqrt 2) / 14

theorem constants :
    c*c = 2*c - 1/2 ∧ (1+2*c)*E = 1/2 ∧
    1/4 < c ∧ c < 1/2 ∧ E < 19/60 := by
  have h := Real.sq_sqrt (show (0 : ℝ) ≤ 2 by norm_num)
  have hn := Real.sqrt_nonneg (2 : ℝ)
  have hl : 1 < Real.sqrt 2 := by nlinarith
  have hu : Real.sqrt 2 < 43/30 := by nlinarith
  unfold c E
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> nlinarith

/-- Two message cells of masses p and 1-p.  The masses of their respective
diagonal hits are a and b.  Acceptance on independent uniform draws is h. -/
theorem supporting_line (p a b h : ℝ)
    (ha : 0 ≤ a) (ha' : a ≤ p) (hb : 0 ≤ b) (hb' : b ≤ 1-p)
    (hh : p*a + (1-p)*b ≤ h) :
    2*c*(a+b)-h ≤ c*c := by
  by_cases h₁ : 0 ≤ 2*c-p
  · have x := mul_le_mul_of_nonneg_left ha' h₁
    by_cases h₂ : 0 ≤ 2*c-(1-p)
    · have y := mul_le_mul_of_nonneg_left hb' h₂
      nlinarith only [hh, x, y, constants.1, sq_nonneg (p-1/2)]
    · have y := mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge h₂) hb
      nlinarith only [hh, x, y, sq_nonneg (p-c)]
  · have x := mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge h₁) ha
    by_cases h₂ : 0 ≤ 2*c-(1-p)
    · have y := mul_le_mul_of_nonneg_left hb' h₂
      nlinarith only [hh, x, y, sq_nonneg (1-p-c)]
    · have y := mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge h₂) hb
      nlinarith only [hh, x, y, sq_nonneg c]

/-- Apply the averaged supporting line at reciprocal alphabet size s. -/
theorem equality_limit (s t u e : ℝ) (hs : s ≤ 1/2)
    (ht : 1-e ≤ t) (hu : u ≤ e)
    (hl : 2*c*t - (s*t+(1-s)*u) ≤ c*c) :
    (1+2*c)*(E-e) ≤ s*(1-2*e) := by
  have x := mul_le_mul_of_nonneg_left ht
    (show 0 ≤ 2*c-s by linarith [constants.2.2.1])
  have y := mul_le_mul_of_nonneg_left hu (show 0 ≤ 1-s by linarith)
  nlinarith only [x, y, hl, constants.1, constants.2.1]

/-- The error penalty from rounding the small cell is quadratic. -/
theorem small_cell (p s : ℝ) (hp : 1/4 ≤ p) (hp' : p ≤ 1/2)
    (hs : 0 ≤ s) (hd : (p-c)^2 ≤ s^2/4) :
    p^2 - p*(1-p)*s ≤ 2*c*p - c*c + s^2/4 - 3*s/16 := by
  have h : 3/16 ≤ p*(1-p) := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hp) (show 0 ≤ 3/4-p by linarith)]
  nlinarith only [mul_le_mul_of_nonneg_right h hs, hd]

/-- An equalized mixture leaves room to round the finite distribution
to fair bits. The inequality uses the weaker correction at 1/m. -/
theorem mixture_slack (s r : ℝ) (hs : 0 ≤ s) (hm : s ≤ 1/16)
    (hr : r ≤ 2*c*(1-r) - c*c + s^2/4 - 3*s/16) :
    r + s/16 ≤ E := by
  have hx : 0 < 1+2*c := by linarith [constants.2.2.1]
  apply le_of_mul_le_mul_left _ hx
  nlinarith only [constants.1, constants.2.1, hr, hs,
    mul_le_mul_of_nonneg_right hm hs,
    mul_le_mul_of_nonneg_right (le_of_lt constants.2.2.2.1) hs]

#print axioms constants
#print axioms supporting_line
#print axioms equality_limit
#print axioms small_cell
#print axioms mixture_slack

end
end UnitEquality
