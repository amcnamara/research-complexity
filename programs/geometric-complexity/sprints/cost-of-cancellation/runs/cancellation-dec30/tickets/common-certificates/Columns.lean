import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace CommonCertificates

/-- Charging a signed term with an integer squared difference is
a mixture with separate row and column coefficients. -/
theorem mix (F G x y D : ℝ) :
    F*G*D^2 + x*y*D =
      (F+x)*(G+y)/4 * (D^2+D) + (F+x)*(G-y)/4 * (D^2-D) +
      (F-x)*(G+y)/4 * (D^2-D) + (F-x)*(G-y)/4 * (D^2+D) := by
  ring

/-- The scalar trilinear identity used inside each block product. -/
theorem trilinear (a b c d e f g h u v w j : ℝ) :
    (a*e + b*g)*u + (a*f + b*h)*v + (c*e + d*g)*w + (c*f + d*h)*j =
      (a+d)*(e+h)*(u+j) + (c+d)*e*(w-j) + a*(f-h)*(v+j) +
      d*(g-e)*(u+w) + (a+b)*h*(v-u) + (c-a)*(e+f)*j +
      (b-d)*(g+h)*u := by
  ring

/-- At an internal node the seven children and the seven extra
readings close exactly. Extras do not recurse. -/
theorem squares (a b c d : ℝ) :
    ((a+d)^2 + a^2 + (b-d)^2 + (c-a)^2 + d^2 + (a+b)^2 + (c+d)^2) +
    ((a-d)^2 + (b+d)^2 + (c+a)^2 + (a-b)^2 + (c-d)^2 + 3*b^2 + 3*c^2) =
      7*(a^2 + b^2 + c^2 + d^2) := by
  ring

/-- The wrong payment cancels from the error between two levels
for each edge, including the production of strictly fractional prices. -/
theorem edgeError (a s t X V e : ℝ) :
    (((1-a)*(X-e)*s*(1-t) + (a*X+(1-a)*e)*(1-s)*t) -
     ((1-a)*(V-e)*s*(1-t) + (a*V+(1-a)*e)*(1-s)*t)) =
    (s*(1-t)-a*s+a*t)*(X-V) := by
  ring

/-- Separated families use two nonnegative terms per coordinate
when the absolute values of x and y are bounded by a and b. -/
theorem opposite (a b x y : ℝ) :
    a*b-x*y = (a-x)*(b+y)/2 + (a+x)*(b-y)/2 := by ring

#print axioms mix
#print axioms trilinear
#print axioms squares
#print axioms edgeError
#print axioms opposite

end CommonCertificates
