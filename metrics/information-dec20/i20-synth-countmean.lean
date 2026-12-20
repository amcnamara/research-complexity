import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CountMean

/-- Arbitrary cubic restricted to the three formal increments.
Coincident population indices merely constrain these coefficients. -/
structure Coeff where
  c : ℝ
  x : ℝ
  y : ℝ
  z : ℝ
  xx : ℝ
  yy : ℝ
  zz : ℝ
  xy : ℝ
  xz : ℝ
  yz : ℝ
  xxx : ℝ
  yyy : ℝ
  zzz : ℝ
  xxy : ℝ
  xxz : ℝ
  yyx : ℝ
  yyz : ℝ
  zzx : ℝ
  zzy : ℝ
  xyz : ℝ

def f (a : Coeff) (x y z : ℝ) : ℝ :=
  a.c + a.x*x + a.y*y + a.z*z + a.xx*x^2 + a.yy*y^2 + a.zz*z^2 +
  a.xy*x*y + a.xz*x*z + a.yz*y*z + a.xxx*x^3 + a.yyy*y^3 + a.zzz*z^3 +
  a.xxy*x^2*y + a.xxz*x^2*z + a.yyx*y^2*x + a.yyz*y^2*z +
  a.zzx*z^2*x + a.zzy*z^2*y + a.xyz*x*y*z

theorem contrast (a : Coeff) :
    f a 1 1 1 - f a 0 1 1 - f a 1 0 1 - f a 1 1 0 +
      f a 1 0 0 + f a 0 1 0 + f a 0 0 1 - f a 0 0 0 = a.xyz := by
  unfold f
  ring

theorem diagonal (a : Coeff) :
    f a 1 0 0 + f a (-1) 0 0 + f a 0 1 0 + f a 0 (-1) 0 +
      f a 0 0 1 + f a 0 0 (-1) - 6*a.c = 2*(a.xx+a.yy+a.zz) := by
  unfold f
  ring

def tetra (a : Coeff) (h : ℝ) :=
  f a h h h + f a h (-h) (-h) + f a (-h) h (-h) + f a (-h) (-h) h

set_option maxHeartbeats 800000 in
theorem average (a : Coeff) (h : ℝ) :
    tetra a h = 4*(a.c + h^2*(a.xx+a.yy+a.zz) + h^3*a.xyz) := by
  unfold tetra f
  ring

theorem bound (a : Coeff) (h H : ℝ) (hh : 0 ≤ h)
    (hp : tetra a h ≤ 4*H) (hm : tetra a (-h) ≤ 4*H) :
    h^3*|a.xyz| ≤ H - a.c - h^2*(a.xx+a.yy+a.zz) := by
  rw [average] at hp hm
  rw [← abs_of_nonneg (pow_nonneg hh 3), ← abs_mul]
  exact abs_le.mpr ⟨by linarith, by linarith⟩

#print axioms contrast
#print axioms diagonal
#print axioms average
#print axioms bound
end CountMean
