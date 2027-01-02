import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CanonicalInterval

/-- On every transversal a star at the unused filler has pair
    reading 4-r at each axis, and each filler edge has reading 2. -/
theorem pad (r p L : ℝ) :
    p*(4-r)*(L-2) + 2*(L-1) + 2*((p*(r-4)/2-1)*(L-2)-2) = -2 := by
  ring

/-- Nonnegativity at T and strict exclusion at Y give the scale.
    A and C are the readings at the two genuine controls. -/
theorem squeeze (f y t h a b A C h₁ h₂ c m : ℝ)
    (hy : y+h < 0) (hh : 0 ≤ h)
    (ht : 0 ≤ t) (et : t = y+f)
    (hA : 0 ≤ A) (ea : A = 2*t-a)
    (hC : 0 ≤ C) (eb : C = b+t-m*f-c)
    (hc : 0 ≤ c) (ha : h₁ ≤ h) (hb : 0 ≤ h₂) :
    0 < f ∧ a+h₁ < 2*f ∧ (m-1)*f < b+h₂ := by
  constructor
  · linarith
  constructor <;> linarith

/-- No positivity assumption on the affine part of a compensated
    reading. Validity of the sum on the interval suffices here. -/
theorem subword (v w f u h : ℝ) (hp : 0 ≤ v+u)
    (hy : w+h < 0) (hu : u ≤ h) (hd : w = v+f) : f < 0 := by
  linarith

/-- A widely separated strict value defeats the sum of dominated terms. -/
theorem spread (f m n z : ℝ) (hf : 0 < f) (h : 2*n ≤ m-1)
    (hz : (m-1)*f < z) (hz' : z ≤ n*(2*f)) : False := by
  have h' := mul_le_mul_of_nonneg_right h hf.le
  linarith

#print axioms pad
#print axioms squeeze
#print axioms subword
#print axioms spread
end CanonicalInterval
