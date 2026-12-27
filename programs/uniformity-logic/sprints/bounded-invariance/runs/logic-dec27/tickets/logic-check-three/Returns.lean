import Mathlib.Data.Finset.Max
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-! From time indices of equal-span median moves to distinct prefix pairs.
All names are fixed on the short block. No independence of its visits is assumed. -/
namespace ReturnCuts
open Finset

-- One representative time for each distinct rear displacement.
private theorem representatives (u : ℕ → ℕ) (visits : Finset ℕ) :
    ∃ m ⊆ visits, Set.InjOn u m ∧ m.image u = visits.image u := by
  induction visits using Finset.induction_on with
  | empty => exact ⟨∅, by simp⟩
  | @insert a t _ ih =>
    obtain ⟨m, sub, inj, eq⟩ := ih
    by_cases h : u a ∈ t.image u
    · exact ⟨m, sub.trans (subset_insert _ _), inj, by rw [image_insert, insert_eq_of_mem h, eq]⟩
    refine ⟨insert a m, insert_subset_insert a sub, ?_, by rw [image_insert, image_insert, eq]⟩
    intro i hi j hj he
    rcases mem_insert.mp hi with ia | im <;> rcases mem_insert.mp hj with ja | jm
    · exact ia.trans ja.symm
    · exact (h (mem_image.mpr ⟨j, sub jm, he.symm.trans (congrArg u ia)⟩)).elim
    · exact (h (mem_image.mpr ⟨i, sub im, he.trans (congrArg u ja)⟩)).elim
    · exact inj im jm he

/-- If the two extremes stay put between two visits, the middle displacement
in that interval is bounded by s. This is the assumption supplied outside
the exceptional set for solo scans. -/
theorem matching (visits : Finset ℕ) (u v w : ℕ → ℕ) (s g : ℕ)
    (mu : Monotone u) (mv : Monotone v) (mw : Monotone w)
    (span : ∀ i ∈ visits, w i = u i + g)
    (moving : ∀ i ∈ visits, v (i+1) = v i + 1)
    (solo : ∀ i ∈ visits, ∀ j ∈ visits, i ≤ j →
      (∀ k, i ≤ k → k ≤ j → u k = u i ∧ w k = w i) → v j ≤ v i + s) :
    ∃ m ⊆ visits, Set.InjOn u m ∧ Set.InjOn v m ∧
      visits.card ≤ m.card * (s+1) := by
  have strict (i j : ℕ) (hi : i ∈ visits) (lt : i < j) : v i < v j := by
    have := mv (show i+1 ≤ j by omega)
    rw [moving i hi] at this
    omega
  have inj : Set.InjOn v visits := by
    intro i hi j hj eq
    rcases lt_trichotomy i j with lt | e | gt
    · exact ((strict i j hi lt).ne eq).elim
    · exact e
    · exact ((strict j i hj gt).ne eq.symm).elim
  have fiber (x : ℕ) (hx : x ∈ visits.image u) :
      (visits.filter (fun i => u i = x)).card ≤ s+1 := by
    let t := visits.filter (fun i => u i = x)
    have ne : t.Nonempty := by
      obtain ⟨i, hi, eq⟩ := mem_image.mp hx
      exact ⟨i, mem_filter.mpr ⟨hi, eq⟩⟩
    let i := t.min' ne
    obtain ⟨hi, ui⟩ := mem_filter.mp (t.min'_mem ne)
    have le (j : ℕ) (hj : j ∈ t) : i ≤ j := min'_le _ _ hj
    have enough : t.card ≤ (range (s+1)).card := by
      apply card_le_card_of_injOn (fun j => v j - v i)
      · intro j hj
        obtain ⟨hjv, uj⟩ := mem_filter.mp hj
        have eq : u i = u j := ui.trans uj.symm
        have same : w i = w j := by rw [span i hi, span j hjv, eq]
        have small := solo i hi j hjv (le j hj) (by
          intro k ik kj
          exact ⟨le_antisymm ((mu kj).trans_eq eq.symm) (mu ik),
            le_antisymm ((mw kj).trans_eq same.symm) (mw ik)⟩)
        rw [mem_range]
        omega
      · intro j hj k hk eq
        have := mv (le j hj)
        have := mv (le k hk)
        apply inj (mem_filter.mp hj).1 (mem_filter.mp hk).1
        dsimp at eq
        omega
    exact enough.trans_eq (card_range _)
  obtain ⟨m, sub, one, all⟩ := representatives u visits
  refine ⟨m, sub, one, inj.mono (by exact sub), ?_⟩
  calc
    _ = ∑ x ∈ visits.image u, (visits.filter (fun i => u i = x)).card :=
          card_eq_sum_card_image u visits
    _ ≤ ∑ _ ∈ visits.image u, (s+1) := sum_le_sum fiber
    _ = m.card * (s+1) := by
      rw [← all, sum_const, card_image_of_injOn one]
      rfl

#print axioms matching
end ReturnCuts
