import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace SharedColumns

/- I indexes (heavy assignment, low-degree character). Y indexes light
   assignments. The same sample list works simultaneously for every i. -/
variable {I Y : Type} [Fintype I] [Fintype Y] [Nonempty Y]

theorem chooseColumn (z : Y → I → ℝ) (μ d : I → ℝ)
    (avg : ∀ i, ∑ y, (z y i - μ i) = 0) :
    ∃ y, (∑ i, (d i - μ i) * (z y i - μ i)) ≤ 0 := by
  have hz : (∑ y, ∑ i, (d i - μ i) * (z y i - μ i)) = 0 := by
    rw [Finset.sum_comm]
    simp only [← Finset.mul_sum, avg, mul_zero, Finset.sum_const_zero]
  apply Classical.byContradiction
  intro h
  have hp : ∀ y, 0 < ∑ i, (d i - μ i) * (z y i - μ i) :=
    fun y => lt_of_not_ge (fun hn => h ⟨y, hn⟩)
  have hpos := Finset.sum_pos (s := Finset.univ) (fun y _ => hp y) Finset.univ_nonempty
  exact (ne_of_gt hpos) hz

def deviation (z : Y → I → ℝ) (μ : I → ℝ) (ys : List Y) (i : I) : ℝ :=
  (ys.map (fun y => z y i - μ i)).sum

theorem sharedSample (z : Y → I → ℝ) (μ : I → ℝ) (R : ℝ)
    (avg : ∀ i, ∑ y, (z y i - μ i) = 0)
    (budget : ∀ y, ∑ i, (z y i)^2 ≤ R) (n : ℕ) :
    ∃ ys : List Y, ys.length = n ∧
      (∑ i, (deviation z μ ys i)^2) ≤ n * R := by
  induction n with
  | zero => exact ⟨[], rfl, by simp [deviation]⟩
  | succ n ih =>
    obtain ⟨ys, hlen, hold⟩ := ih
    let d := deviation z μ ys
    obtain ⟨y, hy⟩ := chooseColumn z μ d avg
    refine ⟨y :: ys, by simp [hlen], ?_⟩
    have step : ∀ i, (deviation z μ (y :: ys) i)^2 =
        (d i)^2 + (z y i)^2 - (μ i)^2 + 2 * ((d i - μ i) * (z y i - μ i)) := by
      intro i
      change (z y i - μ i + d i)^2 = _
      ring
    simp only [step, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
      Nat.cast_succ]
    have hn : 0 ≤ ∑ i, (μ i)^2 := Finset.sum_nonneg (fun i _ => sq_nonneg _)
    change (∑ i, d i ^ 2) ≤ _ at hold
    linarith only [hold, budget y, hy, hn]

end SharedColumns
#print axioms SharedColumns.chooseColumn
#print axioms SharedColumns.sharedSample
