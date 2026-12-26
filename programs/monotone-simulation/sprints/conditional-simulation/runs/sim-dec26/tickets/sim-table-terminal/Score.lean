import Mathlib.Data.Finset.Card
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace TerminalScore
open Finset

/-- Integer arithmetic in one row of the recursive detecting matrix.
    The last measurement c is the weight of the second block. -/
theorem recover (x y z c u v : ℕ) (bit : z ≤ 1) (hy : y ≤ c)
    (hu : u = x + y + z) (hv : v = x + (c - y)) :
    (u + v - c) % 2 = z ∧ (u + v - c) / 2 = x ∧
    u - (u + v - c) / 2 - ((u + v - c) % 2) = y := by
  omega

/-- The two rails for a query at its exact subtotal. -/
theorem signs (inside outside total h : ℕ) (exactTotal : inside + outside = total) :
    (outside + h ≥ total + 1 ↔ ¬ inside ≥ h) := by
  omega

/-- One positive bit at each threshold i with some passing subtotal t ≥ i.
    The guard t ≤ n uses the actual subtotal n. -/
noncomputable def score (n : ℕ) (test : ℕ → Prop) : ℕ := by
  classical
  exact ((range (n+1)).filter (fun i => ∃ t, i ≤ t ∧ t ≤ n ∧ test t)).card

theorem full (n : ℕ) (test : ℕ → Prop) (h : test n) :
    score n test = n + 1 := by
  classical
  unfold score
  rw [filter_true_of_mem (fun i hi => ⟨n, Nat.le_of_lt_succ (mem_range.mp hi), le_rfl, h⟩)]
  exact card_range _

theorem lost (n : ℕ) (test : ℕ → Prop) (h : ¬ test n) :
    score n test ≤ n := by
  classical
  unfold score
  apply le_trans _ (card_range n).le
  apply card_le_card
  intro i hi
  obtain ⟨t, le, bound, good⟩ := (mem_filter.mp hi).2
  have ne : t ≠ n := fun e => h (e ▸ good)
  exact mem_range.mpr (by omega)

/-- The tests are constrained only at the true subtotal of their own
    neighborhood. At other guesses they may take completely arbitrary values. -/
theorem decode {I : Type} (S : Finset I) (n : I → ℕ) (test : I → ℕ → Prop)
    (bit : Prop) (rest a g : ℕ)
    (many : S.card = g + 1)
    (lo : a ≤ rest + ∑ j ∈ S, n j)
    (hi : rest + ∑ j ∈ S, n j ≤ a + g)
    (honest : ∀ j ∈ S, test j (n j) ↔ bit) :
    (rest + ∑ j ∈ S, score (n j) (test j) ≥ a + g + 1) ↔ bit := by
  constructor
  · intro good
    by_contra no
    have h : ∑ j ∈ S, score (n j) (test j) ≤ ∑ j ∈ S, n j :=
      sum_le_sum (fun j hj => lost _ _ (fun h => no ((honest j hj).mp h)))
    omega
  · intro yes
    have eq : ∑ j ∈ S, score (n j) (test j) = ∑ j ∈ S, (n j + 1) :=
      sum_congr rfl (fun j hj => full _ _ ((honest j hj).mpr yes))
    rw [eq, sum_add_distrib, sum_const, many, Nat.nsmul_eq_mul, Nat.mul_one]
    omega

#print axioms recover
#print axioms signs
#print axioms full
#print axioms lost
#print axioms decode

end TerminalScore
