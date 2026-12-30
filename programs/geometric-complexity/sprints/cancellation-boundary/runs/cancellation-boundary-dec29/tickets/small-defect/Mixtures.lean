import Mathlib.Data.Real.Archimedean
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace FiniteMixtures

/-- Rounding a probability vector up after reserving d counts.
    The unused counts can go to any element of this nonempty set. -/
theorem roundBudget {ι : Type} (s : Finset ι) (ne : s.Nonempty)
    (d P : ℕ) (hd : s.card ≤ d+1) (hp : d < P)
    (w : ι → ℝ) (hn : ∀ i ∈ s, 0 ≤ w i) (hs : ∑ i ∈ s, w i = 1) :
    ∃ v : ι → ℕ, (∑ i ∈ s, v i) ≤ P ∧
       ∀ i ∈ s, ((P:ℝ)-d)*w i ≤ (v i:ℝ) := by
  let v := fun i => ⌈((P:ℝ)-d)*w i⌉₊
  refine ⟨v, ?_, fun i _ => Nat.le_ceil _⟩
  have pos : (d:ℝ) < P := by exact_mod_cast hp
  have lt : (∑ i ∈ s, (v i : ℝ)) < ∑ i ∈ s, (((P:ℝ)-d)*w i + 1) := by
    apply Finset.sum_lt_sum_of_nonempty ne
    intro i hi
    exact Nat.ceil_lt_add_one (mul_nonneg (sub_nonneg.mpr pos.le) (hn i hi))
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, hs, Finset.sum_const, nsmul_eq_mul] at lt
  have card : (s.card:ℝ) ≤ d+1 := by exact_mod_cast hd
  have result : (∑ i ∈ s, (v i:ℝ)) < P+1 := by linarith
  have final : (∑ i ∈ s, v i) < P+1 := by exact_mod_cast result
  exact Nat.le_of_lt_succ final

/-- The lower payoff against each point is inherited with the same factor. -/
theorem dominate {ι : Type} (s : Finset ι) (u v loss : ι → ℝ) (a : ℝ)
    (bound : ∀ i ∈ s, a*u i ≤ v i) (hn : ∀ i ∈ s, 0 ≤ loss i) :
    a * (∑ i ∈ s, u i * loss i) ≤ ∑ i ∈ s, v i * loss i := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  rw [← mul_assoc]
  exact mul_le_mul_of_nonneg_right (bound i hi) (hn i hi)

/-- A correction can err on the rows and on their mean. -/
theorem transfer (A B P d D residual err : ℝ)
    (hl : (P-d) * residual ≤ A) (hh : B ≤ P*D)
    (he : A - B ≤ 2*err) :
    (P-d) * residual ≤ P*D + 2*err := by linarith

#print axioms roundBudget
#print axioms dominate
#print axioms transfer

end FiniteMixtures
