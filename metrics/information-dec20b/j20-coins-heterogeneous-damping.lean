import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace HeterogeneousDamping

theorem roots (g r : ℝ) :
    r^2 - g*r + r*(g-r) = 0 ∧ (g-r)^2 - g*(g-r) + r*(g-r) = 0 := by
  constructor <;> ring

theorem initial (g r : ℝ) (h : g-2*r ≠ 0) :
    ((g-r)-r)/(g-2*r) = 1 ∧ ((g-r)*(-r)-r*(-(g-r)))/(g-2*r) = 0 := by
  constructor <;> field_simp <;> ring

/-- Holding the slow exponential u fixed, the rational coefficients
only require the product r/g. -/
theorem split (g r u v : ℝ) (hg : g ≠ 0) (h : g-2*r ≠ 0) :
    (1-((g-r)*u-r*v)/(g-2*r))/2 =
      (1-(1-r/g)/(1-2*(r/g))*u)/2 + (r/g)/(2*(1-2*(r/g)))*v := by
  have hh : 1-2*(r/g) ≠ 0 := by
    intro he
    apply h
    field_simp at he
    linarith
  field_simp
  ring

/-- Each mixed exponential contains at least one fast mode. -/
theorem decay (a b x g : ℝ) (hb : 1 ≤ b)
    (hg : 1 ≤ g) (hi : x ≤ 1/16) (small : (a+b)*x ≥ -1/8) :
    3/4 ≤ a*x+b*(g-x) := by
  have h1 : b*g ≥ b := by nlinarith
  have h2 : 2*b*x ≤ b/8 := by nlinarith
  linarith

theorem correct (u v h : ℝ) (hu : u ≤ h) (hv : v ≤ h) :
    u + (h-u) + (1-h) = 1 ∧ v + (h-v) + (1-h) = 1 ∧
    0 ≤ h-u ∧ 0 ≤ h-v := by
  constructor
  · ring
  constructor
  · ring
  constructor <;> linarith

#print axioms roots
#print axioms initial
#print axioms split
#print axioms decay
#print axioms correct
end HeterogeneousDamping
