import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Finset.Range
import Mathlib.Algebra.Order.Ring.Nat

/- Event times are arbitrary. A word contributes at most once. The two
   preparation times here are constants across the whole mixed bin. -/
namespace Rate
open Finset
open scoped Classical

abbrev Times := ℕ → ℕ → ℕ → Prop

def hit (R : Times) (j w H : ℕ) : Prop :=
  ∃ t, R j w t ∧ t ≤ H

def gate (R : Times) (P D j w M : ℕ) : Prop :=
  ∃ t, R j w t ∧ max (P+t) (D*t) ≤ M

noncomputable def population (R : Times) (r a : ℕ) : ℕ :=
  ∑ w ∈ range (2^r), if hit R r w (2^a) then 1 else 0

noncomputable def cell (R : Times) (P D j M : ℕ) : ℕ :=
  ∑ w ∈ range (2^j), if gate R P D j w M then 1 else 0

noncomputable def bin (R : Times) (P D n : ℕ) : ℕ :=
  ∑ j ∈ range (n/2+1), cell R P D j (2^(n-2*j))

theorem everyEarlier (R : Times) {P D M : ℕ} (slow : 4 ≤ D)
    (room : 4*P ≤ 3*M) (j w : ℕ) :
    gate R P D j w M ↔ ∃ t, R j w t ∧ D*t ≤ M := by
  constructor
  · rintro ⟨t, h, e⟩
    exact ⟨t, h, (max_le_iff.mp e).2⟩
  · rintro ⟨t, h, e⟩
    have ht := Nat.mul_le_mul_right t slow
    exact ⟨t, h, max_le (by omega) e⟩

theorem beforeStart (R : Times) {P M : ℕ} (late : M < P) (D j w : ℕ) :
    ¬ gate R P D j w M := by
  rintro ⟨t, _, h⟩
  have := (max_le_iff.mp h).1
  omega

theorem shift {i j : ℕ} (le : i+2 ≤ j) : 4 * 2^i ≤ (2:ℕ)^j := by
  calc 4 * 2^i = 2^(i+2) := by rw [pow_add, Nat.mul_comm]; rfl
       _ ≤ _ := Nat.pow_le_pow_right (by decide) le

theorem isolate (R : Times) {P Q a b r : ℕ} (slow : 4 ≤ (2:ℕ)^b)
    (openLo : 2^(a+b) < 4*P) (openHi : 4*P ≤ 3*2^(a+b))
    (shutLo : 2^(a+b) < Q) (shutHi : Q ≤ 2*2^(a+b)) :
    bin R P (2^b) (2*r+a+b) =
    bin R Q (2^b) (2*r+a+b) + population R r a := by
  let n := 2*r+a+b
  have each (j : ℕ) (hj : j ∈ range (n/2+1)) :
      cell R P (2^b) j (2^(n-2*j)) =
      cell R Q (2^b) j (2^(n-2*j)) + if j = r then population R r a else 0 := by
    rcases lt_trichotomy j r with h | h | h
    · rw [if_neg (ne_of_lt h), Nat.add_zero]
      have room : 4*2^(a+b) ≤ 2^(n-2*j) := shift (by unfold n; omega)
      apply sum_congr rfl
      intro w _
      rw [everyEarlier R slow (by omega : 4*P ≤ 3*2^(n-2*j)),
          everyEarlier R slow (by omega : 4*Q ≤ 3*2^(n-2*j))]
    · subst j
      rw [if_pos rfl, show n-2*r = a+b by unfold n; omega]
      unfold cell population
      rw [← sum_add_distrib]
      apply sum_congr rfl
      intro w _
      have exactHit : gate R P (2^b) r w (2^(a+b)) ↔ hit R r w (2^a) := by
        rw [everyEarlier R slow openHi, pow_add, Nat.mul_comm ((2:ℕ)^a)]
        unfold hit
        simp only [Nat.mul_le_mul_left_iff (by omega : 0 < (2:ℕ)^b)]
      rw [exactHit, if_neg (beforeStart R shutLo (2^b) r w), Nat.zero_add]
    · rw [if_neg (ne_of_gt h), Nat.add_zero]
      rw [mem_range] at hj
      have room : 4*2^(n-2*j) ≤ 2^(a+b) := shift (by unfold n at *; omega)
      apply sum_congr rfl
      intro w _
      rw [if_neg (beforeStart R (by omega : 2^(n-2*j) < P) (2^b) j w),
          if_neg (beforeStart R (by omega : 2^(n-2*j) < Q) (2^b) j w)]
  unfold bin
  change (∑ j ∈ range (n/2+1), cell R P (2^b) j (2^(n-2*j))) =
    (∑ j ∈ range (n/2+1), cell R Q (2^b) j (2^(n-2*j))) + population R r a
  rw [sum_congr rfl each, sum_add_distrib, sum_ite_eq',
    if_pos (mem_range.mpr (by unfold n; omega))]

#print axioms everyEarlier
#print axioms beforeStart
#print axioms isolate
end Rate
