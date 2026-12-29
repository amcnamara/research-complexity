import Mathlib.Combinatorics.Nullstellensatz
import Mathlib.Data.Real.Basic
import Mathlib.RingTheory.Polynomial.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! A visible pair of input slots remains a nonzero polynomial despite all
affine terms from the register and biases. Use a symmetric matrix, putting
minus the single coefficient on the diagonal and minus the unordered pair
coefficient at each of the two off-diagonal entries. -/

namespace DepthReview

open MvPolynomial Finset

variable {I : Type*} [Fintype I]

noncomputable def wall (c : ℝ) (l : I → ℝ) (M : I → I → ℝ) : MvPolynomial I ℝ :=
  C c + (∑ i, C (l i) * X i) + ∑ i, X i * ∑ j, C (M i j) * X j

theorem degree (c : ℝ) (l : I → ℝ) (M : I → I → ℝ) :
    (wall c l M).totalDegree ≤ 2 := by
  unfold wall
  refine (totalDegree_add _ _).trans (max_le ?_ ?_)
  · refine (totalDegree_add _ _).trans (max_le ?_ (totalDegree_finsetSum_le fun i _ => ?_))
    · simp
    · exact (totalDegree_mul _ _).trans (by simp)
  · refine totalDegree_finsetSum_le fun i _ => (totalDegree_mul _ _).trans ?_
    rw [totalDegree_X]
    have h : (∑ j, C (M i j) * X j).totalDegree ≤ 1 :=
      totalDegree_finsetSum_le fun j _ => (totalDegree_mul _ _).trans (by simp)
    exact Nat.add_le_add_left h 1

/-- The second difference sees precisely the two mixed quadratic terms. -/
theorem polar (c : ℝ) (l : I → ℝ) (M : I → I → ℝ) (u v : I → ℝ) :
    eval (u + v) (wall c l M) - eval u (wall c l M) - eval v (wall c l M) +
      eval 0 (wall c l M) =
        (∑ i, u i * ∑ j, M i j * v j) + (∑ i, v i * ∑ j, M i j * u j) := by
  simp only [wall, map_add, map_mul, map_sum, eval_X, eval_C, Pi.add_apply, Pi.zero_apply,
    mul_zero, sum_const_zero, add_mul, mul_add, sum_add_distrib]
  ring

theorem visible (c : ℝ) (l : I → ℝ) (M : I → I → ℝ) (sym : ∀ i j, M i j = M j i)
    (nz : ∃ i j, M i j ≠ 0) : wall c l M ≠ 0 := by
  classical
  obtain ⟨i, j, h⟩ := nz
  intro he
  have p := polar c l M (fun x => if x = i then 1 else 0)
    (fun x => if x = j then 1 else 0)
  simp [he, mul_ite, ite_mul] at p
  apply h
  linarith only [p, sym i j]

/-- A single vector of integer weights avoids all the visible comparisons.
    The conclusion actually bounds their sum, the register requirement. -/
theorem avoid {J : Type*} (S : Finset J) (B : ℕ) (budget : S.card ≤ B)
    (c : J → ℝ) (l : J → I → ℝ) (M : J → I → I → ℝ)
    (sym : ∀ t ∈ S, ∀ i j, M t i j = M t j i)
    (nz : ∀ t ∈ S, ∃ i j, M t i j ≠ 0) :
    ∃ w : I → ℕ, (∀ i, w i ≤ 2 * B) ∧ (∑ i, w i) ≤ 2 * B * Fintype.card I ∧
      ∀ t ∈ S, eval (fun i => (w i : ℝ)) (wall (c t) (l t) (M t)) ≠ 0 := by
  classical
  let G := (range (2 * B + 1)).image (fun n : ℕ => (n : ℝ))
  have card : G.card = 2 * B + 1 := by
    unfold G
    rw [card_image_of_injective _ Nat.cast_injective, card_range]
  let P := ∏ t ∈ S, wall (c t) (l t) (M t)
  have nonzero : P ≠ 0 :=
    prod_ne_zero_iff.mpr fun t ht => visible _ _ _ (sym t ht) (nz t ht)
  have small : P.totalDegree ≤ 2 * B := by
    refine (totalDegree_finset_prod _ _).trans
      ((sum_le_sum (fun t (_ : t ∈ S) => degree (c t) (l t) (M t))).trans ?_)
    simpa [Nat.mul_comm] using Nat.mul_le_mul_left 2 budget
  have fit (i : I) : P.degreeOf i < G.card := by
    rw [card]
    exact Nat.lt_succ_of_le ((degreeOf_le_totalDegree _ _).trans small)
  refine Classical.byContradiction fun miss => ?_
  apply nonzero
  apply eq_zero_of_eval_zero_at_prod_finset P (fun _ => G) fit
  intro x hx
  have mem (i : I) : ∃ n : ℕ, n ≤ 2 * B ∧ (n : ℝ) = x i := by
    obtain ⟨n, hn, e⟩ := mem_image.mp (hx i)
    exact ⟨n, Nat.le_of_lt_succ (mem_range.mp hn), e⟩
  choose w hw he using mem
  by_contra h
  refine miss ⟨w, hw, ?_, ?_⟩
  · have s := sum_le_sum (s := univ) (fun i _ => hw i)
    simpa [Nat.mul_comm] using s
  · rw [funext he]
    unfold P at h
    rw [map_prod] at h
    exact prod_ne_zero_iff.mp h

#print axioms degree
#print axioms polar
#print axioms visible
#print axioms avoid

end DepthReview
