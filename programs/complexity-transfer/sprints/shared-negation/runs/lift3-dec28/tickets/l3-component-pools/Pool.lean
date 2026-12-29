import Mathlib.Tactic

/-! Forced insertion for an arbitrary family of subsets.  The predicates for a
component, its exposure to marks, and the positive upper tests are separate. -/
namespace LiftThree.ComponentPools

open Finset

variable {X : Type*} [DecidableEq X]

def occupied (V : Finset X) (d : X → ℕ) (b : ℕ) : ℕ :=
  ∑ x ∈ V, min (d x) (b + 1)

def addMark (d : X → ℕ) (M : Finset X) (x : X) : ℕ :=
  d x + if x ∈ M then 1 else 0

/-- Local headroom alone suffices. Extra vertices may be saturated. -/
theorem insertion (V M W : Finset X) (d : X → ℕ) (b : ℕ)
    (wv : W ⊆ V) (wm : W ⊆ M) (hw : ∀ x ∈ W, d x ≤ b) :
    occupied V d b + W.card ≤ occupied V (addMark d M) b := by
  have count : ∑ x ∈ V, (if x ∈ W then 1 else 0 : ℕ) = W.card := by
    rw [← sum_filter]
    have e : V.filter (· ∈ W) = W := by
      ext x
      simp only [mem_filter]
      exact ⟨fun h => h.2, fun h => ⟨wv h, h⟩⟩
    simp [e]
  unfold occupied
  rw [← count, ← sum_add_distrib]
  apply sum_le_sum
  intro x _
  by_cases hx : x ∈ W
  · have h := hw x hx
    simp only [hx, wm hx, if_true, addMark]
    omega
  · simp only [hx, if_false, add_zero, addMark]
    omega

/-- Sound even for an unhelpful or saturated set. -/
theorem no_false_absence (Q t Q' : ℕ) (ht : 0 < t)
    (cut : t * (Q / t + 1) ≤ Q') : Q' ≠ Q := by
  rintro rfl
  have h := (Nat.le_div_iff_mul_le ht).mpr ((Nat.mul_comm _ _).le.trans cut)
  omega

theorem gains_cut (Q t Q' : ℕ) (h : Q + t ≤ Q') :
    t * (Q / t + 1) ≤ Q' := by
  rw [Nat.mul_add, Nat.mul_one]
  exact (Nat.add_le_add_right (Nat.mul_div_le Q t) t).trans h

/-- The forced cut follows even if filling only increases the forced result. -/
theorem exposed (V M W : Finset X) (d : X → ℕ) (b t Q' : ℕ)
    (wv : W ⊆ V) (wm : W ⊆ M) (hw : ∀ x ∈ W, d x ≤ b)
    (many : t ≤ W.card) (forced : occupied V (addMark d M) b ≤ Q') :
    t * (occupied V d b / t + 1) ≤ Q' := by
  exact gains_cut _ _ _ ((Nat.add_le_add_left many _).trans
    ((insertion V M W d b wv wm hw).trans forced))

/-- A step of the partial nonreachability recursion. -/
theorem missing_step {Y : Type*} (possible active cert old truth : Y → Prop)
    (safe : ∀ y, possible y → cert y → ¬active y)
    (ih : ∀ y, active y → old y → truth y)
    (step : ∀ y, possible y → cert y ∨ (active y ∧ old y)) :
    ∀ y, possible y → active y → truth y := by
  intro y hy ha
  rcases step y hy with h | h
  · exact False.elim (safe y hy h ha)
  · exact ih y ha h.2

theorem missing_complete {Y : Type*} (possible active cert old truth : Y → Prop)
    (full : ∀ y, possible y → ¬active y → cert y)
    (ih : ∀ y, active y → truth y → old y)
    (step : ∀ y, possible y → active y → truth y) :
    ∀ y, possible y → cert y ∨ (active y ∧ old y) := by
  intro y hy
  by_cases ha : active y
  · exact Or.inr ⟨ha, ih y ha (step y hy ha)⟩
  · exact Or.inl (full y hy ha)

#print axioms insertion
#print axioms no_false_absence
#print axioms gains_cut
#print axioms exposed
#print axioms missing_step
#print axioms missing_complete
end LiftThree.ComponentPools
