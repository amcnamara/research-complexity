import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ParityCutoff

open Finset

variable {G E : Type*} [DecidableEq G]

/-- The cutoff is the least average over complements of fewer than p cells.
    The number of remaining buckets can be smaller than the number of cells. -/
def Least (C : Finset G) (p : ℕ) (m : G → ℝ) (u : ℝ) : Prop :=
  ∀ S ⊆ C, S.card < p → ((p : ℝ) - S.card) * u ≤ ∑ i ∈ C \ S, m i

/-- One minimizing set for all target cells, with no assumption that all
    cells are attainable or have positive mass. -/
theorem chooseSet (C : Finset G) (p : ℕ) (hp : 0 < p) (m : G → ℝ)
    (hm : ∀ i ∈ C, 0 ≤ m i) :
    ∃ (u : ℝ) (S : Finset G), 0 ≤ u ∧ S ⊆ C ∧ S.card < p ∧
      Least C p m u ∧
      (∑ i ∈ C \ S, m i) = ((p : ℝ) - S.card) * u ∧
      (∀ i ∈ C \ S, m i ≤ u) ∧ (∀ i ∈ S, u ≤ m i) := by
  let sets := C.powerset.filter (fun S => S.card < p)
  have hsets : sets.Nonempty := ⟨∅, by simp [sets, hp]⟩
  let f := fun S : Finset G => (∑ i ∈ C \ S, m i) / ((p : ℝ) - S.card)
  obtain ⟨S,hS,hmin⟩ := exists_min_image sets f hsets
  obtain ⟨hsub,hsize⟩ := mem_filter.mp hS
  have hs := mem_powerset.mp hsub
  have hden : 0 < (p : ℝ) - S.card := sub_pos.mpr (by exact_mod_cast hsize)
  have total : (∑ i ∈ C \ S, m i) = ((p : ℝ)-S.card) * f S :=
    (mul_div_cancel₀ _ hden.ne').symm
  have low : Least C p m (f S) := by
    intro T ht hk
    have aux := hmin T (mem_filter.mpr ⟨mem_powerset.mpr ht,hk⟩)
    have pos : 0 < (p : ℝ) - T.card := sub_pos.mpr (by exact_mod_cast hk)
    rw [mul_comm]
    exact (le_div_iff₀ pos).mp aux
  have nonneg : 0 ≤ f S :=
    div_nonneg (sum_nonneg (fun i hi => hm i (mem_sdiff.mp hi).1)) hden.le
  refine ⟨f S, S, nonneg, hs, hsize, low, total, ?_, ?_⟩
  · intro i hi
    obtain ⟨hc,hn⟩ := mem_sdiff.mp hi
    by_cases h : S.card + 1 < p
    · have ht := low (insert i S) (insert_subset hc hs) (by rwa [card_insert_of_not_mem hn])
      rw [sdiff_insert, card_insert_of_not_mem hn, Nat.cast_add, Nat.cast_one] at ht
      linarith only [total, sum_erase_add _ m hi, ht]
    · have he : S.card + 1 = p := le_antisymm hsize (le_of_not_gt h)
      have eq : (p : ℝ) - S.card = 1 := by
        have hc' : (S.card : ℝ) + 1 = p := by exact_mod_cast he
        linarith
      rw [eq, one_mul] at total
      rw [← total]
      exact single_le_sum (fun j hj => hm j (mem_sdiff.mp hj).1) hi
  · intro i hi
    have ht := low (S.erase i) ((erase_subset i S).trans hs)
      (lt_of_le_of_lt (card_le_card (erase_subset i S)) hsize)
    have hn : i ∉ C \ S := fun hi' => (mem_sdiff.mp hi').2 hi
    have hc : ((S.erase i).card : ℝ) + 1 = S.card := by
      exact_mod_cast card_erase_add_one hi
    rw [sdiff_erase (hs hi), sum_insert hn] at ht
    linarith only [total, ht, congrArg (fun d => d * f S) hc]


