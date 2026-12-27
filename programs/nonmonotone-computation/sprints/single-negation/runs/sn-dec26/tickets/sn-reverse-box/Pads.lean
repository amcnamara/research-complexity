import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Radial comparison, separated groups and the four kinds of cross edges. -/
namespace ReverseBoxPads

variable {α : Type*}

/-- If the common radius is too small, points in both groups cannot be near z. -/
theorem twoGroups (dist : α → α → ℝ) (cost : α → ℝ)
    (sym : ∀ x y, dist x y = dist y x)
    (tri : ∀ x y z, dist x z ≤ dist x y + dist y z)
    (A B : α → Prop) (z : α) (scale a : ℝ)
    (lowA : ∀ x, A x → cost x ≤ a) (lowB : ∀ x, B x → cost x ≤ a)
    (apart : ∀ x y, A x → B y → scale ≤ dist x y)
    (big : 2*(a + cost z) < scale) :
    (∀ x, A x → cost x + cost z < dist x z) ∨
      (∀ x, B x → cost x + cost z < dist x z) := by
  by_contra! h
  obtain ⟨⟨x, hx, nx⟩, y, hy, ny⟩ := h
  linarith [lowA x hx, lowB y hy, apart x y hx hy, tri x z y, sym z y]

/-- If z is close to the small-radius core, then all top radial outliers
work for this z. The outlier's own cost is subtracted before ranking. -/
theorem radial (dist : α → α → ℝ) (cost : α → ℝ)
    (sym : ∀ x y, dist x y = dist y x)
    (tri : ∀ x y z, dist x z ≤ dist x y + dist y z)
    (p u y z w : α) (scale a r : ℝ)
    (r0 : 0 ≤ r) (small : scale ≤ 2*(a + cost z))
    (low : cost u ≤ a) (large : a ≤ cost y)
    (core : dist p u ≤ r*scale) (near : dist u z ≤ cost u + cost z)
    (far : (4*r+3)*(cost y+cost z) < dist y z)
    (top : dist y p - cost y ≤ dist w p - cost w) :
    cost w + cost z < dist w z := by
  have b : dist p z ≤ (2*r+1)*(cost y + cost z) := by
    have h : scale ≤ 2*(cost y + cost z) := by linarith
    nlinarith [tri p u z, mul_le_mul_of_nonneg_left h r0]
  linarith [tri y p z, tri w z p, sym z p]

/-- The loser group contains both the old losers and the second extra set.
This is what certifies the corner between the added sets. -/
theorem enlarge (edge : α → α → Prop) (U V A B group : α → Prop)
    (old : ∀ y z, U y → V z → edge y z)
    (right : ∀ y z, U y → B z → edge y z)
    (left : ∀ y z, A y → group z → edge y z)
    (sameV : ∀ z, V z → group z) (sameB : ∀ z, B z → group z) :
    ∀ y z, U y ∨ A y → V z ∨ B z → edge y z := by
  intro y z hy hz
  rcases hy with h | h
  · exact hz.elim (old y z h) (right y z h)
  · exact left y z h (hz.elim (sameV z) (sameB z))

#print axioms twoGroups
#print axioms radial
#print axioms enlarge

end ReverseBoxPads
