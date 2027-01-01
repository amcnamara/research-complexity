import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

namespace SwitchResidues

def Band (v x y : ℕ) : Prop :=
  x ≡ y [MOD 2^v] ∧ ¬x ≡ y [MOD 2^(v+1)]

theorem unique {v w x y : ℕ} (h : Band v x y) (g : Band w x y) : v = w := by
  rcases lt_trichotomy v w with lt | eq | gt
  · exact (h.2 (g.1.of_dvd (pow_dvd_pow 2 lt))).elim
  · exact eq
  · exact (g.2 (h.1.of_dvd (pow_dvd_pow 2 gt))).elim

/-- The output slot has displacement s, and the final partial shift
    has low residue a, from either s or t. -/
theorem visible {v w i l s t a : ℕ} (hin : Band v i l)
    (hpair : Band w s t) (ha : a = s ∨ a = t)
    (hout : i + s ≡ l + a [MOD 2^(v+1)]) : v = w := by
  rcases ha with h | h
  · rw [h] at hout
    exact (hin.2 (Nat.ModEq.add_right_cancel' _ hout)).elim
  · rw [h] at hout
    refine unique ?_ hpair
    constructor
    · exact hin.1.add_left_cancel (hout.of_dvd (pow_dvd_pow 2 (Nat.le_succ _)))
    · intro hst
      exact hin.2 (hst.add_right_cancel hout)

/-- One positive scale works on the entire finite list of
    mask and extended-vertex pairs. Input c is center loss. -/
theorem common_scale {ι : Type} (c d : ι → ℝ)
    (hc : ∀ i, 0 ≤ c i) (hd : ∀ i, c i = 0 → d i = 0)
    (S : Finset ι) :
    ∃ a : ℝ, 0 < a ∧ ∀ t : ℝ, 0 < t → t ≤ a →
      ∀ i ∈ S, 0 ≤ c i + t * d i := by
  classical
  induction S using Finset.induction_on with
  | empty => exact ⟨1, by norm_num, by simp⟩
  | @insert i S _ ih =>
    obtain ⟨a,ha,h⟩ := ih
    rcases (hc i).eq_or_lt with he | hp
    · refine ⟨a,ha, fun t ht hta j hj => ?_⟩
      rcases Finset.mem_insert.mp hj with e | hj
      · rw [e, hd i he.symm, ← he, mul_zero, add_zero]
      · exact h t ht hta j hj
    · have pos : 0 < |d i| + 1 := by positivity
      refine ⟨min a (c i / (|d i| + 1)), by positivity, fun t ht hta j hj => ?_⟩
      rcases Finset.mem_insert.mp hj with e | hj
      · rw [e]
        have hb := (le_div_iff₀ pos).mp (le_trans hta (min_le_right _ _))
        have hh := mul_le_mul_of_nonneg_left (neg_le_abs (d i)) ht.le
        linarith
      · exact h t ht (le_trans hta (min_le_left _ _)) j hj

#print axioms unique
#print axioms visible
#print axioms common_scale
end SwitchResidues
