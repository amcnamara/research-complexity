import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Absolute errors in restrictions. A larger observation can be projected
to an improved witness without dividing by the mass of any atom. -/
namespace BalanceBits

/-- Either a witness is already small, or charge it to a witness of
strictly smaller rank. There is no assumption on the number of witnesses. -/
theorem charge {α : Type} (rank : α → ℕ) (mass : α → ℝ) (K e : ℝ)
    (one : 1 ≤ K) (pos : 0 ≤ e)
    (step : ∀ x, mass x ≤ K*e ∨
      ∃ y, rank y < rank x ∧ mass x ≤ K*(e+mass y)) :
    ∀ h x, rank x ≤ h → mass x ≤ (2*K)^(h+1)*e := by
  have big : 1 ≤ 2*K := by linarith
  have simple (h : ℕ) : K*e ≤ (2*K)^(h+1)*e := by
    apply mul_le_mul_of_nonneg_right _ pos
    rw [pow_succ]
    exact (show K ≤ 2*K by linarith).trans
      (le_mul_of_one_le_left (by linarith) (one_le_pow₀ big))
  intro h
  induction h with
  | zero =>
    intro x hx
    rcases step x with u | ⟨y, hy, _⟩
    · exact u.trans (simple 0)
    · omega
  | succ h ih =>
    intro x hx
    rcases step x with u | ⟨y, hy, u⟩
    · exact u.trans (simple _)
    · have v : e ≤ (2*K)^(h+1)*e := le_mul_of_one_le_left pos (one_le_pow₀ big)
      refine u.trans ?_
      calc
        _ ≤ K*((2*K)^(h+1)*e + (2*K)^(h+1)*e) :=
          mul_le_mul_of_nonneg_left (add_le_add v (ih y (by omega))) (by linarith)
        _ = _ := by rw [pow_succ (2*K) (h+1)]; ring

/-- Dropping the last retained key and adding a missing earlier key
keeps the entire requested cardinality while decreasing the maximum. -/
theorem replaceLast (S : Finset ℕ) (z u : ℕ) (last : z ∈ S)
    (bound : ∀ x ∈ S, x ≤ z) (earlier : u < z) (missing : u ∉ S) :
    (insert u (S.erase z)).card = S.card ∧ ∀ x ∈ insert u (S.erase z), x < z := by
  constructor
  · have absent : u ∉ S.erase z := fun h => missing (Finset.mem_of_mem_erase h)
    rw [Finset.card_insert_of_not_mem absent, Finset.card_erase_add_one last]
  · intro x hx
    rcases Finset.mem_insert.mp hx with rfl | ha
    · exact earlier
    · exact lt_of_le_of_ne (bound x (Finset.mem_of_mem_erase ha))
        (Finset.mem_erase.mp ha).1

/-- A unit conditional mass is only approximate after multiplying
by the mass of the conditioning. Two known distinct occurrences cost
a full copy of that mass. -/
theorem duplicate (b count err : ℝ) (two : 2*b ≤ count)
    (upper : count ≤ b+err) : b ≤ err := by linarith

/-- Losing mass on a bad subevent has a linear cost in any test of
bounded magnitude after inserting a representative. -/
theorem reindex (b count v err cap : ℝ) (hcap : 0 ≤ cap)
    (unit : |count - b| ≤ err) (feature : |v| ≤ cap) :
    |v*count - v*b| ≤ cap*err := by
  rw [← mul_sub, abs_mul]
  exact mul_le_mul feature unit (abs_nonneg _) hcap

#print axioms charge
#print axioms replaceLast
#print axioms duplicate
#print axioms reindex
end BalanceBits
