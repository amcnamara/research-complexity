import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators

/- Count one class of switches without recording where the positive overlaps occur. -/
namespace Crossing
open Finset

variable {k : ℕ}
abbrev Word (k : ℕ) := Fin k → Bool

/-- Adjacent bit values may have different minimum costs. Whenever opposite
values occur their two costs sum to at least two, so pay at most five per bit. -/
theorem bit_weights (W : Finset (Word k)) (b : Word k → Fin k → ℕ)
    (diff : ∀ x ∈ W, ∀ y ∈ W, ∀ i, x i ≠ y i → 2 ≤ b x i + b y i)
    (i : Fin k) : ∃ p : Bool → ℕ,
      (∑ a, p a) ≤ 5 ∧ ∀ x ∈ W, 4 ≤ 2 ^ b x i * p (x i) := by
  by_cases h : ∃ x ∈ W, b x i = 0
  · obtain ⟨x, hx, zero⟩ := h
    refine ⟨fun a => if a = x i then 4 else 1, ?_, ?_⟩
    · cases hb : x i <;> simp [Fintype.sum_bool, hb]
    · intro y hy
      by_cases eq : y i = x i
      · simp only [eq, if_true]
        have pos : 0 < (2:ℕ) ^ b y i := Nat.pow_pos (by decide)
        omega
      · simp only [if_neg eq, mul_one]
        have bound := diff x hx y hy i (Ne.symm eq)
        exact Nat.pow_le_pow_right (n := 2) (i := 2) (by decide) (by omega)
  · refine ⟨fun _ => 2, by simp [Fintype.sum_bool], ?_⟩
    intro y hy
    have nz : b y i ≠ 0 := fun he => h ⟨y,hy,he⟩
    have pos : (2:ℕ) ^ 1 ≤ 2 ^ b y i := Nat.pow_le_pow_right (by decide) (by omega)
    exact Nat.mul_le_mul_right 2 pos

/-- Repeats on at most t core rows per selected word suffice to bound
the sum of full-cycle charges by 2t. This lemma takes that sum bound
and the two directed exchange consequences as hypotheses. -/
theorem weighted {t : ℕ} (W : Finset (Word k)) (b : Word k → Fin k → ℕ)
    (diff : ∀ x ∈ W, ∀ y ∈ W, ∀ i, x i ≠ y i → 2 ≤ b x i + b y i)
    (budget : ∀ x ∈ W, (∑ i, b x i) ≤ 2*t) :
    W.card * 4^k ≤ 4^t * 5^k := by
  choose p hp using bit_weights W b diff
  have cost (x : Word k) (hx : x ∈ W) :
      4^k ≤ 4^t * ∏ i, p i (x i) := by
    have prod := Finset.prod_le_prod (s := (Finset.univ : Finset (Fin k)))
      (f := fun _ => (4:ℕ)) (g := fun i => 2 ^ b x i * p i (x i))
      (fun _ _ => Nat.zero_le _) (fun i _ => (hp i).2 x hx)
    rw [Finset.prod_const, Finset.card_univ, Fintype.card_fin,
      Finset.prod_mul_distrib, Finset.prod_pow_eq_pow_sum] at prod
    exact prod.trans (Nat.mul_le_mul_right _ (by
      have h := Nat.pow_le_pow_right (n := 2) (by decide) (budget x hx)
      rw [pow_mul] at h
      exact h))
  have cap : (∑ x ∈ W, ∏ i, p i (x i)) ≤ 5^k := by
    apply le_trans (Finset.sum_le_sum_of_subset (Finset.subset_univ W) (f := fun x => ∏ i, p i (x i)))
    rw [← Fintype.prod_sum p]
    have h := Finset.prod_le_prod (s := (Finset.univ : Finset (Fin k)))
      (f := fun i => ∑ a, p i a) (g := fun _ => (5:ℕ)) (fun _ _ => Nat.zero_le _) (fun i _ => (hp i).1)
    simpa using h
  have h := Finset.sum_le_sum cost
  rw [Finset.sum_const, Nat.nsmul_eq_mul, ← Finset.mul_sum] at h
  exact h.trans (Nat.mul_le_mul_left _ cap)

#print axioms bit_weights
#print axioms weighted
end Crossing
