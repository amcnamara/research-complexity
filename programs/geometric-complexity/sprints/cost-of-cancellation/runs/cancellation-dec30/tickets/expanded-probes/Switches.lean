import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace SplitSwitches

def gap (t m : ℝ) := t * (2*m^2 - m + 2) + 2*m - 4

/-- Scores of the form "sum of incident totals minus n times my total".
    The Boolean counts t >= 1, m >= 2, t+m >= 5 imply the last alternative. -/
theorem margin (t m : ℝ) (ht : 1 ≤ t) (hm : 2 ≤ m)
    (big : 2 ≤ t ∨ 4 ≤ m) :
    4*(t+m-1)+1 ≤ m*gap t m ∧
    4*(t+m-1)+1 ≤ t*(gap t m - (t+m)*(m-1)) := by
  have a : 0 ≤ m-2 := by linarith
  have b : 0 ≤ t-1 := by linarith
  constructor
  · have h : 8*t ≤ gap t m := by
      unfold gap
      nlinarith [mul_nonneg (show 0 ≤ t by linarith)
        (show 0 ≤ 2*m^2 - m - 6 by nlinarith)]
    nlinarith [mul_le_mul_of_nonneg_left h (show 0 ≤ m by linarith),
      mul_nonneg (show 0 ≤ m-1 by linarith) b]
  · let x := m-2
    let y := t-1
    have hx : 0 ≤ x := a
    have hy : 0 ≤ y := b
    have he : t*(gap t m - (t+m)*(m-1)) - (4*(t+m-1)+1) =
        x^2+x-4+8*y + y*(3*x^2+11*x) + y^2*(2*x^2+6*x+7) := by
      unfold gap x y
      ring
    have h : 0 ≤ x^2+x-4+8*y := by
      rcases big with h | h
      · have : 1 ≤ y := by unfold y; linarith
        nlinarith
      · have : 2 ≤ x := by unfold x; linarith
        nlinarith
    apply sub_nonneg.mp
    rw [he]
    exact add_nonneg (add_nonneg h (by positivity)) (by positivity)

/-- One product gate in the linear relaxation, compared with either binary endpoint. -/
theorem box (s v u : ℝ)
    (h0 : 0 ≤ u) (h1 : u ≤ s) (h2 : u ≤ v) (h3 : s + v - 1 ≤ u) :
    |u| ≤ s ∧ |u-v| ≤ 1-s := by
  rw [abs_of_nonneg h0, abs_of_nonpos (sub_nonpos.mpr h2)]
  constructor <;> linarith

/-- A high-count branch at switch distance e has small true selector surplus
    and covers almost twice the total payload mass in its cross entries. -/
theorem surplus (n e y yy x z y' yy' z' : ℝ)
    (hy : y' ≤ 2*yy') (hz : 2*(x+y-y') ≤ z')
    (e1 : |y-y'| ≤ e) (e2 : |yy-yy'| ≤ (n-1)*e)
    (e3 : |z-z'| ≤ 3*(n-1)*e) :
    y-2*yy ≤ (2*n-1)*e ∧ 2*x-z ≤ (3*n-1)*e := by
  rw [abs_le] at e1 e2 e3
  constructor <;> linarith

#print axioms margin
#print axioms box
#print axioms surplus

end SplitSwitches
