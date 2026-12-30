import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace BankControls

/-- Row mass can only leak into a given column via an inactive row or
a digit placed outside its own bank. -/
theorem excess (y w g b : ℝ) (hw : w ≤ y) (h : w ≤ g + b) (hb : 0 ≤ b) :
    max (y-g) 0 ≤ b + (y-w) := by
  apply max_le <;> linarith

theorem charge (z x off miss extra bad : ℝ) (ho : off ≤ z-x)
    (hx : extra ≤ bad + off) (nonneg : 0 ≤ miss) (nz : 0 ≤ off) :
    (miss+off)/2 - bad ≤ miss - extra + 2*(z-x) := by linarith

theorem digitDistance (y g : ℝ) (hy : 0 ≤ y) (q : ℝ) (hq : q = 0 ∨ q = 1) :
    |y - q*g| = (1-q)*y + q*(max (g-y) 0 + max (y-g) 0) := by
  rcases hq with rfl | rfl
  · simp [abs_of_nonneg hy]
  · rcases le_total y g with h|h
    · rw [one_mul, abs_of_nonpos (sub_nonpos.mpr h),
        max_eq_left (sub_nonneg.mpr h), max_eq_right (sub_nonpos.mpr h)]
      ring
    · rw [one_mul, abs_of_nonneg (sub_nonneg.mpr h),
        max_eq_right (sub_nonpos.mpr h), max_eq_left (sub_nonneg.mpr h)]
      ring

/-- Conditional product error on one column, including stray mass b. -/
theorem pair (x y v g b i j : ℝ) (hi : i = 0 ∨ i = 1) (hj : j = 0 ∨ j = 1)
    (hb : 0 ≤ b) (h0 : 0 ≤ v) (hx : v ≤ x) (hy : v ≤ y)
    (hc : x + y - (g+b) ≤ v) :
    |v - i*j*g| ≤ |x-i*g| + |y-j*g| + b := by
  rcases hi with rfl | rfl <;> rcases hj with rfl | rfl <;>
    simp only [zero_mul, one_mul, mul_zero, sub_zero] <;>
    apply abs_le.mpr <;> constructor <;>
    linarith [le_abs_self x, le_abs_self y, abs_nonneg x, abs_nonneg y,
      le_abs_self (x-g), le_abs_self (y-g), neg_le_abs (x-g), neg_le_abs (y-g),
      abs_nonneg (x-g), abs_nonneg (y-g)]

theorem penalty (m c l n b s : ℝ) (hm : 4*n ≤ m) (hn : 0 ≤ n)
    (hc : 1 ≤ c-l) (hb : 0 ≤ b) (hs : 0 ≤ s) :
    n*b + n/2*s - m*((c-l)*b+s/2) ≤ -(m/4)*(b+s) := by
  have pos : 0 ≤ m := by linarith
  nlinarith [mul_nonneg pos (mul_nonneg (sub_nonneg.mpr hc) hb),
    mul_nonneg (sub_nonneg.mpr hm) hb, mul_nonneg (sub_nonneg.mpr hm) hs,
    mul_nonneg hn hb, mul_nonneg hn hs]

theorem stable (m r value rounded perturb : ℝ) (hm : 9 ≤ m) (hr : 0 < r)
    (gap : value - rounded ≤ -(m/4)*r) (budget : perturb ≤ 5*r/8) :
    value + perturb < rounded := by nlinarith

theorem carry (a h k : ℝ) (b : h = 0 ∨ h = 1) (bound : |a| ≤ k) :
    max (-k*h) (min (k*h) a) = h*a := by
  rcases b with rfl|rfl
  · simp
  · have p := abs_le.mp bound
    simp [min_eq_right p.2, max_eq_right p.1]

end BankControls

#print axioms BankControls.excess
#print axioms BankControls.charge
#print axioms BankControls.digitDistance
#print axioms BankControls.pair
#print axioms BankControls.penalty
#print axioms BankControls.stable
#print axioms BankControls.carry
