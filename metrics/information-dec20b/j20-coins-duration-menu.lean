import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace DurationMenu

/-- Visit probabilities are evaluated under a single reference distribution.
    The sum is bounded by the expected number of visited bands. -/
theorem rareBand (K : ℕ) (hK : 0 < K)
    (p : Fin (6*K) → ℝ) (budget : (∑ i, p i) ≤ K) :
    ∃ i, p i ≤ 1/6 := by
  by_contra! h
  have hp : (0:ℝ) < K := by exact_mod_cast hK
  have hpos : 0 < 6*K := by omega
  haveI : Nonempty (Fin (6*K)) := ⟨⟨0, hpos⟩⟩
  have he : (∑ _i : Fin (6*K), (1:ℝ)/6) < ∑ i, p i :=
    Finset.sum_lt_sum_of_nonempty Finset.univ_nonempty (fun i _ => h i)
  rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
      Nat.cast_mul, Nat.cast_ofNat] at he
  linarith

/-- If both disjoint accuracy balls have success 2/3 the reference success
    cannot be coupled to the alternative within the permitted mismatch. -/
theorem impossible (p e a b : ℝ) (visit : p ≤ 1/6) (tiny : e < 1/6)
    (reference : 2/3 ≤ a) (alternative : 2/3 ≤ b)
    (coupling : a+b ≤ 1+p+e) : False := by
  linarith

#print axioms rareBand
#print axioms impossible
end DurationMenu
