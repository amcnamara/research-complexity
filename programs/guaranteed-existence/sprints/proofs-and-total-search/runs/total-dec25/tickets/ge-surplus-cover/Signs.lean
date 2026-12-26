import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

/-! The star test after fixing pinned orientations and removing overall signs.
The Boolean flag selects a sign test on the current independent coin. -/
namespace SignedStar
noncomputable section

def test : List (Bool × ℝ) → ℝ → ℝ
  | [], a => a
  | (flag, d) :: tail, a =>
    (test tail (a+d) + (if flag then -test tail (a-d) else test tail (a-d))) / 2

theorem form (xs : List (Bool × ℝ)) (hd : ∀ u ∈ xs, |u.2| ≤ 1) :
    (∀ a, test xs a = a) ∨ (∃ c, |c| ≤ 1 ∧ ∀ a, test xs a = c) := by
  induction xs with
  | nil => exact .inl (by intro; rfl)
  | cons x xs ih =>
    obtain ⟨flag, d⟩ := x
    have bound : |d| ≤ 1 := hd (flag, d) (by simp)
    rcases ih (fun u hu => hd u (List.mem_cons_of_mem _ hu)) with h | ⟨c, hc, h⟩
    · cases flag
      · left
        intro a
        simp only [test, h, Bool.false_eq_true, if_false]
        linarith
      · right
        refine ⟨d, bound, ?_⟩
        intro a
        simp only [test, h, if_true]
        linarith
    · right
      cases flag
      · refine ⟨c, hc, ?_⟩
        intro a
        simp only [test, h, Bool.false_eq_true, if_false]
        linarith
      · exact ⟨0, by simp, by intro a; simp [test, h]⟩

theorem bound (xs : List (Bool × ℝ)) (hd : ∀ u ∈ xs, |u.2| ≤ 1)
    (a r : ℝ) (ha : |a| ≤ r) (hr : 1 ≤ r) : |test xs a| ≤ r := by
  rcases form xs hd with h | ⟨c, hc, h⟩
  · rw [h]
    exact ha
  · rw [h]
    exact hc.trans hr

#print axioms form
#print axioms bound
end
end SignedStar
