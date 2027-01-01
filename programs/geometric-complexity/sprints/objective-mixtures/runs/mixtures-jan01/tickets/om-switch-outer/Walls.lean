import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SwitchWalls

/-- After swapping equal-side labels, two fixed companions and
    the common filler sums cancel. -/
theorem swap (ab ac base1 base2 f : ℝ)
    (h : base1 + ab + ac = base2) (h' : base1 + ab + f = base2) : ac = f := by
  linarith

/-- Multiply the old integer combination to preserve every strict sign. -/
theorem preserve (old new weight B : ℝ)
    (h : 1 ≤ old) (d : -B ≤ new) (big : B < weight)
    (pos : 0 ≤ weight) : 0 < weight*old+new := by
  linarith [mul_le_mul_of_nonneg_left h pos]

/-- A nonzero integer residual on a rational grid cannot contract forever. -/
theorem grid (N C a : ℝ) (hN : 0 < N) (hc : 0 < C)
    (ha : 1 ≤ N*a) (bound : C*a ≤ 1) : C ≤ N := by
  have h := mul_le_mul_of_nonneg_left ha hc.le
  linarith [mul_le_mul_of_nonneg_left bound hN.le]

/-- One common residual update on a coordinate, without any assumption
    about preserving the index of a maximizing entry. -/
theorem step (q x y a b v u : ℝ)
    (hq : 0 ≤ q) (hv : |v| ≤ q)
    (h : |x-y| ≤ u) (hab : |a-b| ≤ u) :
    |(q*x-a*v)-(q*y-b*v)| ≤ 2*q*u := by
  rw [show q*x-a*v-(q*y-b*v) = q*(x-y)-(a-b)*v by ring]
  apply (abs_sub _ _).trans
  rw [abs_mul, abs_mul, abs_of_nonneg hq]
  have t := mul_le_mul hab hv (abs_nonneg v) ((abs_nonneg _).trans hab)
  linarith [mul_le_mul_of_nonneg_left h hq]

/-- A zero actual reading forces zero at each live integer digit. -/
theorem vanish (a z : ℝ) (m : ℤ) (ha : 0 < a)
    (h : z = -a*m) (hz : |z| < a) : m = 0 := by
  rw [h, abs_mul, abs_neg, abs_of_pos ha] at hz
  have t : |(m : ℝ)| < 1 := by
    apply lt_of_mul_lt_mul_left _ ha.le
    simpa using hz
  have : |m| < 1 := by exact_mod_cast t
  rw [abs_lt] at this
  omega

/-- Lower bound on the scale of the newly visible word. -/
theorem scale (A P t B q L : ℝ) (ha : 0 < A) (hp : 0 < P)
    (ht : 0 < t) (hb : 0 < B) (hq : 1 ≤ q) (hl : 0 < L)
    (bound : A ≤ B*P*t) : L/B ≤ P*q*t*L/A := by
  apply (div_le_div_iff₀ hb ha).mpr
  have h := mul_le_mul_of_nonneg_left bound hl.le
  have u := mul_le_mul_of_nonneg_left hq
    (mul_nonneg (mul_nonneg (mul_nonneg hp.le ht.le) hl.le) hb.le)
  linarith

/-- Two bounded defects still permit a strictly positive corruption gap. -/
theorem gap (d s : ℝ) (hd : |d-1| ≤ 1/8) (hs : |s| ≤ 1/8) :
    5/16 ≤ d/2 - s := by
  linarith [(abs_le.mp hd).1, (abs_le.mp hs).2]

#print axioms swap
#print axioms preserve
#print axioms grid
#print axioms step
#print axioms vanish
#print axioms scale
#print axioms gap
end SwitchWalls
