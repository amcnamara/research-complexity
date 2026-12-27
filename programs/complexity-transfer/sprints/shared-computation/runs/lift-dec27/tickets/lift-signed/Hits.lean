import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic

/-!
The weights in the downward-closure rank calculation sum by group.
A bit absent from the support costs one dimension, a present bit costs m - 1.
The test on the hit groups can be any predicate encoded by a natural number.
-/
namespace GroupedHits
open Finset

def weight (m : ℕ) (b : Bool) : ℕ := if b then m - 1 else 1
def block {k : ℕ} (m : ℕ) (x : Fin k → Bool) : ℕ := ∏ i, weight m (x i)
def hit {k : ℕ} (x : Fin k → Bool) : Bool := decide (x ≠ fun _ => false)

theorem fiber {m : ℕ} (hm : 1 ≤ m) (k : ℕ) (b : Bool) :
    (∑ x : Fin k → Bool, if hit x = b then block m x else 0) = weight (m^k) b := by
  have all : (∑ x : Fin k → Bool, block m x) = m^k := by
    unfold block
    rw [← Fintype.sum_pow, Fintype.sum_bool]
    simp [weight, Nat.sub_add_cancel hm]
  have empty : (∑ x : Fin k → Bool, if hit x = false then block m x else 0) = 1 := by
    simp [hit, block, weight]
  cases b with
  | false => exact empty
  | true =>
    have h : (∑ x : Fin k → Bool, if hit x = true then block m x else 0) +
        (∑ x : Fin k → Bool, if hit x = false then block m x else 0) = m^k := by
      rw [← Finset.sum_add_distrib, ← all]
      refine sum_congr rfl fun x _ => ?_
      cases hit x <;> simp
    rw [empty] at h
    simp only [weight, if_true]
    omega

theorem collapse {V : Type*} [Fintype V] [DecidableEq V] {m : ℕ} (hm : 1 ≤ m)
    (k : ℕ) (test : (V → Bool) → ℕ) :
    (∑ x : V → Fin k → Bool, (∏ i, block m (x i)) * test (fun i => hit (x i))) =
    ∑ g : V → Bool, (∏ i, weight (m^k) (g i)) * test g := by
  classical
  symm
  simp_rw [← fiber hm k, Fintype.prod_sum, Finset.sum_mul]
  rw [Finset.sum_comm]
  refine sum_congr rfl fun x _ => ?_
  rw [Finset.sum_eq_single (fun i => hit (x i))]
  · simp
  · intro g _ h
    have hne : ¬ ∀ i, hit (x i) = g i := fun he => h (funext he).symm
    rw [Fintype.prod_ite_zero, if_neg hne, zero_mul]
  · simp

#print axioms fiber
#print axioms collapse
end GroupedHits
