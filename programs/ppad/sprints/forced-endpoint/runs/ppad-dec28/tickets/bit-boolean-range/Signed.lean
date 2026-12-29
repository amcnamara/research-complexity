import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace SignedWeights
open Finset

-- On a free signature choose the smaller contribution to the signed sum.
-- Preserve agreement by preserving every input that is already Boolean.
theorem extremum {I : Type} (s : Finset I) (weight value : I → ℝ)
    (interval : ∀ i, 0 ≤ value i ∧ value i ≤ 1) :
    ∃ bit : I → ℝ, (∀ i, bit i = 0 ∨ bit i = 1) ∧
      (∀ i, value i = 0 ∨ value i = 1 → bit i = value i) ∧
      ∑ i ∈ s, weight i * bit i ≤ ∑ i ∈ s, weight i * value i := by
  let bit := fun i => if value i = 0 ∨ value i = 1 then value i
                      else if weight i < 0 then (1:ℝ) else 0
  refine ⟨bit, ?_, ?_, ?_⟩
  · intro i
    dsimp only [bit]
    split
    · assumption
    · split <;> simp
  · intro i hi
    exact if_pos hi
  · refine sum_le_sum fun i _ => ?_
    dsimp only [bit]
    split
    · exact le_rfl
    · split
      · rename_i hw
        exact mul_le_mul_of_nonpos_left (interval i).2 hw.le
      · rename_i hw
        exact mul_le_mul_of_nonneg_left (interval i).1 (not_lt.mp hw)

-- For B+1 free votes and threshold h, truncate at t = B+1-h zeroes.
theorem alternating (B t : ℕ) :
    ∑ i ∈ range (t+1), (-1:ℤ)^i * ((B+1).choose i:ℤ) =
      (-1:ℤ)^t * (B.choose t:ℤ) := by
  induction t with
  | zero => simp
  | succ t ih =>
    rw [sum_range_succ, ih, Nat.choose_succ_succ, Int.natCast_add, pow_succ]
    ring

theorem topNonzero (B h : ℕ) (hpos : 1 ≤ h) (hle : h ≤ B+1) :
    (∑ i ∈ range (B+1-h+1), (-1:ℤ)^i * ((B+1).choose i:ℤ)) ≠ 0 := by
  rw [alternating]
  have hc : 0 < B.choose (B+1-h) := Nat.choose_pos (by omega)
  exact mul_ne_zero (pow_ne_zero _ (by decide)) (by positivity)

#print axioms extremum
#print axioms topNonzero
end SignedWeights
