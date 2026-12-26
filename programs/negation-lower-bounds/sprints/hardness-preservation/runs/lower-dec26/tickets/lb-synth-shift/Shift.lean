import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace PinShift

noncomputable def cost (u v h : ℝ) := (u-v)^2/2 + h

noncomputable def allowance (v : ℝ) :=
  if 2*v ≤ 1 then v^2/2 else v^2/2 - (2*v-1)^2/4

lemma residual (u v h : ℝ) :
    u^2/4 - cost u v h = v^2/2 - (u-2*v)^2/4 - h := by
  unfold cost
  ring

/-- The cap u ≤ 1 matters if the fixed-count displacement exceeds one half. -/
theorem cap (u v h : ℝ) (hu : u ≤ 1) :
    u^2/4 - cost u v h ≤ allowance v - h := by
  rw [residual, allowance]
  split
  · linarith [sq_nonneg (u-2*v)]
  · rename_i hv
    have p := mul_nonneg (sub_nonneg.mpr hu)
      (show 0 ≤ 4*v-1-u by linarith)
    linarith

theorem attain (v h : ℝ) (hv : 0 < v) :
    ∃ u : ℝ, 0 < u ∧ u ≤ 1 ∧ u^2/4 - cost u v h = allowance v - h := by
  unfold allowance
  split
  · rename_i hcap
    refine ⟨2*v, by linarith, hcap, ?_⟩
    rw [residual]
    ring
  · refine ⟨1, zero_lt_one, le_rfl, ?_⟩
    rw [residual]
    ring

theorem criterion (v h gap : ℝ) (hv : 0 < v) :
    (∃ u : ℝ, 0 < u ∧ u ≤ 1 ∧ cost u v h + gap ≤ u^2/4) ↔
      h + gap ≤ allowance v := by
  constructor
  · rintro ⟨u, _, hu, hc⟩
    linarith [cap u v h hu]
  · intro hgap
    obtain ⟨u, hu, hcap, he⟩ := attain v h hv
    exact ⟨u, hu, hcap, by linarith⟩

/-- Cost floor for the conditional forest calculation. -/
theorem third (u v h : ℝ) (hcost : v^2 ≤ h) :
    u^2/3 ≤ cost u v h := by
  unfold cost
  linarith [sq_nonneg (u-3*v)]

/-- A shift of at most u/8 in the other contribution still leaves a
strict quarter gap at the original shift. -/
theorem reserve (u v h : ℝ) (hu : 0 ≤ u)
    (hcost : (max (v-u/8) 0)^2 ≤ h) :
    49*u^2/192 ≤ cost u v h := by
  by_cases he : 0 ≤ v-u/8
  · rw [max_eq_left he] at hcost
    have hh := third (u-u/8) (v-u/8) h hcost
    unfold cost at *
    linarith
  · rw [max_eq_right (le_of_not_ge he)] at hcost
    have h1 : 0 ≤ (u-v)^2 - (7*u/8)^2 := by
      nlinarith [mul_nonneg (show 0 ≤ u/8-v by linarith)
        (show 0 ≤ 15*u/8-v by linarith)]
    unfold cost
    linarith [sq_nonneg u]

#print axioms residual
#print axioms cap
#print axioms attain
#print axioms criterion
#print axioms third
#print axioms reserve
end PinShift
