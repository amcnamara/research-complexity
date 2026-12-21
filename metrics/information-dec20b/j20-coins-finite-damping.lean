import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace FiniteDamping

/-- The polynomial in measured amplitudes starts at the first power. -/
theorem amplitude (r v : ℝ) (j : ℕ) (h : 1-2*r*v ≠ 0) :
    let a := (1-r*v)/(1-2*r*v)
    a*(a-1)^j = (r*v)^j*(a/(1-2*r*v)^j) := by
  dsimp
  have e : (1-r*v)/(1-2*r*v)-1 = (r*v)/(1-2*r*v) := by
    field_simp
    ring
  rw [e, div_pow]
  ring

/-- The normalized derivative at order d extracts the (d+1)st moment. -/
theorem derivative_scale (u n r v : ℝ) (d : ℕ) :
    (u*n)^d * (r*v)^(d+1) = r*v^(d+1)*(u*(n*r))^d := by
  rw [pow_succ, pow_succ, mul_pow, mul_pow, mul_pow, mul_pow]
  ring

/-- Bernstein variance from the first two raw moments. -/
theorem variance (y first second mass : ℝ)
    (h : first = y) (h0 : mass = 1) (error : ℝ)
    (h2 : second = y^2 + error) :
    second - 2*y*first + y^2*mass = error := by
  rw [h, h0, h2]
  ring

/-- At y=1 the interpolated coefficient recovers the ideal leading weight. -/
theorem endpoint (r v a : ℝ) (h : v ≠ 0) (ha : a=1/(4*v^2)) :
    r*v*a = r/(4*v) := by
  rw [ha]
  field_simp; ring

#print axioms amplitude
#print axioms derivative_scale
#print axioms variance
#print axioms endpoint
end FiniteDamping
