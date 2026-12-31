import Mathlib.Data.Real.Basic

namespace HiddenTriangles

-- x is the payload price. y is the shared integer K times the vertical price.
def left (x y : Int) := max (max 0 x) (2*x + 2*y)
def right (x y : Int) := max (max 0 (3*x)) (4*x + 2*y)

theorem parity (x y : Int) : (left x y + right x y) % 2 = 0 := by
  unfold left right
  omega

-- All middle entries win strictly in exactly the same open sector.
theorem middle (x y : Int) :
    (0 < x ∧ 2*x + 2*y < x) ↔ (0 < 3*x ∧ 4*x + 2*y < 3*x) := by
  omega

theorem test (K : Int) (hk : 1 < K) :
    (2*(-K) + 2*K = 0 ∧ -K < 0 ∧ 3*(-K) < 0 ∧ 4*(-K) + 2*K < 0) ∧
    (0 < 2 ∧ 2*2 - 2*K < 2 ∧ 4*2 - 2*K < 3*2) ∧
    (2*(-1) - 2*K < 0 ∧ 4*(-1) - 2*K < 0) := by
  omega

-- On the right the price -K on the payload and 1 on the vertical
-- coordinate excludes a slope with even one additional payload unit.
theorem gap (K i j a b : Int) (hk : 0 < K) (hij : i < j)
    (ha : 0 ≤ a) (hb : b < K) : b - K*j < a - K*i := by
  have h := Int.mul_le_mul_of_nonneg_left (show i+1 ≤ j by omega) hk.le
  rw [Int.mul_add, Int.mul_one] at h
  omega

/-- Consider two sums X+Y, X+Z with the very same first summand.
    The c functions are one coordinate and p functions one common price.
    At this price both global coordinate extremes of X+Y are attained
    but X+Z has constant coordinate. Then X has zero coordinate width.
    The parameters range over arbitrary points, with no lattice restriction. -/
theorem width {X Y Z : Type}
    (cx px : X → ℝ) (cy py : Y → ℝ) (cz pz : Z → ℝ)
    (l h : X) (u v : Y) (z : Z)
    (low : ∀ x y, cx l + cy u ≤ cx x + cy y)
    (high : ∀ x y, cx x + cy y ≤ cx h + cy v)
    (atL : ∀ x y, px x + py y ≤ px l + py u)
    (atH : ∀ x y, px x + py y ≤ px h + py v)
    (atZ : ∀ w, pz w ≤ pz z)
    (flat : ∀ i j,
      (∀ x w, px x + pz w ≤ px i + pz z) →
      (∀ x w, px x + pz w ≤ px j + pz z) →
      cx i + cz z = cx j + cz z) :
    ∀ x, cx x = cx l := by
  have eq : cx l = cx h := by
    apply add_right_cancel (b := cz z)
    apply flat
    · exact fun x w => add_le_add (le_of_add_le_add_right (atL x u)) (atZ w)
    · exact fun x w => add_le_add (le_of_add_le_add_right (atH x v)) (atZ w)
  intro x
  apply le_antisymm
  · rw [eq]
    exact le_of_add_le_add_right (high x v)
  · exact le_of_add_le_add_right (low x u)

#print axioms parity
#print axioms middle
#print axioms test
#print axioms gap
#print axioms width
end HiddenTriangles
