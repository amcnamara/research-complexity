import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Ring.Nat
import Mathlib.Tactic.Ring

/- The coordinate partition and compilation are hand arguments.
   These checks begin with the local multiplicity inequalities. -/
namespace Hour07Chunks
open Finset

/-- With step B, r chosen parts have total integer weight w and product m. -/
inductive Parts (B : ℕ) : ℕ → ℕ → ℕ → Prop
  | empty : Parts B 0 0 1
  | add {r w m t n : ℕ} (p : Parts B r w m)
      (lo : 2^(B*t) ≤ n) (hi : n ≤ 2^(B*t+B)) :
      Parts B (r+1) (w+t) (m*n)

theorem product_bounds {B r w m : ℕ} (p : Parts B r w m) :
    2^(B*w) ≤ m ∧ m ≤ 2^(B*w+B*r) := by
  induction p with
  | empty => simp
  | @add r w m t n _ lo hi ih =>
    constructor
    · rw [Nat.mul_add, pow_add]
      exact Nat.mul_le_mul ih.1 lo
    · have h : B*(w+t)+B*(r+1) = B*w+B*r+(B*t+B) := by ring
      rw [h, pow_add]
      exact Nat.mul_le_mul ih.2 hi

/-- A winning population of at least factor times the losing population
    must contain a winning class at the next rounded threshold. -/
theorem rounded_step {ι : Type} (C : Finset ι) (size score : ι → ℕ)
    (B r a q e M factor : ℕ) (hc : C.card ≤ M)
    (cost : M * 2^(q+B*r) ≤ factor)
    (parts : ∀ i ∈ C, Parts B r (score i) (size i))
    (lost : 2^(a*q) ≤ e) (win : factor*e ≤ ∑ i ∈ C, size i)
    (pos : 0 < ∑ i ∈ C, size i) :
    ∃ i ∈ C, (a+1)*q ≤ B*score i := by
  have hn : C.Nonempty := by
    by_contra hh
    rw [not_nonempty_iff_eq_empty.mp hh, sum_empty] at pos
    omega
  by_contra! h
  have bound : ∑ i ∈ C, size i < ∑ _i ∈ C, 2^((a+1)*q+B*r) := by
    apply sum_lt_sum_of_nonempty hn
    intro i hi
    apply lt_of_le_of_lt (product_bounds (parts i hi)).2
    exact pow_lt_pow_right₀ (by decide : (1:ℕ) < 2) (Nat.add_lt_add_right (h i hi) _)
  simp only [sum_const, nsmul_eq_mul, Nat.cast_id] at bound
  have hpow : (a+1)*q+B*r = q+B*r+a*q := by ring
  have hfin : C.card * 2^((a+1)*q+B*r) ≤ factor*e := by
    rw [hpow, pow_add, ← Nat.mul_assoc]
    exact Nat.mul_le_mul ((Nat.mul_le_mul_right _ hc).trans cost) lost
  exact (not_lt_of_ge (hfin.trans win)) bound

/-- Unary copies of the largest weight of each part fit the total width. -/
theorem copies (B r i M total : ℕ) (hb : 0 < B) (h : B * total ≤ i)
    (width : i ≤ B * (M * r)) : total ≤ M * r := by
  exact Nat.le_of_mul_le_mul_left (h.trans width) hb

#print axioms product_bounds
#print axioms rounded_step
#print axioms copies
end Hour07Chunks
