import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Nat.Basic

/-! Fix a short list of trials simultaneously on all masks by averaging
a product of integer penalties. Only one-mask bounds enter. -/
namespace IndependentReview
open Finset Fintype

variable {A X : Type*} [Fintype A] [Fintype X] [Nonempty A]

private theorem average (p : A → X → ℕ) (w : X → ℕ)
    (cost : ∀ x, (∑ a, p a x) ≤ 2 * Fintype.card A) :
    ∃ a, (∑ x, w x * p a x) ≤ 2 * ∑ x, w x := by
  by_contra h
  have strict : (∑ _a : A, 2 * ∑ x, w x) < ∑ a, ∑ x, w x * p a x := by
    apply sum_lt_sum_of_nonempty univ_nonempty
    exact fun a _ => lt_of_not_ge (fun ha => h ⟨a, ha⟩)
  apply (not_le_of_gt strict)
  rw [sum_comm, sum_const, card_univ, nsmul_eq_mul]
  calc
    _ ≤ ∑ x, w x * (2 * Fintype.card A) := by
      apply sum_le_sum
      intro x _
      rw [← mul_sum]
      exact Nat.mul_le_mul_left _ (cost x)
    _ = _ := by rw [← sum_mul]; ac_rfl

def misses (bad : A → X → Bool) (l : List A) (x : X) :=
  (l.filter fun a => bad a x).length

private theorem listBound (bad : A → X → Bool) (m : ℕ)
    (few : ∀ x, (univ.filter fun a => bad a x).card * m ≤ Fintype.card A)
    (t : ℕ) : ∃ l : List A, l.length = t ∧
      (∑ x, m ^ misses bad l x) ≤ 2^t * Fintype.card X := by
  induction t with
  | zero => exact ⟨[], rfl, by simp [misses]⟩
  | succ t ih =>
    obtain ⟨l, len, cap⟩ := ih
    let p := fun a x => if bad a x then m else 1
    have cost (x : X) : (∑ a, p a x) ≤ 2 * Fintype.card A := by
      calc
        _ ≤ ∑ a, ((if bad a x then m else 0) + 1) := by
          apply sum_le_sum
          intro a _
          dsimp [p]
          split <;> omega
        _ ≤ _ := by
          rw [sum_add_distrib, ← sum_filter, sum_const, sum_const, card_univ,
            nsmul_eq_mul, nsmul_eq_mul, mul_one]
          rw [two_mul]
          exact Nat.add_le_add_right (few x) _
    obtain ⟨a, price⟩ := average p (fun x => m ^ misses bad l x) cost
    refine ⟨a :: l, by simp [len], ?_⟩
    have step (x : X) : m ^ misses bad (a :: l) x = m ^ misses bad l x * p a x := by
      cases h : bad a x <;> simp [misses, p, h, pow_succ]
    simp_rw [step]
    apply price.trans
    rw [pow_succ', mul_assoc]
    exact Nat.mul_le_mul_left 2 cap

/-- A single family of 4D+1 draws gives a strict majority at every input.
The bad event need not name any of the arbitrary off-promise answers. -/
theorem fixTrials (bad : A → X → Bool) (n g : ℕ) (wide : 16 ≤ g)
    (size : Fintype.card X ≤ 2^n)
    (few : ∀ x, (univ.filter fun a => bad a x).card * 2^(g-2) ≤ Fintype.card A) :
    ∃ l : List A, l.length = 4*(1+n/g)+1 ∧ ∀ x, 2 * misses bad l x < l.length := by
  let D := 1 + n/g
  let t := 4*D+1
  have hn : n < g * D := by
    have rem := Nat.mod_lt n (show 0 < g by omega)
    have decomp := Nat.mod_add_div n g
    unfold D
    rw [Nat.mul_add, Nat.mul_one]
    omega
  have budget : 2*(t+n) < (g-2)*t := by
    have aux := Nat.mul_le_mul_right D wide
    have id := congrArg (fun z : ℕ => z * D) (show g - 2 + 2 = g by omega)
    simp only [Nat.add_mul] at id
    unfold t
    rw [Nat.mul_add (g-2), Nat.mul_one, Nat.mul_left_comm (g-2) 4 D]
    omega
  obtain ⟨l, len, cost⟩ := listBound bad (2^(g-2)) few t
  refine ⟨l, len, ?_⟩
  intro x
  have small : (2:ℕ)^((g-2) * misses bad l x) ≤ 2^(t+n) := by
    rw [pow_mul, pow_add]
    exact le_trans (single_le_sum (f := fun y => (2^(g-2)) ^ misses bad l y)
      (fun _ _ => Nat.zero_le _) (mem_univ x)) (cost.trans (Nat.mul_le_mul_left _ size))
  have bound : (g-2)*misses bad l x ≤ t+n := by
    by_contra! h
    exact not_lt_of_ge small (Nat.pow_lt_pow_right (by decide) h)
  by_contra! h
  rw [len] at h
  have high := Nat.mul_le_mul_left (g-2) h
  rw [Nat.mul_left_comm (g-2) 2] at high
  omega

#print axioms fixTrials
end IndependentReview
