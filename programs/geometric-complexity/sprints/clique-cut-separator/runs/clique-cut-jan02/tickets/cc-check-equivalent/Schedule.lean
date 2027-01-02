import Mathlib.Combinatorics.Hall.Finite
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Group.Finset
open Finset

namespace EquivalentCheck
variable {E : Type*} [Fintype E]

/-- A small total reciprocal charge makes every prefix feasible,
    allowing one blocked round per edge as well as its own jobs. -/
theorem prefixBound (τ : E → ℕ) (L : ℕ) (pos : ∀ e, 0 < τ e)
    (budget : (∑ e, ((L:ℝ)+1) / τ e) < 1)
    (t : ℕ) (ht : 0 < t) :
    #{e | τ e ≤ t} * (L+1) < t := by
  let S := univ.filter (fun e => τ e ≤ t)
  have b : (∑ _e ∈ S, ((L:ℝ)+1) / t) < 1 := by
    refine lt_of_le_of_lt ?_ budget
    refine le_trans (b := ∑ e ∈ S, ((L:ℝ)+1) / τ e) ?_ ?_
    · apply sum_le_sum
      intro e he
      have h := (mem_filter.mp he).2
      exact div_le_div_of_nonneg_left (by positivity) (Nat.cast_pos.mpr (pos e))
        (Nat.cast_le.mpr h)
    · exact sum_le_sum_of_subset_of_nonneg (subset_univ _) (by intros; positivity)
  rw [sum_const, nsmul_eq_mul, ← mul_div_assoc, div_lt_one (Nat.cast_pos.mpr ht)] at b
  change S.card * (L+1) < t
  exact_mod_cast b

/-- Assign distinct earlier rounds that do not touch ANY selected position.
    The sentinel R+1 for untouched positions entails f x ≤ R as well. -/
theorem schedule (τ : E → ℕ) (L : ℕ) (pos : ∀ e, 0 < τ e)
    (budget : (∑ e, ((L:ℝ)+1) / τ e) < 1) :
    ∃ f : E × Fin L → ℕ, Function.Injective f ∧
      ∀ x, 0 < f x ∧ f x < τ x.1 ∧ ∀ e, f x ≠ τ e := by
  classical
  let due (t : ℕ) := univ.filter (fun e => τ e ≤ t)
  let pool (x : E × Fin L) := Ico 1 (τ x.1) \ (due (τ x.1)).image τ
  suffices hall : ∀ s : Finset (E × Fin L), s.card ≤ (s.biUnion pool).card by
    obtain ⟨f, inj, mem⟩ := (all_card_le_biUnion_card_iff_existsInjective' pool).mp hall
    refine ⟨f, inj, fun x => ?_⟩
    obtain ⟨inRange, avoid⟩ := mem_sdiff.mp (mem x)
    obtain ⟨lo, hi⟩ := mem_Ico.mp inRange
    refine ⟨lo, hi, fun e eq => avoid (mem_image.mpr ⟨e, ?_, eq.symm⟩)⟩
    exact mem_filter.mpr ⟨mem_univ _, by rw [← eq]; exact hi.le⟩
  intro s
  by_cases nonempty : s.Nonempty
  · obtain ⟨x, hx, latest⟩ := s.exists_max_image (fun y => τ y.1) nonempty
    have sub : s ⊆ (due (τ x.1)) ×ˢ (univ : Finset (Fin L)) := by
      intro y hy
      exact mem_product.mpr ⟨mem_filter.mpr ⟨mem_univ _, latest y hy⟩, mem_univ _⟩
    have cost := card_le_card sub
    rw [card_product, card_univ, Fintype.card_fin] at cost
    have room := prefixBound τ L pos budget (τ x.1) (pos x.1)
    change (due (τ x.1)).card * (L + 1) < τ x.1 at room
    rw [Nat.mul_add, Nat.mul_one] at room
    refine le_trans ?_ (card_le_card (subset_biUnion_of_mem pool hx))
    unfold pool
    refine le_trans ?_ (le_card_sdiff _ _)
    rw [Nat.card_Ico]
    have lost : ((due (τ x.1)).image τ).card ≤ (due (τ x.1)).card := card_image_le
    omega
  · simp [not_nonempty_iff_eq_empty.mp nonempty]

#print axioms prefixBound
#print axioms schedule
end EquivalentCheck
