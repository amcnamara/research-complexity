import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Scalar checks for arbitrary column loads. Counts and conditioning
   on the prescribed type are justified separately. -/
namespace Irregular

-- x coordinates with more than C uses consume a share of the frozen set.
theorem share (x C total a h r t : ℝ)
    (hx : 0 ≤ x) (hr : 0 ≤ r)
    (budget : x * C ≤ total * a)
    (cap : 2*t ≤ r * h^2 * C) :
    2*t*x ≤ r * total * a * h^2 := by
  calc
    _ ≤ r * h^2 * C * x := mul_le_mul_of_nonneg_right cap hx
    _ = r * h^2 * (x * C) := by ring
    _ ≤ r * h^2 * (total * a) :=
      mul_le_mul_of_nonneg_left budget (by positivity)
    _ = _ := by ring

-- Cut a common balanced portion of mass r/2 out of the type.
theorem shared (r u : ℝ) (hr : 0 ≤ r) (hu : 0 ≤ u)
    (frac : u * (2-r) = r) :
    r/2 ≤ u ∧ (1-r/2)*(1-u)/2 = (1-r)/2 := by
  constructor <;> nlinarith [mul_nonneg hr hu]

theorem correlation (a l u : ℝ) (ha : 0 ≤ a) (hl : 1 ≤ l)
    (hu : 0 ≤ u) (hi : u ≤ 1/2) :
    u ≤ l*a + u*(1-a)^2 := by
  nlinarith [mul_nonneg (by linarith : 0 ≤ l-2*u) ha,
    mul_nonneg hu (sq_nonneg a)]

-- The tail calculation after clearing positive denominators.
theorem price (r h c t n : ℝ) (hn : 0 ≤ n)
    (hc : c * r * h^2 ≤ 2*t) :
    n * r^3 * c * h^2 ≤ 2 * t * n * r^2 := by
  calc
    _ = (n*r^2) * (c*r*h^2) := by ring
    _ ≤ (n*r^2) * (2*t) := mul_le_mul_of_nonneg_left hc (by positivity)
    _ = _ := by ring

-- A one-count move cannot increase the mass at the integer mean.
theorem exchange (a b p q n : ℝ)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (lt : a ≤ n*p) (gt : n*q ≤ b) :
    a*q ≤ (b+1)*p := by
  nlinarith [mul_le_mul_of_nonneg_right lt hq,
    mul_le_mul_of_nonneg_right gt hp]

#print axioms share
#print axioms shared
#print axioms correlation
#print axioms price
#print axioms exchange
end Irregular
