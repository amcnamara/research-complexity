import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Finset.Card

/- Clear a common denominator before applying these lemmas. A slot has a
   nonnegative weight and mentions an arbitrary subset of the band. -/
namespace WeightedSlots
open Finset
variable {ι α : Type} [DecidableEq α]

def hit (A : Finset ι) (names : ι → Finset α) (r : α) :=
  A.filter (fun i => r ∈ names i)

theorem select (A : Finset ι) (band : Finset α) (names : ι → Finset α)
    (w : ι → ℕ) (cap : ℕ) (nonempty : band.Nonempty)
    (total : ∑ i ∈ A, (names i).card * w i ≤ band.card * cap) :
    ∃ r ∈ band, ∑ i ∈ hit A names r, w i ≤ cap := by
  have bound : ∑ r ∈ band, ∑ i ∈ hit A names r, w i ≤
      ∑ i ∈ A, (names i).card * w i := by
    simp only [hit, sum_filter]
    rw [sum_comm]
    apply sum_le_sum
    intro i _
    rw [← sum_filter, sum_const, Nat.nsmul_eq_mul]
    exact Nat.mul_le_mul_right _ (card_le_card (by intro x hx; exact (mem_filter.mp hx).2))
  classical
  by_contra h
  have strict (r : α) (hr : r ∈ band) : cap < ∑ i ∈ hit A names r, w i :=
    Nat.lt_of_not_ge (fun le => h ⟨r, hr, le⟩)
  have big := sum_lt_sum_of_nonempty nonempty strict
  rw [sum_const, Nat.nsmul_eq_mul] at big
  exact (Nat.not_lt.mpr (bound.trans total)) big

theorem charge (A E : Finset ι) (names : ι → Finset α) (r : α)
    (w : ι → ℕ) (cap unit : ℕ)
    (inside : E ⊆ hit A names r) (cost : ∀ i ∈ E, unit ≤ w i)
    (bound : ∑ i ∈ hit A names r, w i ≤ cap) :
    E.card * unit ≤ cap := by
  have h := sum_le_sum cost
  rw [sum_const, Nat.nsmul_eq_mul] at h
  exact h.trans ((sum_le_sum_of_subset inside).trans bound)

theorem cutoff (N U a C D H : ℕ)
    (step : N ≤ 2 * a^2 * U) (cost : a ≤ C * (D * H)) (slots : D * H ≤ 2 * U) :
    N ≤ 8 * C^2 * U^3 := by
  have h := cost.trans (Nat.mul_le_mul_left C slots)
  have g := Nat.mul_le_mul_right U (Nat.mul_le_mul_left 2 (Nat.pow_le_pow_left h 2))
  refine (step.trans g).trans ?_
  simp only [Nat.mul_pow, Nat.pow_succ, Nat.pow_zero, Nat.one_mul]
  simp only [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
  exact le_rfl

#print axioms select
#print axioms charge
#print axioms cutoff
end WeightedSlots
