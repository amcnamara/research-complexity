import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

/- A dependence on gap normals has zero total coefficient, zero coefficient
   sums at each bit, and zero coefficient sums at each distinct pair.
   Take S to be its support, dropping all zero coefficients. -/
namespace ProjectionReview
open Finset

variable {ι : Type} {S : Finset (ι → Bool)} {w : (ι → Bool) → ℝ}

private theorem at_least_two (present : S.Nonempty) (nz : ∀ x ∈ S, w x ≠ 0)
    (mass : ∑ x ∈ S, w x = 0) : 2 ≤ S.card := by
  have pos := card_pos.mpr present
  by_contra h
  obtain ⟨a, rfl⟩ := card_eq_one.mp (show S.card = 1 by omega)
  exact nz a (mem_singleton_self a) ((sum_singleton w a).symm.trans mass)

private theorem split_bit (size : 2 ≤ S.card) :
    ∃ i, (S.filter fun x => x i = true).Nonempty ∧
         (S.filter fun x => ¬ x i = true).Nonempty := by
  obtain ⟨x, hx, y, hy, h⟩ := one_lt_card.mp size
  obtain ⟨i, hi⟩ := Function.ne_iff.mp h
  refine ⟨i, ?_⟩
  by_cases xi : x i = true
  · exact ⟨⟨x, mem_filter.mpr ⟨hx, xi⟩⟩,
           ⟨y, mem_filter.mpr ⟨hy, fun e => hi (xi.trans e.symm)⟩⟩⟩
  · have yi : y i = true := by cases a : x i <;> cases b : y i <;> simp_all
    exact ⟨⟨y, mem_filter.mpr ⟨hy, yi⟩⟩, ⟨x, mem_filter.mpr ⟨hx, xi⟩⟩⟩

private theorem complement (i : ι) (mass : ∑ x ∈ S, w x = 0)
    (one : ∑ x ∈ S with x i = true, w x = 0) :
    ∑ x ∈ S with ¬ x i = true, w x = 0 := by
  have h := sum_filter_add_sum_filter_not S (fun x => x i = true) w
  rwa [mass, one, zero_add] at h

private theorem at_least_four (present : S.Nonempty) (nz : ∀ x ∈ S, w x ≠ 0)
    (mass : ∑ x ∈ S, w x = 0) (bits : ∀ i, ∑ x ∈ S with x i = true, w x = 0) :
    4 ≤ S.card := by
  obtain ⟨i, p, q⟩ := split_bit (at_least_two present nz mass)
  have l := at_least_two p (fun x hx => nz x (mem_filter.mp hx).1) (bits i)
  have r := at_least_two q (fun x hx => nz x (mem_filter.mp hx).1) (complement i mass (bits i))
  rw [← filter_card_add_filter_neg_card_eq_card (fun x : ι → Bool => x i = true)]
  exact Nat.add_le_add l r

theorem gap_support (present : S.Nonempty) (nz : ∀ x ∈ S, w x ≠ 0)
    (mass : ∑ x ∈ S, w x = 0)
    (bits : ∀ i, ∑ x ∈ S with x i = true, w x = 0)
    (pairs : ∀ i j, i ≠ j → ∑ x ∈ S with x i = true ∧ x j = true, w x = 0) :
    8 ≤ S.card := by
  obtain ⟨i, p, q⟩ := split_bit (at_least_two present nz mass)
  have one (j : ι) : ∑ x ∈ S with x i = true ∧ x j = true, w x = 0 := by
    by_cases h : i = j
    · subst j
      simpa only [and_self] using bits i
    · exact pairs i j h
  have left := at_least_four p (fun x hx => nz x (mem_filter.mp hx).1) (bits i)
    (fun j => by rw [filter_filter]; exact one j)
  have right := at_least_four q (fun x hx => nz x (mem_filter.mp hx).1)
    (complement i mass (bits i)) (fun j => by
      have h := complement i (bits j) (by rw [filter_filter]; simpa [and_comm] using one j)
      simpa only [filter_filter, and_comm] using h)
  rw [← filter_card_add_filter_neg_card_eq_card (fun x : ι → Bool => x i = true)]
  exact Nat.add_le_add left right

#print axioms gap_support
end ProjectionReview
