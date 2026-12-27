import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic.Ring

open Finset
open scoped Classical
namespace Correction

/-!
An address is its set of one digits. Fixing a set Z of digits to
zero means summing over subsets of the complement. We only need
patterns with zeros on named digits and ones on named data columns.
-/

variable {I C : Type}

noncomputable def coefficient (f : Finset I → ℤ) (S : Finset I) : ℤ :=
  (-1)^S.card * ∑ Y ∈ S.powerset, f Y

lemma split_coeff (f : Finset I → ℤ) {S : Finset I} {i : I} (hi : i ∉ S) :
    coefficient f (insert i S) = -coefficient f S -
      coefficient (fun Y => f (insert i Y)) S := by
  unfold coefficient
  rw [card_insert_of_not_mem hi, pow_succ, sum_powerset_insert hi]
  ring

theorem inversion (X : Finset I) (f : Finset I → ℤ) :
    ∑ S ∈ X.powerset, coefficient f S = (-1)^X.card * f X := by
  induction X using Finset.induction_on generalizing f with
  | empty => simp [coefficient]
  | @insert i X hi ih =>
    rw [sum_powerset_insert hi]
    have h : (∑ S ∈ X.powerset, coefficient f (insert i S)) =
        ∑ S ∈ X.powerset, (-coefficient f S - coefficient (fun Y => f (insert i Y)) S) :=
      sum_congr rfl fun _ hS => split_coeff f (fun h => hi (mem_powerset.mp hS h))
    rw [h, sum_sub_distrib, sum_neg_distrib, ih, ih, card_insert_of_not_mem hi, pow_succ]
    ring

noncomputable def ones (A : Finset I → C → Bool) (J : Finset C) (X : Finset I) : ℤ :=
  if ∀ z ∈ J, A X z = true then 1 else 0

noncomputable def change (A B : Finset I → C → Bool) (J : Finset C) (X : Finset I) : ℤ :=
  ones B J X - ones A J X

variable [Fintype I] {A B : Finset I → C → Bool} {k : ℕ}

def Matches (A B : Finset I → C → Bool) (k : ℕ) : Prop :=
  ∀ (Z : Finset I) (J : Finset C), Z.card + J.card ≤ k →
    (∑ Y ∈ (Zᶜ).powerset, ones B J Y) = ∑ Y ∈ (Zᶜ).powerset, ones A J Y

lemma high_zero (h : Matches A B k) (J : Finset C) (S : Finset I)
    (big : Fintype.card I + J.card ≤ k + S.card) :
    coefficient (change A B J) S = 0 := by
  have same := h Sᶜ J (by
    rw [card_compl]
    have := card_le_univ S
    omega)
  rw [compl_compl] at same
  simp only [coefficient, change, sum_sub_distrib, same, sub_self, mul_zero]

/-- Equation (1) including the exact truncation. -/
theorem correction (h : Matches A B k) (J : Finset C) (X : Finset I) :
    (∑ S ∈ X.powerset with k + S.card < Fintype.card I + J.card,
      coefficient (change A B J) S) = (-1)^X.card * change A B J X := by
  rw [← inversion X (change A B J)]
  refine sum_subset (filter_subset _ _) ?_
  intro S hs hn
  exact high_zero h J S (le_of_not_gt fun lt => hn (mem_filter.mpr ⟨hs, lt⟩))

noncomputable def readChange (A B : Finset I → C → Bool) (k : ℕ)
    (J : Finset C) (X : Finset I) : ℤ :=
  (-1)^X.card * ∑ S ∈ X.powerset with k + S.card < Fintype.card I + J.card,
    coefficient (change A B J) S

theorem signed_read (h : Matches A B k) (J : Finset C) (X : Finset I) :
    readChange A B k J X = change A B J X := by
  unfold readChange
  rw [correction h, ← mul_assoc, ← mul_pow]
  simp

def bit (b : Bool) : ℤ := if b then 1 else 0

def decode (n : ℤ) : ℤ := if n % 3 = 2 then -1 else n % 3

theorem signed_residue (h : Matches A B k) (J : Finset C) (X : Finset I) :
    decode (readChange A B k J X) = change A B J X := by
  rw [signed_read h]
  unfold change ones
  split_ifs <;> decide

theorem gate_bit (h : Matches A B k) (z : C) (X : Finset I) :
    readChange A B k {z} X % 2 = bit (xor (A X z) (B X z)) := by
  rw [signed_read h]
  simp [change, ones, bit]
  cases A X z <;> cases B X z <;> decide

/-- Recovering B on a changed row, including z = i. The two-element
set in that case collapses to a singleton with the same product. -/
theorem recover_row (h : Matches A B k) (i z : C) (X : Finset I)
    (different : A X i ≠ B X i) :
    (if decode (readChange A B k {i} X) = 1 then
        decode (readChange A B k {i,z} X)
      else
        decode (readChange A B k {z} X) - decode (readChange A B k {i,z} X)) =
      bit (B X z) := by
  simp only [signed_residue h]
  simp [change, ones, bit]
  revert different
  cases A X i <;> cases B X i <;> cases A X z <;> cases B X z <;> decide

#print axioms inversion
#print axioms correction
#print axioms signed_read
#print axioms signed_residue
#print axioms gate_bit
#print axioms recover_row

end Correction
