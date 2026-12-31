import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Finite accounting for the sparse-law test. -/
namespace SmallSets

variable {B C J V : Type} [Fintype B] [Fintype C] [Fintype V]

/-- Once the coloring separates the support, each color has at most one
possible symbol per coordinate. Conservation and the equal-mass identities
force the entire vector of readings to be a nonnegative combination. -/
theorem marginal [DecidableEq V]
    (j₀ : J) (value : V → ℝ) (symbol : C → J → V)
    (x : B → C → J → V → ℝ) (hx : ∀ b c j v, 0 ≤ x b c j v)
    (total : C → ℝ)
    (ht : ∀ c j v, ∑ b, x b c j v = if v = symbol c j then total c else 0)
    (same : ∀ b c j, ∑ v, x b c j v = ∑ v, x b c j₀ v) :
    ∃ m : B → C → ℝ, (∀ b c, 0 ≤ m b c) ∧ (∀ c, ∑ b, m b c = total c) ∧
      ∀ b j, (∑ c, ∑ v, x b c j v * value v) =
        ∑ c, m b c * value (symbol c j) := by
  have off : ∀ b c j v, v ≠ symbol c j → x b c j v = 0 := by
    intro b c j v hv
    have h := Finset.single_le_sum (f := fun a => x a c j v)
      (fun a _ => hx a c j v) (Finset.mem_univ b)
    rw [ht, if_neg hv] at h
    exact le_antisymm h (hx b c j v)
  refine ⟨fun b c => ∑ v, x b c j₀ v, ?_, ?_, ?_⟩
  · exact fun b c => Finset.sum_nonneg (fun v _ => hx b c j₀ v)
  · intro c
    rw [Finset.sum_comm]
    simp_rw [ht]
    simp
  · intro b j
    refine Finset.sum_congr rfl (fun c _ => ?_)
    dsimp only
    rw [← same b c j, Finset.sum_mul]
    refine Finset.sum_congr rfl (fun v _ => ?_)
    by_cases hv : v = symbol c j
    · rw [hv]
    · rw [off b c j v hv, zero_mul, zero_mul]

/-- An absolute-value shift supplies a common offset. -/
theorem shift (v w a M : ℝ) (h : |a| ≤ M) :
    0 ≤ a * (v - w) + M * |v - w| := by
  have b := mul_le_mul_of_nonneg_right h (abs_nonneg (v - w))
  rw [← abs_mul] at b
  exact neg_le_iff_add_nonneg'.mp ((neg_le_abs _).trans b)

variable [Fintype J]

/-- Sum the shifted coefficients and check that no shift is paid on the
representative row. The baseline term at the representative is separate. -/
theorem rowSum (u v a : J → ℝ) (M : ℝ) :
    (∑ j, a j * u j) + (∑ j, (a j * (v j - u j) + M * |v j - u j|)) =
      (∑ j, a j * v j) + M * ∑ j, |v j - u j| := by
  rw [Finset.sum_add_distrib, Finset.mul_sum]
  simp_rw [mul_sub, Finset.sum_sub_distrib]
  ring

theorem zeroAtReference (v : J → ℝ) (M : ℝ) :
    M * (∑ j, |v j - v j|) = 0 := by simp

#print axioms marginal
#print axioms shift
#print axioms rowSum
#print axioms zeroAtReference

end SmallSets
