import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace MixtureSparse
open Finset

/-- The displayed target column at threshold l. -/
def hits (tag stored e l : ℕ) : ℕ :=
  (if tag ≤ l then 1 else 0) + (if l < e then 1 else 0) + (if e < stored then 1 else 0)

theorem tight (tag e l : ℕ) :
    hits tag tag e l = 1 ∨ hits tag tag e l = 2 := by
  unfold hits
  split_ifs <;> omega

theorem loses (smaller larger : ℕ) (h : smaller < larger) :
    hits larger smaller smaller smaller = 0 := by
  simp [hits, not_le_of_gt h]

/-- Equal mode counts prevent coordinatewise dominance. -/
theorem crossing {α : Type} (I : Finset α) (a b : α → ℕ)
    (hs : ∑ i ∈ I, a i = ∑ i ∈ I, b i) (hne : ∃ i ∈ I, a i ≠ b i) :
    ∃ i ∈ I, a i < b i := by
  by_contra! hn
  obtain ⟨i, hi, hk⟩ := hne
  have hlt := sum_lt_sum hn ⟨i, hi, lt_of_le_of_ne (hn i hi) (Ne.symm hk)⟩
  exact hlt.ne hs.symm

/-- For nonnegative deviations, a zero aggregate entails equality
on the entire finite collection, even on rare displayed columns. -/
theorem zero_sum {α : Type} (I : Finset α) (u : α → ℝ)
    (hu : ∀ i ∈ I, 0 ≤ u i) (hs : ∑ i ∈ I, u i = 0) :
    ∀ i ∈ I, u i = 0 :=
  (sum_eq_zero_iff_of_nonneg hu).mp hs

/-- Each flag restricts payload hits to one side of 1. The aggregate sign
determines which restriction to impose, possibly a stricter equality. -/
theorem signed_hits {α : Type} (I : Finset α) (u : α → ℝ) (d : ℝ)
    (hd : d = 0 ∨ d = 1)
    (hu : ∀ i ∈ I, u i + d = 1 ∨ u i + d = 2) :
    let v := ∑ i ∈ I, (u i - 1)
    (0 < v → d = 0) ∧ (v < 0 → d = 1) ∧ (v = 0 → ∀ i ∈ I, u i = 1) := by
  rcases hd with rfl | rfl
  · have hp (i) (hi : i ∈ I) : 0 ≤ u i - 1 := by rcases hu i hi with h | h <;> linarith
    refine ⟨fun _ => rfl, fun h => (not_lt_of_ge (sum_nonneg hp) h).elim, ?_⟩
    exact fun hz i hi => sub_eq_zero.mp (zero_sum I _ hp hz i hi)
  · have hn (i) (hi : i ∈ I) : u i - 1 ≤ 0 := by rcases hu i hi with h | h <;> linarith
    refine ⟨fun h => (not_lt_of_ge (sum_nonpos hn) h).elim, fun _ => rfl, ?_⟩
    intro hz i hi
    exact sub_eq_zero.mp ((sum_eq_zero_iff_of_nonpos hn).mp hz i hi)

#print axioms tight
#print axioms loses
#print axioms crossing
#print axioms zero_sum
#print axioms signed_hits

end MixtureSparse