/-- Complementary slackness for clipping. Fractions may be nonintegral on
    an entire tie class. The threshold divides the removed and retained atoms. -/
theorem fractions {X : Type*} (A : Finset X) (f α : X → ℝ) (u t R : ℝ)
    (ht : 0 < t)
    (small : ∀ x ∈ A, f x < t → α x = 0)
    (large : ∀ x ∈ A, t < f x → α x = 1)
    (retained : ∑ x ∈ A, (1 - α x) * f x = u)
    (estimate : (∑ x ∈ A, min (f x) t) - u ≤ R*t) :
    ∑ x ∈ A, α x ≤ R := by
  have split : (∑ x ∈ A, min (f x) t) =
      ∑ x ∈ A, ((1 - α x) * f x + α x * t) := by
    apply sum_congr rfl
    intro x hx
    rcases lt_trichotomy (f x) t with h|h|h
    · simp [small x hx h, min_eq_left h.le]
    · rw [h, min_self]
      ring
    · simp [large x hx h, min_eq_right h.le]
  rw [split, sum_add_distrib, retained, ← sum_mul] at estimate
  apply le_of_mul_le_mul_right _ ht
  linarith only [estimate]

/-- Apply the same minimizing deletion to every disagreement class.
    Each cell's uncut square must count all its ordered pairs. -/
theorem sumCutoffs (C S : Finset G) (p : ℕ) (m : G → ℝ) (u : ℝ)
    (hS : S ⊆ C) (hk : S.card < p)
    (hm : ∀ i ∈ C, 0 ≤ m i)
    (total : (∑ i ∈ C \ S, m i) = ((p : ℝ) - S.card) * u)
    (light : ∀ i ∈ C \ S, m i ≤ u)
    (cuts : Finset E) (w : E → G → ℝ) (v : E → ℝ)
    (ordered : ∀ i ∈ C, ∑ e ∈ cuts, w e i = m i ^ 2)
    (bound : ∀ e ∈ cuts, Least C p (w e) (v e)) :
    ∑ e ∈ cuts, v e ≤ u ^ 2 := by
  have pos : 0 < (p : ℝ) - S.card := sub_pos.mpr (by exact_mod_cast hk)
  apply le_of_mul_le_mul_left _ pos
  rw [mul_sum]
  calc
    _ ≤ ∑ e ∈ cuts, ∑ i ∈ C \ S, w e i := by
      exact sum_le_sum (fun e he => bound e he S hS hk)
    _ = ∑ i ∈ C \ S, m i ^ 2 := by
      rw [sum_comm]
      exact sum_congr rfl (fun i hi => ordered i (mem_sdiff.mp hi).1)
    _ ≤ ∑ i ∈ C \ S, m i * u := by
      refine sum_le_sum fun i hi => ?_
      rw [sq]
      exact mul_le_mul_of_nonneg_left (light i hi) (hm i (mem_sdiff.mp hi).1)
    _ = _ := by rw [← sum_mul, total, sq, mul_assoc]

/-- A positive excess can be squared at the price of a sum of the
    excesses on the cut products. The cap on a product is t². -/
theorem squareExcess (cuts : Finset E) (v b r : E → ℝ) (a u t : ℝ)
    (hu : 0 ≤ u) (ha : u ≤ a)
    (mass : ∑ e ∈ cuts, v e ≤ u ^ 2)
    (pairs : a ^ 2 ≤ ∑ e ∈ cuts, b e)
    (perCut : ∀ e ∈ cuts, b e - v e ≤ r e * t ^ 2) :
    (a-u)^2 ≤ (∑ e ∈ cuts, r e) * t^2 := by
  have bound : (∑ e ∈ cuts, (b e - v e)) ≤ ∑ e ∈ cuts, r e * t^2 :=
    sum_le_sum perCut
  rw [sum_sub_distrib, ← sum_mul] at bound
  linarith only [mass, pairs, bound, mul_nonneg hu (sub_nonneg.mpr ha)]

#print axioms chooseSet
#print axioms fractions
#print axioms sumCutoffs
#print axioms squareExcess

end ParityCutoff
