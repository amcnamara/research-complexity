import Mathlib.MeasureTheory.Measure.Haar.NormedSpace

namespace MarkovParity

theorem bridge (r a b : ℝ) :
    (1+r*a)*(1+r*b) - (1-r*a)*(1-r*b) = 2*r*(a+b) ∧
    (1+r*a)*(1+r*b) + (1-r*a)*(1-r*b) = 2*(1+r*r*a*b) := by
  constructor <;> ring

theorem active (r : ℝ) :
    ((1+r^2)/2)/2 * (3/8 * (2*r/(1+r^2))) = 3*r/16 := by
  have hp : 0 < 1+r^2 := by positivity
  field_simp
  ring

theorem clusters (r : ℝ) :
    1-(1-r)^2-2*(r*(1-r)^2) = 3*r^2-2*r^3 := by ring

theorem price (H J c t m u g e f : ℝ) (hw : t*(u-g)-e ≤ H)
    (hj : H ≤ c+J) (hp : c + 3/8*(t*m) ≤ t*u+f) :
    t*(3/8*m-g)-e-f ≤ J := by
  linarith

#print axioms bridge
#print axioms active
#print axioms clusters
#print axioms price
end MarkovParity
