import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace UnknownEfficiency

/-- Attenuation by an arbitrary common transmission is a thinning kernel. -/
theorem thinning (p s z : ℝ) :
    1+p*((1-s+s*z)-1) = 1+(p*s)*(z-1) := by ring

/-- Full-intensity characteristic function squared modulus. -/
theorem damping (p u v : ℝ) (unit : u^2+v^2=1) :
    (1+p*(u-1))^2 + (p*v)^2 = 1-p*(1-p)*((u-1)^2+v^2) := by
  have h := congrArg (fun t : ℝ => p*t) unit
  dsimp at h
  linarith

theorem floor (p : ℝ) (lo : 1/2 ≤ p) (hi : p ≤ 3/4) :
    3/16 ≤ p*(1-p) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hi)]

/-- The two opposed blocks use one unit of true transmission mass. -/
theorem normalization (P Q N L : ℝ) (h : P+Q ≠ 0) (hn : N ≠ 0) (hl : L ≠ 0) :
    N*P*(1/((P+Q)*N)) + L*Q*(1/((P+Q)*L)) = 1 := by
  field_simp
  ring

#print axioms thinning
#print axioms damping
#print axioms floor
#print axioms normalization
end UnknownEfficiency
