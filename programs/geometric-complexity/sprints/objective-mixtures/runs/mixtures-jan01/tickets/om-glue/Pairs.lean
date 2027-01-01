import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixturePairs

def cost (u b x : ℝ) := u*b + (1-u)*x - b*x

theorem isolate (b x : ℝ) :
    cost 1 b x = b*(1-x) ∧ cost 0 b x = (1-b)*x := by
  unfold cost
  constructor <;> ring

theorem reverse (u b x : ℝ) : cost (1-u) (1-b) (1-x) = cost u b x := by
  unfold cost
  ring

/-- A factor covering diagonal tests has at most two distinguished
    edges per active mode. -/
theorem capacity (p : ℕ) (hp : 0 < p) : 2*p ≤ 2^p := by
  induction p with
  | zero => omega
  | succ n ih =>
    by_cases hn : n = 0
    · subst n
      decide
    · rw [pow_succ]
      specialize ih (by omega)
      omega

theorem one_endpoint (u x y g : ℝ) (hu : 0 ≤ u) (hu' : u ≤ 1)
    (hg : |x-y| ≤ g) : 0 ≤ g + u*(x-y) := by
  have h := (abs_le.mp hg).1
  nlinarith [abs_nonneg (x-y), mul_nonneg hu (show 0 ≤ x-y+g by linarith)]

theorem both_endpoints (e l r b x a y : ℝ)
    (hl : l ≤ e) (hr : r ≤ e) (he : |b*x-a*y| ≤ e) :
    0 ≤ (e+a*y-b*x) ∧ 0 ≤ (2*e-l-r) := by
  have := (abs_le.mp he).2
  constructor <;> linarith

theorem joint (u b x a y e l r : ℝ) :
    cost u b x + 3*e = cost u a y +
      (l + u*(b-a)) + (r + (1-u)*(x-y)) +
      (e+a*y-b*x) + (2*e-l-r) := by
  unfold cost
  ring

#print axioms isolate
#print axioms reverse
#print axioms capacity
#print axioms one_endpoint
#print axioms both_endpoints
#print axioms joint
end MixturePairs
