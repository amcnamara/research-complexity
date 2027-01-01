import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Data.Nat.Factorial.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace EdgeReview

/-- A class of labels with equal or complementary signatures on the word set. -/
theorem signature_class (v : ℕ) (hv : 3 ≤ v) :
    8 * v.choose 3 ≤ 5 * 2^(v-1) := by
  by_cases h : 5 ≤ v
  · clear hv
    induction v, h using Nat.le_induction with
    | base => decide
    | succ v hv ih =>
      have hp : 0 < v + 1 - 3 := by omega
      have hs : v + 1 ≤ 2 * (v + 1 - 3) := by omega
      have ht : (v + 1 - 1) = (v - 1) + 1 := by omega
      apply Nat.le_of_mul_le_mul_right _ hp
      rw [mul_assoc 8, ← Nat.choose_mul_succ_eq, ← mul_assoc, ht, pow_succ, mul_assoc 5]
      calc
        _ ≤ (5 * 2^(v-1)) * (2 * (v + 1 - 3)) := Nat.mul_le_mul ih hs
        _ = _ := by ring
  · have hsmall : v = 3 ∨ v = 4 := by omega
    rcases hsmall with rfl|rfl <;> decide

/-- Number of pairings on twice the argument many labels. -/
def pairs : ℕ → ℕ
  | 0 => 1
  | m+1 => (2*m+1) * pairs m

/-- Worst case for a fixed number of supported pairs, with no spare pairs. -/
theorem full_support (j : ℕ) :
    j^3 * j.factorial ≤ 16 * pairs j := by
  by_cases h : 5 ≤ j
  · induction j, h using Nat.le_induction with
    | base => decide
    | succ j hj ih =>
      have step : (j+1)^4 ≤ (2*j+1) * j^3 := by
        obtain ⟨q, rfl⟩ := Nat.exists_eq_add_of_le hj
        linarith only [Nat.zero_le (q^4 + 17*q^3 + 99*q^2 + 211*q)]
      rw [pairs, Nat.factorial_succ]
      calc
        _ = (j+1)^4 * j.factorial := by ring
        _ ≤ ((2*j+1) * j^3) * j.factorial := Nat.mul_le_mul_right _ step
        _ = (2*j+1) * (j^3 * j.factorial) := by ring
        _ ≤ (2*j+1) * (16 * pairs j) := Nat.mul_le_mul_left _ ih
        _ = _ := by ring
  · have hs : j = 0 ∨ j = 1 ∨ j = 2 ∨ j = 3 ∨ j = 4 := by omega
    rcases hs with rfl|rfl|rfl|rfl|rfl <;> decide

/-- If j pairs must match opposite nonzero rows and t other pairs are free,
the expected number of deletions is at most 16 divided by (j+t)^2. -/
theorem deletion (j t : ℕ) (hj : 2 ≤ j) :
    (j+t)^2 * j * j.factorial * pairs t ≤ 16 * pairs (j+t) := by
  induction t with
  | zero =>
    simpa only [Nat.add_zero, pairs, mul_one, show j^3 = j^2*j by ring] using full_support j
  | succ t ih =>
    have step : ((j+t)+1)^2 * (2*t+1) ≤ (2*(j+t)+1) * (j+t)^2 := by
      obtain ⟨p,rfl⟩ := Nat.exists_eq_add_of_le hj
      linarith only [Nat.zero_le (2*p*(2+p+t)^2 + (4*p+4)*(2+p+t) + 2*p)]
    rw [← Nat.add_assoc]
    simp only [pairs]
    calc
      _ = ((j+t+1)^2 * (2*t+1)) * (j * j.factorial * pairs t) := by ring
      _ ≤ ((2*(j+t)+1) * (j+t)^2) * (j * j.factorial * pairs t) :=
          Nat.mul_le_mul_right _ step
      _ = (2*(j+t)+1) * ((j+t)^2 * j * j.factorial * pairs t) := by ring
      _ ≤ (2*(j+t)+1) * (16 * pairs (j+t)) := Nat.mul_le_mul_left _ ih
      _ = _ := by ring

/-- The extra one absorbs the lost odd label even on an adaptive branch.
Here m is the initial pair count and d the count of deleted pairs. -/
theorem rounding (n m l d M : ℕ) (hm : 3 ≤ m) (hn : n ≤ 2*m+1)
    (h : l+d = m) (cost : d*m^2 ≤ 16*M) :
    (n+1)^3 ≤ 8 * (l+1)^3 + 1024*M := by
  have hc : (n+1)^3 ≤ (2*(m+1))^3 := Nat.pow_le_pow_left (by omega) 3
  have hl : l+1 ≤ m+1 := by omega
  have ha : (m+1)^2 + (m+1)*(l+1) + (l+1)^2 ≤ 8*m^2 := by
    have hb := Nat.mul_le_mul_left (m+1) hl
    have he := Nat.pow_le_pow_left hl 2
    nlinarith [Nat.mul_le_mul_left m hm]
  have hh := Nat.mul_le_mul_left d ha
  rw [← h] at hc hh cost
  linarith only [hh, hc, cost]

/-- One-based rounds, with slot zero used for the initial size only. -/
theorem weighted_rounds (B M : ℕ → ℕ) (h : ℕ)
    (step : ∀ i < h, B i ≤ 8 * B (i+1) + 1024 * M (i+1)) :
    B 0 ≤ 8^h * B h + 1024 * ∑ i ∈ Finset.range h, 8^i * M (i+1) := by
  induction h with
  | zero => simp
  | succ h ih =>
    have hu := ih (fun i hi => step i (by omega))
    have hv := Nat.mul_le_mul_left (8^h) (step h (by omega))
    rw [Finset.sum_range_succ, pow_succ]
    linarith only [hu, hv]

#print axioms signature_class
#print axioms full_support
#print axioms deletion
#print axioms rounding
#print axioms weighted_rounds
end EdgeReview
