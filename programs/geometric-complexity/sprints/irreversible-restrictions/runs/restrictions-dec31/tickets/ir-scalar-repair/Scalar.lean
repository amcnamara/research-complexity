import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ScalarRepair

noncomputable def hinge (v : ℝ) : ℝ := max v 0

/-- In this order the two raw slots still make sense when the upper
endpoint becomes negative under simultaneous substitution. -/
noncomputable def clip (a v : ℝ) : ℝ := max (-a) (min a v)

noncomputable def send (a b v : ℝ) : ℝ :=
  hinge (v-a) - hinge (-v-a) + clip a (clip b v)

/-- The all-price identity, without any boundedness assumption on v. -/
theorem unchanged {a b : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) (v : ℝ) :
    send a b v = v := by
  unfold send hinge clip
  rcases le_total a v with h | h
  · have h₁ : a ≤ min b v := le_min hab h
    have h₂ : a ≤ max (-b) (min b v) := h₁.trans (le_max_right ..)
    rw [min_eq_left h₂, max_eq_right (by linarith : -a ≤ a),
        max_eq_left (by linarith : 0 ≤ v-a), max_eq_right (by linarith : -v-a ≤ 0)]
    ring
  · rcases le_total v (-a) with hv | hv
    · have h₁ : max (-b) (min b v) ≤ -a :=
        max_le (by linarith) ((min_le_right _ _).trans hv)
      have h₂ := (min_le_right a _).trans h₁
      rw [max_eq_left h₂, max_eq_right (by linarith : v-a ≤ 0),
          max_eq_left (by linarith : 0 ≤ -v-a)]
      ring
    · rw [min_eq_right (h.trans hab), max_eq_right (by linarith : -b ≤ v),
          min_eq_right h, max_eq_right hv, max_eq_right (by linarith : v-a ≤ 0),
          max_eq_right (by linarith : -v-a ≤ 0)]
      ring

/-- The scalar is constant and *each* nonlinearity on this coordinate
has a fixed branch. In particular a raw bypass sees no hidden hinge. -/
theorem frozen {a v : ℝ} (ha : (3:ℝ)/2 ≤ a)
    (hv : -(1:ℝ)/2 < v) (hv' : v < (1:ℝ)/2) :
    let b := 1-a
    hinge (v-a) = 0 ∧ hinge (-v-a) = 0 ∧ min b v = b ∧ clip b v = -b ∧
    min a (clip b v) = -b ∧ clip a (clip b v) = -b ∧ send a b v = -b := by
  intro b
  have bval : b = 1-a := rfl
  have plus : hinge (v-a) = 0 := max_eq_right (by linarith)
  have minus : hinge (-v-a) = 0 := max_eq_right (by linarith)
  have inner : min b v = b := min_eq_left (by linarith)
  have first : clip b v = -b := by
    unfold clip
    rw [inner, max_eq_left (by linarith : b ≤ -b)]
  have outer : min a (clip b v) = -b := by
    rw [first, min_eq_right (by linarith : -b ≤ a)]
  have second : clip a (clip b v) = -b := by
    unfold clip
    rw [show min a (max (-b) (min b v)) = -b from outer,
      max_eq_right (by linarith : -a ≤ -b)]
  exact ⟨plus, minus, inner, first, outer, second, by
    unfold send
    rw [plus, minus, second, sub_zero, zero_add]⟩

theorem normal {L X : ℝ} (hX : 0 ≤ X) (hh : X ≤ L) :
    |X - L/2| ≤ L - |X - L/2| := by
  have h : |X - L/2| ≤ L/2 := abs_le.mpr ⟨by linarith, by linarith⟩
  linarith

theorem truncated {L X : ℝ} (hL : 0 ≤ L) (hX : 0 ≤ X) :
    0 ≤ L - hinge (L-X) ∧ L - hinge (L-X) ≤ L := by
  unfold hinge
  constructor
  · exact sub_nonneg.mpr (max_le (by linarith) hL)
  · exact sub_le_self _ (le_max_right _ _)

theorem many {s : ℝ} (hs : 2 ≤ s) : (3:ℝ)/2 ≤ |s - 1/2| := by
  exact le_trans (by linarith : (3:ℝ)/2 ≤ s - 1/2) (le_abs_self _)

/-- With at least two active centers, either signed propagation at the
monitor or restoring its original hinge forces the same saturation. -/
theorem monitor {X s : ℝ} (hX : X ≤ -1) (hs : 2 ≤ s) :
    (3:ℝ)/2 ≤ |1 - (1-s)*hinge (1-X) - 1/2| ∧
    (3:ℝ)/2 ≤ |1 - hinge (1-X) - 1/2| := by
  rw [show hinge (1-X) = 1-X from max_eq_left (by linarith)]
  constructor
  · apply le_trans _ (le_abs_self _)
    nlinarith [mul_nonneg (sub_nonneg.mpr hs) (show 0 ≤ 1-X by linarith)]
  · apply le_trans _ (neg_le_abs _)
    linarith

/-- A forced positive slot with a negative child gap contributes at
most minus one, including the signed multiple-hit convention. -/
theorem owner {g t : ℝ} (hg : g ≤ -1) (ht : 1 ≤ t) :
    (1-t)*hinge g + t*g ≤ -1 := by
  rw [show hinge g = 0 from max_eq_right (by linarith)]
  nlinarith [mul_nonneg (sub_nonneg.mpr ht) (show 0 ≤ -g by linarith)]

#print axioms unchanged
#print axioms frozen
#print axioms normal
#print axioms truncated
#print axioms many
#print axioms monitor
#print axioms owner

end ScalarRepair
