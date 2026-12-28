import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.NormNum

/- Isolating a data length by a congruence. The mixed budget is expressed
   after removing the common table frame and the extra input bit. -/
namespace PointResidue
open Finset

theorem separation (j r M : ℕ) (heq : j % M = r % M) (hlt : j < r) :
    j + M ≤ r := by
  have d := Nat.mod_add_div j M
  have e := Nat.mod_add_div r M
  have h : j / M < r / M := by
    by_contra! h
    have h' := Nat.mul_le_mul_left M h
    omega
  have g := Nat.mul_le_mul_left M h
  rw [Nat.mul_succ] at g
  omega

theorem survives (j r f : ℕ) (heq : j % (f+1) = r % (f+1))
    (h : 2*j ≤ 2*r+f) : j = r ∨ j+(f+1) ≤ r := by
  rcases lt_trichotomy j r with lo|eq|hi
  · exact Or.inr (separation _ _ _ heq lo)
  · exact Or.inl eq
  · have := separation _ _ _ heq.symm hi
    omega

def part (A : ℕ → ℕ) (r M : ℕ) : ℕ :=
  ∑ j ∈ range (r+1), if j % M = r % M then A j else 0

-- Exact subtraction uses the whole modulus.
theorem shift (A : ℕ → ℕ) (s M : ℕ) (hm : 0 < M) :
    part A (s+M) M = part A s M + A (s+M) := by
  unfold part
  rw [sum_range_succ, if_pos rfl, Nat.add_mod_right]
  have split : s+M = s+1+(M-1) := by omega
  conv_lhs =>
    lhs
    arg 1
    arg 1
    rw [split]
  rw [sum_range_add]
  have zero : (∑ j ∈ range (M-1),
      if (s+1+j) % M = s % M then A (s+1+j) else 0) = 0 := by
    apply sum_eq_zero
    intro j hj
    rw [if_neg]
    intro eq
    have := separation s (s+1+j) M eq.symm (by omega)
    have := mem_range.mp hj
    omega
  rw [zero, add_zero]

theorem population (A : ℕ → ℕ) (cap : ∀ j, A j ≤ 2^j) (s M : ℕ) :
    part A s M < 2^(s+1) := by
  have bound (n : ℕ) : (∑ j ∈ range n, (2:ℕ)^j) < 2^n := by
    induction n with
    | zero => simp
    | succ n ih => rw [sum_range_succ, pow_succ]; omega
  refine lt_of_le_of_lt (sum_le_sum ?_) (bound (s+1))
  intro j _
  split
  · exact cap j
  · exact Nat.zero_le _

theorem alias_bound (A : ℕ → ℕ) (cap : ∀ j, A j ≤ 2^j) (s f : ℕ) :
    (part A (s+(f+1)) (f+1) - A (s+(f+1))) * 2^f < 2^(s+(f+1)) := by
  rw [shift _ _ _ (by omega), Nat.add_sub_cancel, show s+(f+1) = s+1+f by omega,
    pow_add]
  exact Nat.mul_lt_mul_of_pos_right (population A cap s (f+1)) (by simp)

theorem root_bracket :
    (1-(53/100:ℚ))^2 < (53/100:ℚ)^3*(1+53/100) ∧
    (53/100:ℚ)^9 * 2^8 < 1 := by norm_num

-- Price of the endpoint windows, in eighths of a bit.
theorem price (K u : ℕ) (hk : 8*K < 9*u + 8) :
    24*K + 4*u + 8*u + u ≤ 40*u + 24 := by omega

#print axioms survives
#print axioms shift
#print axioms alias_bound
#print axioms root_bracket
#print axioms price
end PointResidue
