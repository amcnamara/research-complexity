import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

namespace PairCut

/-- If the top two rows are not already separated enough, the large
    triangle has a large third-to-fourth degree gap. -/
theorem triangleGate {A B U S g q : ℝ} (hA : B + U ≤ A) (hu : 0 ≤ U)
    (hS : S = A + 2*(B+U)) (hg : g = A - B + U)
    (hq : 2*B - 2*U ≤ q) (small : 10*g < S) :
    2*U < B ∧ B ≤ 8*q - S := by
  constructor <;> linarith

/-- Bound the total remaining mass by the new degree gap.
    The large-gap case needs no positive reduction. -/
theorem gapBound {A B U S g r : ℝ} (hA : B + U ≤ A) (hu : 0 ≤ U)
    (hS : S = A + 2*(B+U)) (hg : g = A - B + U) (hr : 0 ≤ r)
    (enough : 10*g < S → B - 2*U ≤ r) : S - 3*r ≤ 10*g := by
  rcases lt_or_ge (10*g) S with h | h
  · linarith [enough h]
  · linarith

/-- The new largest leaf is still the old one, possibly tied. -/
theorem keepLargest {B U r v : ℝ} (hu : 0 ≤ U) (hv : v ≤ U)
    (hB : v ≤ B) (hr : r ≤ max (B - 2*U) 0) : v ≤ B - r := by
  rcases le_total (B - 2*U) 0 with h | h
  · rw [max_eq_right h] at hr
    linarith
  · rw [max_eq_left h] at hr
    linarith

/-- A flipped triangle vertex converts two dissatisfied edges.
    Any outside loss is bounded by twice the outside mass. -/
theorem triangleRepair {x y w before after : ℝ}
    (hw : 0 ≤ w) (hx : w ≤ x) (hy : w ≤ y)
    (gain : 2*(x+y-w) ≤ after - before) : before ≤ after := by linarith

/-- Gather and scatter one component. At full capacity the gathered
    component is the original one, and at partial capacity returning it
    unchanged exactly restores the uncollected portion. -/
noncomputable def clip (a x : ℝ) := max (-a) (min x a)

theorem restore {a x : ℝ} (ha : 0 ≤ a) :
    x - clip a x + clip a (clip a x) = x := by
  have h : clip a x ≤ a := max_le (by linarith) (min_le_right _ _)
  have l : -a ≤ clip a x := le_max_left _ _
  have same : clip a (clip a x) = clip a x := by
    unfold clip at *
    rw [min_eq_left h, max_eq_right l]
  rw [same, sub_add_cancel]

#print axioms triangleGate
#print axioms gapBound
#print axioms keepLargest
#print axioms triangleRepair
#print axioms restore
end PairCut
