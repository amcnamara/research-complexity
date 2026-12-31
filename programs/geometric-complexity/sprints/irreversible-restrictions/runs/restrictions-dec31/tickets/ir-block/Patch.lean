import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ReceiverPatch

noncomputable section

def H (x : ℝ) := max x 0
def shrink (x s : ℝ) := H (x-s) - H (-x-s)
def move (x s : ℝ) := if 0 < x then x+s else if x < 0 then x-s else 0

/-- The old copy sees the desired retained coordinate after shifting
outwards by the same amount as will subsequently be removed. -/
theorem undo (x s : ℝ) (hs : 0 ≤ s) : shrink (move x s) s = x := by
  unfold shrink move H
  rcases lt_trichotomy x 0 with neg | eq | pos
  · rw [if_neg (not_lt.mpr neg.le), if_pos neg, max_eq_right (by linarith : x-s-s ≤ 0),
      max_eq_left (by linarith : 0 ≤ -(x-s)-s)]
    ring
  · simp [eq]
  · rw [if_pos pos, max_eq_left (by linarith : 0 ≤ x+s-s),
      max_eq_right (by linarith : -(x+s)-s ≤ 0)]
    ring

/-- The shared lift on auxiliary prices commutes with the new trimming scale. -/
theorem lift (x s : ℝ) (hs : 0 ≤ s) :
    shrink (-H (move x s / 3)) (s / 3) = -H (x / 3) := by
  by_cases pos : 0 < x
  · have eq : -H (move x s / 3) = move (-H (x/3)) (s/3) := by
      unfold move H
      rw [if_pos pos, max_eq_left (by linarith : 0 ≤ (x+s)/3),
        max_eq_left (by linarith : 0 ≤ x/3), if_neg (by linarith : ¬0 < -(x/3)),
        if_pos (by linarith : -(x/3) < 0)]
      ring
    rw [eq, undo _ _ (by linarith)]
  · have le : move x s ≤ 0 := by
      unfold move
      rw [if_neg pos]
      split <;> linarith
    unfold shrink H
    rw [max_eq_right (by linarith : move x s / 3 ≤ 0),
        max_eq_right (by linarith : x / 3 ≤ 0)]
    simp

/-- Surjectivity uses a common shift, not one root choice per coordinate. -/
theorem commonShift (d : ℝ → ℝ) (s : ℝ) (hs : 0 ≤ s) (hn : 0 ≤ d 0)
    (zero : d s = 0) (cont : Continuous d) :
    ∃ a ∈ Set.Icc (0:ℝ) s, 4*d a = a := by
  let f : ℝ → ℝ := fun a => a - 4*d a
  have hf : Continuous f := continuous_id.sub (continuous_const.mul cont)
  have bounds : (0:ℝ) ∈ Set.Icc (f 0) (f s) := by
    unfold f
    constructor <;> linarith
  obtain ⟨a, ha, he⟩ := intermediate_value_Icc hs hf.continuousOn bounds
  exact ⟨a, ha, (sub_eq_zero.mp he).symm⟩

/-- One extra term changes the inactive gap differently in the two executions. -/
theorem inactive (f p : ℝ) (np : 0 ≤ p) (allowed : p ≤ H (-f)) :
    H (f-2*H (-f)+p) = H f := by
  unfold H at *
  rcases le_total f 0 with h | h
  · rw [max_eq_left (by linarith : 0 ≤ -f)] at allowed ⊢
    rw [max_eq_right (by linarith : f-2*(-f)+p ≤ 0), max_eq_right h]
  · rw [max_eq_right (by linarith : -f ≤ 0)] at allowed ⊢
    rw [le_antisymm allowed np]
    simp

/-- All three true readings agree on the output, while the aggregate and
the uncorrected trial use different recovered values of the inner maximum. -/
theorem execution (f trial : ℝ) :
    let p := H (-f)
    let anchor := f-2*p+p
    let left := f-2*p+0
    let right := f-2*p+p
    H left = H f ∧ H right = H f ∧ H anchor = H f ∧
    left+right-anchor = f-2*p ∧ trial-2*(-trial) = 3*trial := by
  dsimp
  have nn : 0 ≤ H (-f) := le_max_right _ _
  have one := inactive f 0 le_rfl nn
  have two := inactive f (H (-f)) nn le_rfl
  exact ⟨one,two,two,by ring,by ring⟩

#print axioms undo
#print axioms lift
#print axioms commonShift
#print axioms inactive
#print axioms execution

end
end ReceiverPatch
