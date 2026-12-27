import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card

/-! Integer masses for the affine partition argument. In the application
mu counts full inputs, nu counts planted inputs multiplied by the alphabet
size, and ev counts the subset with a clean unique collision and deviation.
All partitions may be padded by empty cells. -/
namespace LengthBound
open Finset
variable {P L I : Type} [Fintype P] [Fintype L] [Fintype I] [DecidableEq P]

/-- Total mass equality and agreement off the charged cells suffice.
Individual charged cells can have arbitrarily different masses. -/
theorem move {Z : ℕ} (mu nu ev : L → ℕ) (C : L → Prop) [DecidablePred C]
    (base : ∑ l, mu l = Z) (plant : ∑ l, nu l = Z)
    (small : ∀ l, ev l ≤ nu l)
    (off : ∀ l, ¬ C l → ev l = 0 ∧ nu l = mu l) :
    ∑ l, ev l ≤ ∑ l, if C l then mu l else 0 := by
  have point (l : L) : ev l + mu l ≤ (if C l then mu l else 0) + nu l := by
    by_cases h : C l
    · rw [if_pos h, add_comm (mu l)]
      exact Nat.add_le_add_right (small l) _
    · obtain ⟨a, b⟩ := off l h
      rw [if_neg h, a, b]
  have h := sum_le_sum (s := univ) (fun l _ => point l)
  rw [sum_add_distrib, sum_add_distrib, base, plant] at h
  exact Nat.le_of_add_le_add_right h

/-- A single output can be charged on average at most K times.
Each leaf chooses its own set of pairs. -/
theorem one {Z K : ℕ} (mu : L → ℕ) (nu ev : P → L → ℕ) (cost : L → Finset P)
    (base : ∑ l, mu l = Z) (plant : ∀ p, ∑ l, nu p l = Z)
    (small : ∀ p l, ev p l ≤ nu p l)
    (off : ∀ p l, p ∉ cost l → ev p l = 0 ∧ nu p l = mu l)
    (cap : ∀ l, (cost l).card ≤ K) :
    ∑ p, ∑ l, ev p l ≤ K * Z := by
  calc
    _ ≤ ∑ p, ∑ l, if p ∈ cost l then mu l else 0 := by
      exact sum_le_sum (fun p _ => move mu (nu p) (ev p) (fun l => p ∈ cost l)
        base (plant p) (small p) (off p))
    _ = ∑ l, (cost l).card * mu l := by
      rw [sum_comm]
      apply sum_congr rfl
      intro l _
      rw [← sum_filter]
      have eq : univ.filter (fun p => p ∈ cost l) = cost l := by ext; simp
      rw [eq, sum_const, Nat.nsmul_eq_mul]
    _ ≤ ∑ l, K * mu l := sum_le_sum fun l _ => Nat.mul_le_mul_right _ (cap l)
    _ = _ := by rw [← mul_sum, base]

/-- The exact decoder must detect every clean singleton collision.
The common restriction, rank pruning and the bounds on clean mass
supply the hypotheses in result.md. -/
theorem length {Z K R : ℕ} (mu : I → L → ℕ) (nu ev : I → P → L → ℕ)
    (cost : I → L → Finset P) (base : ∀ i, ∑ l, mu i l = Z)
    (plant : ∀ i p, ∑ l, nu i p l = Z)
    (small : ∀ i p l, ev i p l ≤ nu i p l)
    (off : ∀ i p l, p ∉ cost i l → ev i p l = 0 ∧ nu i p l = mu i l)
    (cap : ∀ i l, (cost i l).card ≤ K)
    (cover : ∀ p, R ≤ ∑ i, ∑ l, ev i p l) :
    Fintype.card P * R ≤ Fintype.card I * (K * Z) := by
  have bound := sum_le_sum (s := univ) (fun p _ => cover p)
  rw [sum_comm (f := fun p i => ∑ l, ev i p l)] at bound
  have all := sum_le_sum (s := univ) fun i _ =>
    one (mu i) (nu i) (ev i) (cost i) (base i) (plant i) (small i) (off i) (cap i)
  simpa only [sum_const, card_univ, Nat.nsmul_eq_mul] using bound.trans all

end LengthBound
#print axioms LengthBound.move
#print axioms LengthBound.one
#print axioms LengthBound.length
