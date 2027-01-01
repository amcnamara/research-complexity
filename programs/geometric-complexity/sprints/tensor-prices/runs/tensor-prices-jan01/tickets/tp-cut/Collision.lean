import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Tactic.Ring

namespace Collision
open Finset

variable {I H : Type} [Fintype I] [Fintype H] [Nonempty H]

-- R t i j is the contribution of term t. The proof uses just its
-- two-by-two minor identities and the upper bound off the diagonal.
theorem pair (R : H → I → I → ℝ) (d : ℝ)
    (few : Fintype.card H < Fintype.card I)
    (nn : ∀ t i j, 0 ≤ R t i j)
    (minor : ∀ t i j, R t i i * R t j j = R t i j * R t j i)
    (off : ∀ i j, i ≠ j → ∑ t, R t i j ≤ d) :
    ∃ i j, i ≠ j ∧ (∑ t, R t i i) * (∑ t, R t j j) ≤
      ((Fintype.card H : ℝ) * d)^2 := by
  classical
  have big (i : I) : ∃ t, (∑ k, R k i i) ≤ (Fintype.card H : ℝ) * R t i i := by
    obtain ⟨t, _, h⟩ := exists_max_image univ (fun k => R k i i) univ_nonempty
    refine ⟨t, ?_⟩
    simpa using sum_le_sum (s := univ) (fun k hk => h k hk)
  choose f hf using big
  obtain ⟨i, j, ne, same⟩ := Fintype.exists_ne_map_eq_of_card_lt f few
  refine ⟨i, j, ne, ?_⟩
  have a : R (f i) i j ≤ d :=
    (single_le_sum (f := fun k => R k i j) (fun k _ => nn k i j)
      (mem_univ (f i))).trans (off i j ne)
  have b : R (f i) j i ≤ d :=
    (single_le_sum (f := fun k => R k j i) (fun k _ => nn k j i)
      (mem_univ (f i))).trans (off j i ne.symm)
  have hj := hf j
  rw [← same] at hj
  have hn : 0 ≤ (Fintype.card H : ℝ) := Nat.cast_nonneg _
  calc
    _ ≤ _ := mul_le_mul (hf i) hj (sum_nonneg fun k _ => nn k j j)
      (mul_nonneg hn (nn _ _ _))
    _ = (Fintype.card H : ℝ)^2 * (R (f i) i i * R (f i) j j) := by ring
    _ ≤ (Fintype.card H : ℝ)^2 * (d*d) := by
      rw [minor]
      exact mul_le_mul_of_nonneg_left
        (mul_le_mul a b (nn _ _ _) ((nn _ _ _).trans a)) (sq_nonneg _)
    _ = _ := by ring

#print axioms pair
end Collision
