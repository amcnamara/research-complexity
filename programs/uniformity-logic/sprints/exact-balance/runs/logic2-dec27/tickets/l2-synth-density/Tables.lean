import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset

/- A horizon casts one vote for an entire finite object. -/
namespace Density
open Finset

variable {ι τ : Type*} [DecidableEq τ]

def heavy (s : Finset ι) (vote : ι → τ) (k : ℕ) : Finset τ :=
  (s.image vote).filter fun t => s.card < (k + 1) * (s.filter fun i => vote i = t).card

theorem cover (s g : Finset ι) (vote : ι → τ) (truth : τ) (k : ℕ)
    (sub : g ⊆ s) (good : ∀ i ∈ g, vote i = truth)
    (many : s.card < (k + 1) * g.card) : truth ∈ heavy s vote k := by
  have pos : 0 < g.card := by
    by_contra! h
    rw [Nat.eq_zero_of_le_zero h, Nat.mul_zero] at many
    omega
  obtain ⟨i, hi⟩ := card_pos.mp pos
  have inc : g ⊆ s.filter (fun i => vote i = truth) :=
    fun j hj => mem_filter.mpr ⟨sub hj, good j hj⟩
  exact mem_filter.mpr ⟨mem_image.mpr ⟨i, sub hi, good i hi⟩,
    many.trans_le (Nat.mul_le_mul_left _ (card_le_card inc))⟩

theorem capacity (s : Finset ι) (vote : ι → τ) (k : ℕ) :
    (heavy s vote k).card ≤ k := by
  let t := heavy s vote k
  have h : ∀ y ∈ t, s.card + 1 ≤ (k+1) * (s.filter fun i => vote i = y).card :=
    fun _ hy => (mem_filter.mp hy).2
  have count := sum_le_sum h
  rw [sum_const, nsmul_eq_mul, ← mul_sum, sum_card_fiberwise_eq_card_filter] at count
  have ub : t.card * (s.card + 1) ≤ (k+1) * s.card :=
    count.trans (Nat.mul_le_mul_left _ (card_filter_le _ _))
  have lt := Nat.mul_lt_mul_of_pos_left (Nat.lt_succ_self s.card) (Nat.succ_pos k)
  exact Nat.le_of_lt_succ (Nat.lt_of_mul_lt_mul_right (ub.trans_lt lt))

/- A tally query can establish inclusion by certifying all positive labels.
   This is a logical test, with no deterministic time bound supplied. -/
theorem certify {σ : Type*} (choices : Finset (Finset σ)) (truth : Finset σ)
    (present : truth ∈ choices) (x : σ) :
    x ∈ truth ↔ ∃ t ∈ choices, x ∈ t ∧ t ⊆ truth := by
  constructor
  · exact fun hx => ⟨truth, present, hx, fun _ h => h⟩
  · rintro ⟨_, _, hx, hs⟩
    exact hs hx

theorem identify {σ : Type*} (choices : Finset (Finset σ)) (truth t : Finset σ)
    (present : truth ∈ choices) (valid : t ⊆ truth)
    (best : ∀ u ∈ choices, u ⊆ truth → u.card ≤ t.card) : t = truth :=
  eq_of_subset_of_card_le valid (best truth present (fun _ h => h))

#print axioms cover
#print axioms capacity
#print axioms certify
#print axioms identify
end Density
