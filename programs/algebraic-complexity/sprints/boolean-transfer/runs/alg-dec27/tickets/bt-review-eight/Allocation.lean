import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- A finite acyclic network with primaries at level zero. The weight
   w j i is on the arc from i to j. Repeated wires may be combined. -/
namespace ShiftCheck
open Finset
noncomputable section

variable {I : Type} [Fintype I]

def step (w : I → I → ℝ) (seed : I → ℝ) : ℕ → I → ℝ
  | 0 => fun _ => 0
  | n+1 => fun i => seed i + ∑ j, |w j i| * step w seed n j

theorem stable (w : I → I → ℝ) (seed : I → ℝ) (level : I → ℕ) (d : ℕ)
    (depth : ∀ i, level i ≤ d)
    (dag : ∀ j i, w j i ≠ 0 → level i < level j)
    (n : ℕ) (i : I) (past : d < level i + n) :
    step w seed (n+1) i = step w seed n i := by
  induction n generalizing i with
  | zero =>
    have := depth i
    omega
  | succ n ih =>
    change seed i + (∑ j, |w j i| * step w seed (n+1) j) =
      seed i + (∑ j, |w j i| * step w seed n j)
    congr 1
    refine sum_congr rfl fun j _ => ?_
    by_cases h : w j i = 0
    · simp [h]
    · have := dag j i h
      rw [ih j (by omega)]

/-- Each unit distributed at a higher level pays for all terms at lower levels. -/
theorem potential (w : I → I → ℝ) (level : I → ℕ) (U : ℝ) (unit : 1 ≤ U)
    (dag : ∀ j i, w j i ≠ 0 → level i < level j)
    (bound : ∀ j, ∑ i, |w j i| ≤ U) (j : I) :
    ∑ i, |w j i| * U ^ level i ≤
      (if level j = 0 then 0 else U ^ level j) := by
  have hu : 0 ≤ U := by linarith
  split
  · next h =>
      have hz (i : I) : w j i = 0 := by
        by_contra hn
        have := dag j i hn
        omega
      simp [hz]
  · next h =>
      calc
        _ ≤ ∑ i, |w j i| * U ^ (level j - 1) := by
          refine sum_le_sum fun i _ => ?_
          by_cases z : w j i = 0
          · simp [z]
          · have := dag j i z
            exact mul_le_mul_of_nonneg_left (pow_le_pow_right₀ unit (by omega)) (abs_nonneg _)
        _ ≤ U * U ^ (level j - 1) := by
          rw [← sum_mul]
          exact mul_le_mul_of_nonneg_right (bound j) (by positivity)
        _ = _ := by
          rw [← pow_succ', Nat.sub_add_cancel (by omega)]

variable [DecidableEq I]

/-- The path sum is the fixed point of the backward recursion.
    Its total mass on the inputs is at most one, also for a primary output. -/
theorem allocate (w : I → I → ℝ) (level : I → ℕ) (d : ℕ) (o : I) (U ε : ℝ)
    (unit : 1 ≤ U) (eps : 0 ≤ ε) (cap : ε * U ^ d ≤ 1)
    (depth : ∀ i, level i ≤ d)
    (dag : ∀ j i, w j i ≠ 0 → level i < level j)
    (bound : ∀ j, ∑ i, |w j i| ≤ U) :
    ∃ q : I → ℝ, (∀ i, 0 ≤ q i) ∧
      (∀ i, q i = (if i = o then ε else 0) + ∑ j, |w j i| * q j) ∧
      (∑ i, if level i = 0 then q i else 0) ≤ 1 := by
  let seed : I → ℝ := fun i => if i = o then ε else 0
  let q := step w seed (d+1)
  have pos (n : ℕ) (i : I) : 0 ≤ step w seed n i := by
    induction n generalizing i with
    | zero => exact le_rfl
    | succ n ih =>
      rw [step]
      exact add_nonneg (by unfold seed; split <;> first | exact eps | exact le_rfl)
        (sum_nonneg fun j _ => mul_nonneg (abs_nonneg _) (ih j))
  have fix (i : I) : q i = seed i + ∑ j, |w j i| * q j := by
    have h := stable w seed level d depth dag (d+1) i (by omega)
    rw [step] at h
    exact h.symm
  refine ⟨q, pos (d+1), fix, ?_⟩
  let P := fun i => if level i = 0 then (0 : ℝ) else U ^ level i
  have flow : (∑ i, q i * U ^ level i) ≤ 1 + ∑ j, q j * P j := by
    calc
      _ = (∑ i, seed i * U ^ level i) +
          ∑ j, q j * ∑ i, |w j i| * U ^ level i := by
        conv_lhs =>
          arg 2
          ext i
          rw [fix i, add_mul, sum_mul]
        rw [sum_add_distrib]
        congr 1
        rw [sum_comm]
        refine sum_congr rfl fun j _ => ?_
        rw [mul_sum]
        exact sum_congr rfl fun i _ => by ring
      _ ≤ _ := by
        apply add_le_add
        · simp only [seed, ite_mul, zero_mul, sum_ite_eq', mem_univ, if_true]
          exact (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ unit (depth o)) eps).trans cap
        · exact sum_le_sum fun j _ => mul_le_mul_of_nonneg_left
            (potential w level U unit dag bound j) (pos (d+1) j)
  apply le_of_eq_of_le _ (sub_le_iff_le_add.mpr flow)
  rw [← sum_sub_distrib]
  refine sum_congr rfl fun i _ => ?_
  by_cases hi : level i = 0 <;> simp [P, hi]

#print axioms stable
#print axioms potential
#print axioms allocate
end
end ShiftCheck
