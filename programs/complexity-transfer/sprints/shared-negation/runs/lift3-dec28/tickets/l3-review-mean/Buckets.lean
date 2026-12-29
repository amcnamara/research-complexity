import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! Extract a threshold of the one common count in each weight bucket.
The two indices can denote empty types. Values 0 and N+1 give constants. -/

namespace MeanCheck

variable {X Y : Type}

theorem cuts (wX cX : X → ℕ) (wY cY : Y → ℕ) (b N : ℕ)
    (hb : 0 < b) (hx : ∀ x, cX x ≤ N) (hy : ∀ y, cY y ≤ N)
    (scale : ℝ) (hs : 0 ≤ scale)
    (margin : ∀ x y, (b : ℝ) ≤
      scale * cX x - wX x - (scale * cY y - wY y)) :
    ∃ cut : ℕ → ℕ, (∀ j, cut j ≤ N+1) ∧
      (∀ x, cut (wX x / b) ≤ cX x) ∧ (∀ y, cY y < cut (wY y / b)) := by
  classical
  have order (x y) (same : wX x / b = wY y / b) : cY y < cX x := by
    have gap : wY y < wX x + b := by
      have m := Nat.mod_lt (wY y) hb
      have a := Nat.mod_add_div (wX x) b
      have d := Nat.mod_add_div (wY y) b
      rw [same] at a
      omega
    have h : (wY y : ℝ) < wX x + (b : ℝ) := by exact_mod_cast gap
    by_contra bad
    have le : (cX x : ℝ) ≤ cY y := by exact_mod_cast le_of_not_gt bad
    linarith [mul_le_mul_of_nonneg_left le hs, margin x y]
  let admissible := fun j t => t = N+1 ∨ ∃ x, wX x / b = j ∧ cX x = t
  have exists_cut (j) : ∃ t, admissible j t := ⟨N+1, Or.inl rfl⟩
  refine ⟨fun j => Nat.find (exists_cut j), ?_, ?_, ?_⟩
  · intro j
    rcases Nat.find_spec (exists_cut j) with eq | ⟨x, _, eq⟩
    · exact eq.le
    · exact eq.symm.le.trans (Nat.le_succ_of_le (hx x))
  · exact fun x => Nat.find_min' (exists_cut _) (Or.inr ⟨x, rfl, rfl⟩)
  · intro y
    rcases Nat.find_spec (exists_cut (wY y / b)) with eq | ⟨x, same, eq⟩
    · exact lt_of_lt_of_eq (Nat.lt_succ_of_le (hy y)) eq.symm
    · exact lt_of_lt_of_eq (order x y same) eq

#print axioms cuts

end MeanCheck
