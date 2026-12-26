import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace AnchorCount
open Finset

/-- One step per pair. The budget counts potential further matches. -/
inductive Scan : ℕ → ℕ → Type
  | stop {h} : Scan 0 h
  | pass {n h} : Scan n h → Scan (n+1) h
  | ask {n h} (required : Bool) (matched : Scan n h) (skip : Scan n (h+1)) :
      Scan (n+1) (h+1)

/-- Count records before cancellations. All columns use the same anchor. -/
def count : {n h : ℕ} → Scan n h → (Fin n → Bool) → ℕ
  | _, _, .stop, _ => 1
  | _, _, .pass t, a => count t (Fin.tail a)
  | _, _, .ask r t u, a =>
      count t (Fin.tail a) + if a 0 = r then count u (Fin.tail a) else 0

theorem split {n : ℕ} (f : (Fin (n+1) → Bool) → ℕ) :
    ∑ a, f a =
      ∑ a : Fin n → Bool, (f (Fin.cons false a) + f (Fin.cons true a)) := by
  rw [← (Fin.consEquiv (fun _ : Fin (n+1) => Bool)).sum_comp f,
    Fintype.sum_prod_type, Fintype.sum_bool, Finset.sum_add_distrib, add_comm]
  rfl

theorem bound {n h : ℕ} (t : Scan n h) :
    ∑ a, count t a ≤ 2^n * 2^h := by
  induction t with
  | @stop h =>
      simpa using Nat.one_le_two_pow (n := h)
  | @pass n h t ih =>
      rw [split]
      simp only [count, Fin.tail_cons, sum_add_distrib, pow_succ]
      linarith
  | @ask n h r t u it iu =>
      rw [split]
      cases r <;> simp only [count, Fin.cons_zero, Fin.tail_cons, Bool.false_eq_true,
        Bool.true_eq_false, ↓reduceIte, add_zero, sum_add_distrib] <;>
        simp only [pow_succ] at * <;> linarith

/-- A single arbitrary weighted list can share all bits. -/
theorem shared {n : ℕ} {I : Type*} (s : Finset I) (h : I → ℕ)
    (t : ∀ i, Scan n (h i)) (w : I → ℕ) :
    ∑ a, ∑ i ∈ s, w i * count (t i) a ≤ 2^n * ∑ i ∈ s, w i * 2^(h i) := by
  rw [sum_comm, mul_sum]
  refine sum_le_sum fun i _ => ?_
  rw [← mul_sum, mul_left_comm]
  exact Nat.mul_le_mul_left _ (bound (t i))

#print axioms bound
#print axioms shared
end AnchorCount
