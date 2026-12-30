import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.NormNum

namespace AlignedColumns

/-- At the origin-normalized first gate the active value on a stable
set is the sum of its singleton values. All active sets can be moved
to inactive sets by the same nonzero displacement. -/
theorem literal {V : Type*} [DecidableEq V]
    (valid : Finset V → Prop) (one : ∀ i, valid {i})
    (f : V → ℝ) (d : V → ℝ) (live : ∃ S, valid S ∧ (∑ i ∈ S, f i) ≠ 0)
    (bit : ∀ S, valid S → (∑ i ∈ S, f i) = 0 ∨ (∑ i ∈ S, f i) = 1)
    (shift : ∀ S, valid S → (∑ i ∈ S, f i) = 1 →
      ∃ T : Finset V, valid T ∧ (∑ i ∈ T, f i) = 0 ∧
        ∀ j, d j = (if j ∈ S then (1 : ℝ) else 0) - (if j ∈ T then 1 else 0)) :
    ∃ i, d i = 1 ∧ ∀ S, valid S → (∑ j ∈ S, f j) = if i ∈ S then 1 else 0 := by
  have nonneg (j : V) : 0 ≤ f j := by
    have hb := bit {j} (one j)
    simp only [Finset.sum_singleton] at hb
    rcases hb with he | he <;> simp [he]
  obtain ⟨S, hs, hn⟩ := live
  obtain ⟨i, _, hi⟩ := Finset.exists_ne_zero_of_sum_ne_zero hn
  have hi1 : f i = 1 := by
    have hb := bit {i} (one i)
    simp only [Finset.sum_singleton] at hb
    exact hb.resolve_left hi
  obtain ⟨T, _, ht, hd⟩ := shift {i} (one i) (by simpa using hi1)
  have hiT : i ∉ T := by
    intro h
    have eq := (Finset.sum_eq_zero_iff_of_nonneg (fun j (_ : j ∈ T) => nonneg j)).mp ht
    exact hi (eq i h)
  have di : d i = 1 := by simpa [hiT] using hd i
  refine ⟨i, di, fun R hr => ?_⟩
  split
  next hir =>
    have hb := bit R hr
    exact hb.resolve_left (fun he =>
      hi ((Finset.sum_eq_zero_iff_of_nonneg (fun j (_ : j ∈ R) => nonneg j)).mp he i hir))
  next hir =>
    refine (bit R hr).resolve_right ?_
    intro h1
    obtain ⟨U, _, _, hu⟩ := shift R hr h1
    have eq := hu i
    by_cases hiu : i ∈ U <;> norm_num [di, hir, hiu] at eq

#print axioms literal
end AlignedColumns
