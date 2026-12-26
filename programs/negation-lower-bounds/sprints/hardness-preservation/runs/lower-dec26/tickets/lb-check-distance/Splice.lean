import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset


open Finset
namespace ResidualHall

variable {L R K : Type} [Fintype K] [DecidableEq K]

omit [Fintype K] in
lemma exit_edge (U : Finset L) (N : Finset R) (left : L → K) (right : R → K)
    (k : K) (short : (N.filter fun v => right v = k).card <
                       (U.filter fun u => left u = k).card)
    (X : L ≃ R) (internal : ∀ u, right (X u) = left u) :
    ∃ u ∈ U, left u = k ∧ X u ∉ N := by
  by_contra h
  apply Nat.not_le.mpr short
  apply card_le_card_of_injOn X _ (X.injective.injOn)
  intro u hu
  obtain ⟨uU, uk⟩ := mem_filter.mp hu
  refine mem_filter.mpr ⟨?_, (internal u).trans uk⟩
  by_contra hu'
  exact h ⟨u, uU, uk, hu'⟩

omit [Fintype K] in
lemma even_block [Fintype L] [Fintype R] (left : L → K) (right : R → K)
    (X : L ≃ R) (internal : ∀ u, right (X u) = left u) (k : K) :
    (univ.filter fun u => left u = k).card = (univ.filter fun v => right v = k).card := by
  apply Nat.le_antisymm
  · apply card_le_card_of_injOn X _ X.injective.injOn
    intro u hu
    exact mem_filter.mpr ⟨mem_univ _, (internal u).trans (mem_filter.mp hu).2⟩
  · apply card_le_card_of_injOn X.symm _ X.symm.injective.injOn
    intro v hv
    refine mem_filter.mpr ⟨mem_univ _, ?_⟩
    rw [← internal, X.apply_symm_apply]
    exact (mem_filter.mp hv).2

/-- Keep previously recorded pairs as separate blocks. A non-live block
has small diameter on its left vertices, even for a single recorded pair.
Every exit on X is remote from every exit on Y. The live block obtained
has positive left surplus inside the cut and right surplus outside it. -/
theorem live_block [Fintype L] [Fintype R] [DecidableEq L] [DecidableEq R]
    (U : Finset L) (N : Finset R) (deficit : N.card < U.card)
    (left : L → K) (right : R → K) (live : K → Prop)
    (X Y : L ≃ R) (hx : ∀ u, right (X u) = left u)
    (hy : ∀ u, right (Y u) = left u)
    (dist : L → L → ℕ) (D : ℕ)
    (far : ∀ u ∈ U, X u ∉ N → ∀ v ∈ U, Y v ∉ N → D ≤ dist u v)
    (small : ∀ k, ¬live k → ∀ u v, left u = k → left v = k → dist u v < D) :
    ∃ k, live k ∧ (N.filter fun v => right v = k).card <
        (U.filter fun u => left u = k).card ∧
      ((univ.filter fun u => left u = k) \ (U.filter fun u => left u = k)).card <
        ((univ.filter fun v => right v = k) \ (N.filter fun v => right v = k)).card := by
  have localExcess : ∃ k, (N.filter fun v => right v = k).card <
                           (U.filter fun u => left u = k).card := by
    by_contra h
    have hc := sum_le_sum (s := (univ : Finset K))
      (f := fun k => (U.filter fun u => left u = k).card)
      (g := fun k => (N.filter fun v => right v = k).card)
      (fun k _ => Nat.le_of_not_lt fun h' => h ⟨k, h'⟩)
    rw [sum_card_fiberwise_eq_card_filter, sum_card_fiberwise_eq_card_filter] at hc
    simp at hc
    exact Nat.not_le.mpr deficit hc
  obtain ⟨k,hk⟩ := localExcess
  obtain ⟨u, hu, lu, xu⟩ := exit_edge U N left right k hk X hx
  obtain ⟨v, hv, lv, yv⟩ := exit_edge U N left right k hk Y hy
  refine ⟨k, ?_, hk, ?_⟩
  · apply Classical.byContradiction
    intro inactive
    exact Nat.not_lt.mpr (far u hu xu v hv yv) (small k inactive u v lu lv)
  · have a := card_sdiff_add_card_eq_card
      (filter_subset_filter (fun u => left u = k) (subset_univ U))
    have b := card_sdiff_add_card_eq_card
      (filter_subset_filter (fun v => right v = k) (subset_univ N))
    have c := even_block left right X hx k
    omega

#print axioms live_block
end ResidualHall
