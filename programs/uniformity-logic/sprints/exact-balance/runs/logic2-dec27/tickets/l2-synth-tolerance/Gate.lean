import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace ToleranceGate

/-- x,y are the two densities in increasing order, z is the joint density.
    The second alternative complements both inputs and swaps their roles. -/
theorem orient (x y z : ℚ) (hxy : x ≤ y) (hz : z ≤ x)
    (lo : 1/16 ≤ x+y-2*z) (hi : x+y-2*z ≤ 1/2) :
    (y ≤ 3/4 ∧ z ≤ 31/32*y) ∨
    (1-x ≤ 3/4 ∧ 1-x-y+z ≤ 31/32*(1-x)) := by
  by_cases h : y ≤ 3/4
  · exact Or.inl ⟨h, by linarith⟩
  · exact Or.inr ⟨by linarith, by linarith⟩

/-- Elementary substitute for an exponential approximation at the median. -/
theorem inverse (v : ℚ) (hv' : v ≤ 1) (m : ℕ) :
    (1 + m*v) * (1-v)^m ≤ 1 := by
  induction m with
  | zero => simp
  | succ m ih =>
    have a : 0 ≤ (m:ℚ)+1 := by positivity
    have h := mul_nonneg (mul_nonneg a (sq_nonneg v)) (pow_nonneg (sub_nonneg.mpr hv') m)
    rw [pow_succ]
    push_cast
    linarith

theorem median (v : ℚ) (hv : 0 ≤ v) (hv' : v ≤ 1) (m : ℕ)
    (on : 1/2 ≤ (1-v)^m) (off : (1-v)^(m+1) < 1/2) :
    m*v ≤ 1 ∧ (1-v)^m < 1/2 + v := by
  have h : 0 ≤ 1 + (m:ℚ)*v := by positivity
  have cap := pow_le_one₀ (sub_nonneg.mpr hv') (sub_le_self (1:ℚ) hv) (n := m)
  rw [pow_succ] at off
  constructor
  · linarith [inverse v hv' m, mul_le_mul_of_nonneg_left on h]
  · linarith [mul_le_mul_of_nonneg_right cap hv]

theorem stepPower (s t w : ℚ) (hs : 0 ≤ s) (hs' : s ≤ 1) (ht : 0 ≤ t)
    (ht' : t ≤ 1) (hw : 0 ≤ w) (h : s ≤ t+w) (m : ℕ) :
    s^m ≤ t^m + m*w := by
  induction m with
  | zero => simp
  | succ m ih =>
    have u := mul_le_mul_of_nonneg_right ih hs
    have v := mul_le_mul_of_nonneg_left h (pow_nonneg ht m)
    have z := mul_le_mul_of_nonneg_right (pow_le_one₀ ht ht' (n := m)) hw
    have k := mul_le_mul_of_nonneg_left hs' (show 0 ≤ (m:ℚ)*w by positivity)
    rw [pow_succ, pow_succ]
    push_cast
    linarith

/-- u,v,t are one-block hit probabilities, including the simultaneous hit.
    No independence between the bits of a pair is required. -/
theorem separate (u v t e : ℚ) (m : ℕ)
    (hu : 0 ≤ u) (hu' : u ≤ 1) (hv : 0 ≤ v) (hv' : v ≤ 1)
    (ht : 0 ≤ t) (h0 : 0 ≤ 1-u-v+t) (h1 : 1-u-v+t ≤ 1)
    (he : 0 ≤ e) (hvE : v ≤ e) (htE : t ≤ v*e)
    (on : 1/2 ≤ (1-v)^m) (off : (1-v)^(m+1) < 1/2) :
    1/2 - 3*e < (1-u)^m + (1-v)^m - 2*(1-u-v+t)^m := by
  have g := mul_nonneg (sub_nonneg.mpr hu') (sub_nonneg.mpr hv')
  have g' : (1-u)*(1-v) ≤ 1 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hu') hv]
  have hit : 1-u-v+t ≤ (1-u)*(1-v)+t := by nlinarith
  have both := stepPower _ _ _ h0 h1 g g' ht hit m
  rw [mul_pow] at both
  obtain ⟨mv, med⟩ := median v hv hv' m on off
  have me := mul_le_mul_of_nonneg_right mv he
  have mt := mul_le_mul_of_nonneg_left htE (show 0 ≤ (m:ℚ) by positivity)
  have a := pow_le_one₀ (sub_nonneg.mpr hu') (sub_le_self (1:ℚ) hu) (n := m)
  have h := mul_nonneg (sub_nonneg.mpr a) (sub_nonneg.mpr on)
  linarith

#print axioms orient
#print axioms inverse
#print axioms median
#print axioms stepPower
#print axioms separate
end ToleranceGate
