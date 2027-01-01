import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace ContactSlice

/-- At the fair-coin vertices, the closest integers to both roots give equality. -/
theorem fair (t : ℕ) :
    (t:ℝ) * (t-1) ≤ 3 * ((t:ℝ)^2 - 5*t + 8) := by
  have h : ((t:ℝ)-3) * (t-4) ≥ 0 := by
    rcases Nat.lt_or_ge t 4 with hl|hg
    · have a : (t:ℝ) ≤ 3 := by exact_mod_cast Nat.le_of_lt_succ hl
      exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
    · have a : (t:ℝ) ≥ 4 := by exact_mod_cast hg
      exact mul_nonneg (by linarith) (by linarith)
  nlinarith

theorem quarter (t : ℕ) :
    2 ≤ (t:ℝ)^2 - 5*t + 8 := by
  have h : ((t:ℝ)-2) * (t-3) ≥ 0 := by
    rcases Nat.lt_or_ge t 3 with hl|hg
    · have a : (t:ℝ) ≤ 2 := by exact_mod_cast Nat.le_of_lt_succ hl
      exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
    · have a : (t:ℝ) ≥ 3 := by exact_mod_cast hg
      exact mul_nonneg (by linarith) (by linarith)
  nlinarith

/-- Pointwise comparison with the independent model. -/
theorem compare (g d m e : ℝ) (he : 0 ≤ e) (hd : d ≤ 3*g)
    (lo : -e*d ≤ m-g) (hi : m-g ≤ e*d) :
    (1-3*e)*g ≤ m ∧ m ≤ (1+3*e)*g := by
  have h := mul_le_mul_of_nonneg_left hd he
  constructor <;> linarith

/-- Two selected high labels, conditioned on zero or two hits among them. -/
theorem twoHigh (a b f s v : ℝ) (ha : 0 ≤ a) (ha' : a ≤ 1/4)
    (hb : 1/4 ≤ b) (hb' : b ≤ 1)
    (hf : 1/4 ≤ f) (hf' : f ≤ 1+s) (hs : 0 ≤ s) (hv : 0 ≤ v) :
    (a+s+v)/4 ≤ a*f+(1-a)*s+b*v ∧ a*f+(1-a)*s+b*v ≤ a+s+v := by
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left hf ha, mul_le_mul_of_nonneg_right ha' hs,
      mul_le_mul_of_nonneg_right hb hv]
  · nlinarith [mul_le_mul_of_nonneg_left hf' ha, mul_le_mul_of_nonneg_right hb' hv]

/-- If the higher frequency edge receives the lower coefficient, switching
the two increases the score by at least the recovered mass. -/
theorem inversion (m b h l : ℝ) (hm : 0 ≤ m) (hb : m ≤ b) (hl : l+1 ≤ h) :
    l*b + m ≤ h*b := by
  nlinarith [mul_le_mul_of_nonneg_right hl (hm.trans hb)]

/-- Adding a dilated deficit controls both under- and overpayment. -/
theorem both (m v t C : ℝ)
    (hi : v - m ≤ t) (lo : m-C*v ≤ t) :
    v ≤ m+t ∧ m+t ≤ C*v+2*t := by
  constructor <;> linarith

/-- At a perturbed row the background can contribute at most t to an
edge absent from the original row. The chosen rank can favor that edge. -/
theorem perturbed (m b h l t y T : ℝ) (hb : m ≤ b) (hy : y ≤ t)
    (hl : l+1 ≤ h) (ht : 0 ≤ T) (hs : (h-l)*(b-y) ≤ T) :
    m ≤ T+t := by
  by_cases a : b ≤ y
  · linarith
  · nlinarith [mul_nonneg (show 0 ≤ h-l-1 by linarith) (sub_nonneg.mpr (le_of_not_ge a))]

theorem uniform (s : ℝ) : (s+1)^2/384 ≤ (s^2-9*s+24)/24 := by
  nlinarith [sq_nonneg (15*s-73)]

#print axioms fair
#print axioms quarter
#print axioms compare
#print axioms twoHigh
#print axioms inversion
#print axioms both
#print axioms perturbed
#print axioms uniform

end ContactSlice
