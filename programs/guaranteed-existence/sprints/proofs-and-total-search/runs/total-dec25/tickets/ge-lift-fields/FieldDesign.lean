import Mathlib.Data.Finset.SymmDiff
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Field.Defs

/-!
Truncating the Walsh functional for shared XOR inputs. Logical masks are
finite subsets of I. Physical masks are finite subsets of J. 'A' sends each
logical character to the physical character obtained by substitution.
-/
namespace FieldDesign
open Finset
open scoped symmDiff

variable {I J K : Type*} [DecidableEq I] [DecidableEq J] [Field K]

theorem cardXor (B C : Finset I) : (B ∆ C).card ≤ B.card + C.card := by
  apply le_trans _ (card_union_le B C)
  apply card_le_card
  intro i hi
  rw [mem_symmDiff] at hi
  exact mem_union.mpr (hi.imp And.left And.left)

variable (A : Finset I → Finset J) (p : ℕ) (P : Finset I → K)

def short (T : Finset J) (B : Finset I) : Prop := 2 * B.card ≤ p ∧ A B = T

noncomputable def lift (T : Finset J) : K := by
  classical
  exact if h : ∃ B, short A p T B then P h.choose else 0

variable (linear : ∀ B C, A (B ∆ C) = A B ∆ A C)
  (distance : ∀ B, B.card ≤ p → A B = ∅ → B = ∅)

include linear distance in
theorem agree (B : Finset I) (h : 2 * B.card ≤ p) : lift A p P (A B) = P B := by
  classical
  have he : ∃ C, short A p (A B) C := ⟨B, h, rfl⟩
  obtain ⟨hc, ha⟩ := he.choose_spec
  have hs := cardXor he.choose B
  have hz : A (he.choose ∆ B) = ∅ := by rw [linear, ha]; simp
  have hzero := distance (he.choose ∆ B) (by omega) hz
  rw [lift, dif_pos he]
  exact congrArg P (symmDiff_eq_empty.mp hzero)

include linear distance in
theorem normalized (one : P ∅ = 1) : lift A p P ∅ = 1 := by
  have h0 : A ∅ = ∅ := by simpa using linear ∅ ∅
  have h := agree A p P linear distance ∅ (by simp)
  rwa [h0, one] at h

include linear distance in
/-- A test has coefficients 'c' on a set 'terms' of Walsh masks of width at most
three. The original design annihilates every sufficiently short translate.
Local expansion is only needed for the particular mask T being tested. -/
theorem annihilate (hp : 17 ≤ p) (T : Finset J)
    (small : ∀ B, B.card ≤ p → A B = T → 4 * B.card < p)
    (terms : Finset (Finset I)) (width : ∀ S ∈ terms, S.card ≤ 3)
    (c : Finset I → K)
    (source : ∀ B : Finset I, B.card + 3 < p →
      ∑ S ∈ terms, c S * P (B ∆ S) = 0) :
    ∑ S ∈ terms, c S * lift A p P (T ∆ A S) = 0 := by
  classical
  by_cases pre : ∃ B, short A p T B
  · obtain ⟨B, hb, eq⟩ := pre
    have ht := small B (by omega) eq
    refine (sum_congr rfl ?_).trans (source B (by omega))
    intro S hs
    have hw := width S hs
    have hc := cardXor B S
    rw [← eq, ← linear, agree A p P linear distance (B ∆ S) (by omega)]
  · apply sum_eq_zero
    intro S hs
    have hnone : ¬ ∃ B, short A p (T ∆ A S) B := by
      rintro ⟨B, hb, eq⟩
      have hw := width S hs
      have hc := cardXor B S
      have cancel : A (B ∆ S) = T := by rw [linear, eq, symmDiff_symmDiff_cancel_right]
      have ht := small (B ∆ S) (by omega) cancel
      exact pre ⟨B ∆ S, by omega, cancel⟩
    rw [lift, dif_neg hnone, mul_zero]

#print axioms agree
#print axioms normalized
#print axioms annihilate
end FieldDesign
