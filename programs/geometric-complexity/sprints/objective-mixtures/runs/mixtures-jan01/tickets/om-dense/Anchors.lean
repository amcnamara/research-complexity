import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace DenseAnchors

noncomputable def pairs (r : ℝ) : ℝ := r*(r-1)/2

/-- The three zero sets of box coordinates leave room in every dense cap. -/
theorem positive_count (r t : ℝ) (hr : 8 ≤ r) (ht : 2*t ≤ r) :
    11 * (pairs (3*r) - pairs (r-1) - pairs (2*r-1-t) - 1)
      ≤ 8 * pairs (3*r) := by
  have h : 0 ≤ (r-2*t)*(7*r-6-2*t) := mul_nonneg (by linarith) (by linarith)
  unfold pairs
  nlinarith [sq_nonneg (r-8)]

theorem cap_room (d z : ℝ) (hd : 0 < d) (hz : 11*z ≤ 8*d) :
    1.01*z + 0.01*d < 3/4*d := by linarith

/-- On a pool label only one of the anchors has the positive sign.
    The others contribute at least one each to the negative side. -/
theorem weighted_margin (t w other : ℝ) (ht : 4 ≤ t) (hw : w ≤ 2)
    (ho : t-1 ≤ other) : w - other ≤ -(t/4) := by linarith

/-- Explicit sign margin when an endpoint changes the bid adversarially. -/
theorem stable (initial endpoint eps : ℝ) (he : 0 ≤ eps) (hi : 4*eps < initial)
    (diff : initial - endpoint ≤ 4) :
    0 < (1-eps)*initial + eps*endpoint := by nlinarith

/-- The lifted support splits when all extra coordinates fit at one point. -/
theorem support {X Y : Type*} (ok : X → Y → Prop) (f : X → ℝ) (g : Y → ℝ)
    (x0 : X) (y0 : Y) (fits : ∀ y, ok x0 y)
    (first : ∀ x y, ok x y → f x ≤ f x0) (second : ∀ y, g y ≤ g y0) :
    ok x0 y0 ∧ (∀ x y, ok x y → f x + g y ≤ f x0 + g y0) ∧
      (∀ y, f x0 + g y0 - (f x0 + g y) = g y0 - g y) := by
  refine ⟨fits y0, fun x y h => add_le_add (first x y h) (second y), ?_⟩
  intro y
  ring

#print axioms positive_count
#print axioms cap_room
#print axioms weighted_margin
#print axioms stable
#print axioms support
end DenseAnchors
