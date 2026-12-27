import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Finset.Range
import Mathlib.Algebra.Order.Ring.Nat

/-! Word w has fixed width j and may start with any number of zeros.
    R j w t means at least one accepting history has duration t.
    We count existential truth once per word, without counting paths. -/

namespace Deadline
open Finset
open scoped Classical

abbrev Times := ℕ → ℕ → ℕ → Prop

def admits (R : Times) (g D j w B : ℕ) : Prop :=
  ∃ t, R j w t ∧ max (g*(j+1)+t) (D*t) ≤ B

def source (R : Times) (r w a : ℕ) : Prop :=
  ∃ t, R r w t ∧ t ≤ 2^a

noncomputable def count (R : Times) (r a : ℕ) : ℕ :=
  ∑ w ∈ range (2^r), if source R r w a then 1 else 0

noncomputable def cell (R : Times) (g D j B : ℕ) : ℕ :=
  ∑ w ∈ range (2^j), if admits R g D j w B then 1 else 0

-- The normalized bin length is the full length minus the two length
-- delimiters and twice the actual wrapped table length.
noncomputable def mixed (R : Times) (g D n : ℕ) : ℕ :=
  ∑ j ∈ range (n/2 + 1), cell R g D j (2^(n-2*j))

lemma quarter {i j : ℕ} (h : i+2 ≤ j) : 4 * 2^i ≤ (2:ℕ)^j := by
  calc 4 * 2^i = 2^(i+2) := by rw [pow_add, Nat.mul_comm]; rfl
       _ ≤ _ := Nat.pow_le_pow_right (by decide) h

theorem sameSmall (R : Times) {D r j q B M : ℕ}
    (slow : 4 ≤ D) (below : j < r)
    (fit : 4*q*(r+1) ≤ B) (budget : 4*B ≤ M) (w : ℕ) :
    admits R (3*q) D j w M ↔ admits R (8*q) D j w M := by
  have mul := Nat.mul_le_mul_left q (by omega : j+1 ≤ r+1)
  rw [Nat.mul_assoc] at fit
  constructor
  · rintro ⟨t, hit, h⟩
    have hdt := (max_le_iff.mp h).2
    have ht := Nat.mul_le_mul_right t slow
    exact ⟨t, hit, max_le (by rw [Nat.mul_assoc]; omega) hdt⟩
  · rintro ⟨t, hit, h⟩
    obtain ⟨hp, hdt⟩ := max_le_iff.mp h
    rw [Nat.mul_assoc] at hp
    exact ⟨t, hit, max_le (by rw [Nat.mul_assoc]; omega) hdt⟩

theorem noLarge (R : Times) {D r j q B M : ℕ}
    (above : r < j) (miss : B < 8*q*(r+1)) (budget : 4*M ≤ B) (w : ℕ) :
    ¬ admits R (3*q) D j w M ∧ ¬ admits R (8*q) D j w M := by
  have mul := Nat.mul_le_mul_left q (by omega : r+1 ≤ j+1)
  rw [Nat.mul_assoc] at miss
  constructor <;> rintro ⟨t, _, h⟩ <;>
    have hp := (max_le_iff.mp h).1 <;> rw [Nat.mul_assoc] at hp <;> omega

theorem target (R : Times) {D r a q B : ℕ}
    (slow : 4 ≤ D) (eq : B = D*2^a)
    (fit : 4*q*(r+1) ≤ B) (miss : B < 8*q*(r+1)) (w : ℕ) :
    (admits R (3*q) D r w B ↔ source R r w a) ∧
    ¬ admits R (8*q) D r w B := by
  constructor
  · constructor
    · rintro ⟨t, hit, h⟩
      have ht := (max_le_iff.mp h).2
      rw [eq] at ht
      exact ⟨t, hit, Nat.le_of_mul_le_mul_left ht (by omega)⟩
    · rintro ⟨t, hit, ht⟩
      have dt := Nat.mul_le_mul_left D ht
      have small := Nat.mul_le_mul_right t slow
      rw [Nat.mul_assoc] at fit
      exact ⟨t, hit, max_le (by rw [Nat.mul_assoc]; omega) (by omega)⟩
  · rintro ⟨t, _, h⟩
    have := (max_le_iff.mp h).1
    omega

theorem isolate (R : Times) {r a b q : ℕ} (slow : 4 ≤ (2:ℕ)^b)
    (fit : 4*q*(r+1) ≤ 2^(a+b)) (miss : 2^(a+b) < 8*q*(r+1)) :
    mixed R (3*q) (2^b) (2*r+a+b) =
    mixed R (8*q) (2^b) (2*r+a+b) + count R r a := by
  let n := 2*r+a+b
  have main (j : ℕ) (hj : j ∈ range (n/2+1)) :
      cell R (3*q) (2^b) j (2^(n-2*j)) =
      cell R (8*q) (2^b) j (2^(n-2*j)) + if j = r then count R r a else 0 := by
    rcases lt_trichotomy j r with h | h | h
    · rw [if_neg (ne_of_lt h), Nat.add_zero]
      have bud : 4 * 2^(a+b) ≤ 2^(n-2*j) := quarter (by unfold n; omega)
      apply sum_congr rfl
      intro w _
      rw [sameSmall R slow h fit bud w]
    · subst j
      rw [if_pos rfl, show n-2*r = a+b by unfold n; omega]
      unfold cell count
      rw [← sum_add_distrib]
      apply sum_congr rfl
      intro w _
      have eq : 2^(a+b) = (2:ℕ)^b * 2^a := by rw [pow_add, Nat.mul_comm]
      obtain ⟨yes, no⟩ := target R slow eq fit miss w
      rw [yes, if_neg no, Nat.zero_add]
    · rw [if_neg (ne_of_gt h), Nat.add_zero]
      rw [mem_range] at hj
      have bud : 4 * 2^(n-2*j) ≤ 2^(a+b) := quarter (by unfold n at *; omega)
      apply sum_congr rfl
      intro w _
      obtain ⟨no1, no2⟩ := noLarge R (D := 2^b) h miss bud w
      rw [if_neg no1, if_neg no2]
  change (∑ j ∈ range (n/2+1), cell R (3*q) (2^b) j (2^(n-2*j))) =
    (∑ j ∈ range (n/2+1), cell R (8*q) (2^b) j (2^(n-2*j))) + count R r a
  rw [sum_congr rfl main, sum_add_distrib, sum_ite_eq',
    if_pos (mem_range.mpr (by unfold n; omega))]

#print axioms sameSmall
#print axioms noLarge
#print axioms target
#print axioms isolate
end Deadline
