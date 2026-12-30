import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace FractionalPadding

/-- The discarded part of a bounded right inverse is a strict contraction. -/
theorem defect (x e δ : ℝ) (hd : δ ≤ 1 / 128) (hx : 0 ≤ x)
    (he : (1-δ)*e ≤ x/3) : e ≤ (2/5)*x := by
  by_contra! h
  have : 0 ≤ e := by linarith
  nlinarith [mul_nonneg (sub_nonneg.mpr hd) this]

/-- Injectivity of the corrected map on its coefficient space. -/
theorem injective (x : ℝ) (hx : 0 ≤ x) (h : x ≤ (2/5)*x) : x = 0 := by
  linarith

/-- The new coordinates fit strictly inside the spare unit box. -/
theorem cost (x e y δ : ℝ) (hd : δ ≤ 1 / 128)
    (he : e ≤ (2/5)*x) (hy : (1-δ)*y ≤ (1+δ)/3)
    (h : x ≤ y+e) : x ≤ 2/3 := by
  have : y ≤ 2/5 := by
    by_contra! k
    nlinarith [mul_nonneg (sub_nonneg.mpr hd) (show 0 ≤ y by linarith)]
  linarith

/-- Total change in one selector depends on its endpoint totals alone. -/
theorem observed (l r a b w : ℝ) (h : a+b=w) :
    (l-r)*(a-b) = 2*(l*a+r*b)-(l+r)*w := by
  rw [← h]
  ring

/-- Both payments remain nonnegative, even at the smallest weight. -/
theorem spare (w d δ : ℝ) (hw : 1-δ ≤ w) (hd : |d| ≤ 1-δ) :
    0 ≤ (w+d)/2 ∧ 0 ≤ (w-d)/2 ∧ (w+d)/2+(w-d)/2 = w := by
  have b := abs_le.mp hd
  refine ⟨by linarith, by linarith, by ring⟩

/-- A hidden left endpoint receives the entire payment. -/
theorem hidden (w right : ℝ) :
    ((w+w)/2)*0+((w-w)/2)*right-w*0*right = 0 := by ring

/-- Loss at other selector counts decomposes into extra products. -/
theorem other (P k w a f : ℝ) :
    (P-w)+P*((k-1)^2-1)+(w-a)+f = P*(1-k)^2-a+f := by ring

#print axioms defect
#print axioms injective
#print axioms cost
#print axioms observed
#print axioms spare
#print axioms hidden
#print axioms other
end FractionalPadding
