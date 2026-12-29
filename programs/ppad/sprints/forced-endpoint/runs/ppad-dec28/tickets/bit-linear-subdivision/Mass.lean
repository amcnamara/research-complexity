import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Algebra.BigOperators.Ring.Finset

/- Count ordered pairs of source positions at the same address digit.
   I is one family of positions, D the digit indices, R the records.
   A is the 0/1 support matrix. It suffices here that its entries are natural.
   good records the pairs handled by the separate path/placement argument. -/
namespace AddressMass

open Finset

variable {I D R : Type} [Fintype I] [Fintype D] [Fintype R] [DecidableEq D]

def pairs (a : I → R → ℕ) (i j : I) := ∑ r, a i r * a j r

theorem double_sum (a : I → R → ℕ) :
    ∑ i, ∑ j, pairs a i j = ∑ r, (∑ i, a i r)^2 := by
  simp_rw [pairs]
  calc
    _ = ∑ i, ∑ r, ∑ j, a i r * a j r := by
      apply sum_congr rfl
      intro i _
      rw [sum_comm]
    _ = _ := by
      rw [sum_comm]
      apply sum_congr rfl
      intro r _
      rw [sq, sum_mul]
      simp only [mul_sum]

def digit (d : I → D) (i : I) (x : D) : ℕ := if d i = x then 1 else 0

omit [Fintype I] in
theorem indicator (d : I → D) (i j : I) :
    pairs (digit d) i j = if d i = d j then 1 else 0 := by
  simp [pairs, digit, eq_comm]

theorem charge (d : I → D) (a : I → R → ℕ) (g : I → I → ℕ) (U : ℕ)
    (split : ∀ i j, d i = d j → 1 ≤ pairs a i j + g i j)
    (cap : ∑ i, ∑ j, g i j ≤ U) :
    Fintype.card I ^ 2 ≤ Fintype.card D * ((∑ r, (∑ i, a i r)^2) + U) := by
  have cs : (∑ x, ∑ i, digit d i x)^2 ≤
      Fintype.card D * ∑ x, (∑ i, digit d i x)^2 := by
    simpa using (sq_sum_le_card_mul_sum_sq (s := univ) (f := fun x => ∑ i, digit d i x))
  have hc : ∑ x, ∑ i, digit d i x = Fintype.card I := by
    rw [sum_comm]
    simp [digit]
  rw [hc, ← double_sum] at cs
  apply cs.trans
  apply Nat.mul_le_mul_left
  calc
    _ ≤ ∑ i, ∑ j, (pairs a i j + g i j) := by
      refine sum_le_sum fun i _ => sum_le_sum fun j _ => ?_
      rw [indicator]
      split
      · exact split i j ‹_›
      · exact Nat.zero_le _
    _ ≤ _ := by
      simp only [sum_add_distrib, double_sum]
      exact Nat.add_le_add_left cap _

theorem arbitrary_reads (a : I → R → ℕ) (C : ℕ) (cols : ∀ r, (∑ i, a i r) ≤ C) :
    (∑ r, (∑ i, a i r)^2) ≤ Fintype.card R * C^2 := by
  have h : (∑ r, (∑ i, a i r)^2) ≤ ∑ _ : R, C^2 :=
    sum_le_sum fun r _ => Nat.pow_le_pow_left (cols r) _
  simpa using h

theorem bounded_reads (a : I → R → ℕ) (b C : ℕ)
    (rows : ∀ i, (∑ r, a i r) ≤ b) (cols : ∀ r, (∑ i, a i r) ≤ C) :
    (∑ r, (∑ i, a i r)^2) ≤ C * (Fintype.card I * b) := by
  calc
    _ ≤ ∑ r, C * (∑ i, a i r) := by
      simp only [sq]
      exact sum_le_sum fun r _ => Nat.mul_le_mul_right _ (cols r)
    _ ≤ _ := by
      rw [← mul_sum, sum_comm]
      apply Nat.mul_le_mul_left
      simpa using (sum_le_sum (s := univ) (fun i _ => rows i))

#print axioms double_sum
#print axioms indicator
#print axioms charge
#print axioms arbitrary_reads
#print axioms bounded_reads
end AddressMass
