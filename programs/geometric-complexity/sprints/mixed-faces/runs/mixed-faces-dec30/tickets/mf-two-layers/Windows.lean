import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MixedWindows

noncomputable def sat (x : ℝ) := min 1 (max x 0)
noncomputable def capacity (x y : ℝ) := min (sat (16*x-1)) (1-sat (32*y))
noncomputable def response (z p : ℝ) := max (z-p) 0 - max (-z-p) 0
noncomputable def window (z a b : ℝ) :=
  max (z-a) 0 - max (z-b) 0 - max (-z-a) 0 + max (-z-b) 0

theorem room {x y : ℝ} (h : 0 < capacity x y) :
    1/16 < x ∧ y < 1/32 ∧ sat (32*x-1) = 1 ∧ sat (32*y-1) = 0 := by
  obtain ⟨h₁,h₂⟩ := lt_min_iff.mp h
  unfold sat at *
  have hx : 0 < 16*x-1 := (lt_max_iff.mp (lt_min_iff.mp h₁).2).resolve_right (lt_irrefl _)
  have hy : min (1 : ℝ) (max (32*y) 0) < 1 := by linarith
  have ht := (min_lt_iff.mp hy).resolve_left (lt_irrefl _)
  have hu := (max_lt_iff.mp ht).1
  refine ⟨by linarith, by linarith, min_eq_left ?_, ?_⟩
  · exact le_trans (by linarith) (le_max_left _ _)
  · rw [max_eq_right (by linarith : 32*y-1 ≤ 0), min_eq_right zero_le_one]

theorem full {x : ℝ} (h : 1/8 ≤ x) : capacity x 0 = 1 := by
  have hx : 1 ≤ max (16*x-1) 0 := le_trans (by linarith) (le_max_left _ _)
  simp [capacity, sat, min_eq_left hx]

theorem noChange (z a : ℝ) : window z a a = 0 := by
  unfold window
  ring

theorem ends {z : ℝ} (hz : |z| ≤ 1) : response z 0 - response z 1 = z := by
  obtain ⟨hl,hr⟩ := abs_le.mp hz
  unfold response
  rw [max_eq_right (by linarith : z-1 ≤ 0), max_eq_right (by linarith : -z-1 ≤ 0)]
  rcases le_total 0 z with h|h
  · rw [max_eq_left (by linarith : 0 ≤ z-0), max_eq_right (by linarith : -z-0 ≤ 0)]
    ring
  · rw [max_eq_right (by linarith : z-0 ≤ 0), max_eq_left (by linarith : 0 ≤ -z-0)]
    ring

/-- When the prefix advances, the sum must be the isolated strip. All
    other summands can use arbitrary residuals. -/
theorem repair (n : ℕ) (p v : ℕ → ℝ) {z : ℝ} (hz : |z| ≤ 1)
    (start : p 0 = 0) (finish : p n = 1)
    (active : ∀ i < n, p i ≠ p (i+1) → v i = z) :
    ∑ i ∈ Finset.range n, window (v i) (p i) (p (i+1)) = z := by
  have step : ∀ i ∈ Finset.range n,
      window (v i) (p i) (p (i+1)) = response z (p i) - response z (p (i+1)) := by
    intro i hi
    by_cases h : p i = p (i+1)
    · rw [h, noChange, sub_self]
    · rw [active i (Finset.mem_range.mp hi) h]
      unfold window response
      ring
  rw [Finset.sum_congr rfl step]
  have tel (k : ℕ) : ∑ i ∈ Finset.range k, (response z (p i) - response z (p (i+1))) =
      response z (p 0) - response z (p k) := by
    induction k with
    | zero => simp
    | succ k ih =>
      rw [Finset.sum_range_succ, ih]
      ring
  rw [tel, start, finish, ends hz]

#print axioms room
#print axioms full
#print axioms noChange
#print axioms ends
#print axioms repair
end MixedWindows
