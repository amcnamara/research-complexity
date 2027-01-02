import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MarginalFaces

/-- Exchanging two neutral labels yields these core sums. -/
theorem neutral_exchange (r l a b e : ℝ) (hr : 1 < r)
    (ha : a + (r-2)*l = 0) (hb : b + (r-2)*l = 0)
    (hab : a+b+(r-3)*l = 0) (he : a+e+(r-3)*l = 0) :
    l = 0 ∧ a = 0 ∧ b = 0 ∧ e = 0 := by
  have h : (r-1)*l = 0 := by linarith
  have hl := (mul_eq_zero.mp h).resolve_left (sub_ne_zero.mpr hr.ne')
  subst l
  exact ⟨rfl, by linarith, by linarith, by linarith⟩

/-- Coefficients of an opposite pair, using a marker alone and with either
    one or both endpoints, and the pair without a marker. -/
theorem opposite (c m x y mx my xy : ℝ)
    (hm : c+m = 0) (hx : c+m+x+mx = 0) (hy : c+m+y+my = 0)
    (hp : c+x+y+xy = 0) (hmp : c+m+x+y+mx+my+xy = 0) :
    mx = -x ∧ my = -y ∧ xy = 0 ∧ x+y = -c := by
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

/-- Every third endpoint can be adjoined to the opposite pair. -/
theorem third (c x y z xy xz yz : ℝ) (hp : c+x+y+xy = 0)
    (ht : c+x+y+z+xy+xz+yz = 0) : xz + yz = -z := by linarith

/-- The four-edge perturbation reads the product of orientation differences. -/
theorem trade (a b f h : ℝ) :
    a*b+f*h-a*h-b*f = (a-f)*(b-h) := by ring

noncomputable def g (j : ℝ) := (j-1)*(j-2)/2

/-- These two legal patterns provide the padding monomials. -/
theorem padding (x y : ℝ) (hx : x*x = x) (hy : y*y = y) :
    g (1+x+y) = x*y ∧ g (2+x) = x := by
  unfold g
  constructor <;> linarith

/-- A negative cross coefficient is cancelled at the cost of a linear term. -/
theorem residual (a x y : ℝ) :
    a * (x*y) + a*(x*(1-y)) = a*x := by ring

#print axioms neutral_exchange
#print axioms opposite
#print axioms third
#print axioms trade
#print axioms padding
#print axioms residual
end MarginalFaces
