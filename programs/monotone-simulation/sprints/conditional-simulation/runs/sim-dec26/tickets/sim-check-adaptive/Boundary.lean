import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace AdaptiveBoundary
open Finset
open scoped Classical

-- A first change at any specified level has the same earlier prefix
-- and a change of the test selected by that prefix.
def splitAt {X A : Type} (node : X → A) (test : A → X → Bool) (x y : X) :=
  node x = node y ∧ test (node x) x ≠ test (node y) y

-- On a chain no prefix can pay twice, even if other bits also change.
theorem chain {X A : Type} [Fintype A]
    (path : ℕ → X) (node : X → A) (test : A → X → Bool)
    (up : ∀ a i j, i ≤ j → test a (path i) = true → test a (path j) = true)
    (steps : Finset ℕ)
    (first : ∀ i ∈ steps, splitAt node test (path i) (path (i+1))) :
    steps.card ≤ Fintype.card A := by
  let key := fun i => node (path i)
  have jump (i : ℕ) (hi : i ∈ steps) :
      test (key i) (path i) = false ∧ test (key i) (path (i+1)) = true := by
    obtain ⟨same, diff⟩ := first i hi
    rw [← same] at diff
    have h := up (key i) i (i+1) (Nat.le_succ _)
    change test (key i) (path i) ≠ test (key i) (path (i+1)) at diff
    cases b : test (key i) (path i) <;> cases c : test (key i) (path (i+1)) <;>
      simp [b,c] at h diff ⊢
  have separate (i j : ℕ) (hi : i ∈ steps) (hj : j ∈ steps) (lt : i < j) :
      key i ≠ key j := by
    intro eq
    have high := up (key i) (i+1) j lt (jump i hi).2
    rw [eq, (jump j hj).1] at high
    contradiction
  have inj : Set.InjOn key ↑steps := by
    intro i hi j hj eq
    rcases Nat.lt_trichotomy i j with lt|e|gt
    · exact (separate i j hi hj lt eq).elim
    · exact e
    · exact (separate j i hj hi gt eq.symm).elim
  rw [← card_image_of_injOn inj]
  exact card_le_univ _

-- 'side a' is true for DNF, false for CNF. A certificate is
-- needed at an endpoint only on the indicated side of its own test.
theorem incident {X E A : Type} [Fintype X] [Fintype E] [DecidableEq E]
    (node : X → A) (test : A → X → Bool) (side : A → Bool)
    (flip : E → Equiv.Perm X) (back : ∀ e x, flip e (flip e x) = x)
    (mu : X → ℝ) (pos : ∀ x, 0 ≤ mu x) (total : ∑ x, mu x = 1)
    (ratio : ∀ e x, mu x ≤ 7 * mu (flip e x))
    (w : ℕ) (cert : X → Finset E) (small : ∀ x, (cert x).card ≤ w)
    (holds : ∀ x, test (node x) x = side (node x) →
      ∀ e, e ∉ cert x → test (node x) (flip e x) = test (node x) x) :
    ∑ e, ∑ x, (if splitAt node test x (flip e x)
      then mu x else 0) ≤ 8 * (w : ℝ) := by
  let pay := fun (e : E) (x : X) => if e ∈ cert x then mu x else 0
  have nonneg (e : E) (x : X) : 0 ≤ pay e x := by
    dsimp [pay]
    split <;> simp [pos]
  have covered (x y : X) (e : E) (fy : flip e x = y) (change : splitAt node test x y) :
      e ∈ cert x ∨ e ∈ cert y := by
    subst y
    obtain ⟨same,diff⟩ := change
    by_cases right : test (node x) x = side (node x)
    · left
      by_contra miss
      rw [← same] at diff
      exact diff (holds x right e miss).symm
    · right
      by_contra miss
      have s : test (node (flip e x)) (flip e x) = side (node (flip e x)) := by
        rw [← same] at diff ⊢
        revert right diff
        cases test (node x) x <;> cases test (node x) (flip e x) <;>
          cases side (node x) <;> decide
      have bad := holds (flip e x) s e miss
      rw [back, ← same] at bad
      rw [← same] at diff
      exact diff bad
  have bound (e : E) (x : X) :
      (if splitAt node test x (flip e x) then mu x else 0)
        ≤ pay e x + 7 * pay e (flip e x) := by
    have a := nonneg e x
    have b := nonneg e (flip e x)
    split
    next h =>
      rcases covered x _ e rfl h with hx | hy
      · have p : pay e x = mu x := if_pos hx
        linarith
      · have p : pay e (flip e x) = mu (flip e x) := if_pos hy
        linarith [ratio e x]
    next => linarith
  have charge (x : X) : (∑ e, pay e x) ≤ (w : ℝ)*mu x := by
    have le : ((cert x).card : ℝ) ≤ w := Nat.cast_le.mpr (small x)
    simpa [pay, ← sum_filter] using mul_le_mul_of_nonneg_right le (pos x)
  calc
    _ ≤ ∑ e, ∑ x, (pay e x + 7 * pay e (flip e x)) :=
        sum_le_sum fun e _ => sum_le_sum fun x _ => bound e x
    _ = ∑ e, 8 * ∑ x, pay e x := by
      apply sum_congr rfl
      intro e _
      rw [sum_add_distrib, ← mul_sum, Equiv.sum_comp (flip e) (pay e)]
      linarith
    _ = 8 * ∑ x, ∑ e, pay e x := by rw [← mul_sum, sum_comm]
    _ ≤ 8 * ∑ x, (w : ℝ)*mu x :=
      mul_le_mul_of_nonneg_left (sum_le_sum fun x _ => charge x) (by norm_num)
    _ = _ := by rw [← mul_sum, total, mul_one]

#print axioms chain
#print axioms incident
end AdaptiveBoundary
