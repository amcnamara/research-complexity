import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Continuation of the first and second moments. The long rows in this
argument are formal subsets. No existence of graphs on long rows is assumed. -/
open Polynomial
namespace GridContinuation

theorem shortZeros {r d : ℕ} (hr : 2*d < r) (p : ℝ[X])
    (deg : p.natDegree ≤ 2*d)
    (zero : ∀ i : Fin r, p.eval ((i.val : ℝ)+1) = 0) : p = 0 := by
  refine eq_zero_of_natDegree_lt_card_of_eval_eq_zero p
    (f := fun i : Fin r => (i.val : ℝ)+1) ?_ zero ?_
  · intro i j hij
    apply Fin.ext
    exact_mod_cast add_right_cancel (show (i.val : ℝ)+1 = (j.val : ℝ)+1 from hij)
  · rw [Fintype.card_fin]
    exact lt_of_le_of_lt deg hr

theorem longGrid {r d : ℕ} (hr : 2*d < r) (blue red sqred : ℝ[X])
    (db : blue.natDegree ≤ d) (dr : red.natDegree ≤ d) (ds : sqred.natDegree ≤ 2*d)
    (pure : ∀ i : Fin r, blue.eval ((i.val : ℝ)+1) = 0)
    (bits : ∀ i : Fin r, sqred.eval ((i.val : ℝ)+1) = red.eval ((i.val : ℝ)+1))
    (atZero : red.eval 0 = blue.eval 0) (atOne : red.eval 1 = 1)
    (variance : ∀ k : ℕ, 1 ≤ k → k ≤ r*r → red.eval (k:ℝ)^2 ≤ sqred.eval (k:ℝ)) :
    ∃ q : ℝ[X], q.natDegree ≤ d ∧ q.eval 0 = 0 ∧ q.eval 1 = 1 ∧
      ∀ k : ℕ, k ≤ r*r → 0 ≤ q.eval (k:ℝ) ∧ q.eval (k:ℝ) ≤ 1 := by
  have hb := shortZeros hr blue (by omega) pure
  have hs : sqred = red := by
    apply sub_eq_zero.mp
    apply shortZeros hr
    · exact natDegree_sub_le _ _ |>.trans (max_le ds (by omega))
    · intro i
      rw [eval_sub, bits i, sub_self]
  have h0 : red.eval 0 = 0 := by rw [atZero, hb, eval_zero]
  refine ⟨red, dr, h0, atOne, ?_⟩
  intro k hk
  by_cases hz : k = 0
  · simp [hz, h0]
  have hv := variance k (by omega) hk
  rw [hs] at hv
  exact ⟨(sq_nonneg _).trans hv, by nlinarith [sq_nonneg (red.eval (k:ℝ)-1)]⟩

-- The scalar part of the standard rescaled Markov proof.
theorem gridContradiction {r d : ℕ} {D L : ℝ} (hr : 2*d < r)
    (jump : 2 ≤ D) (nearest : L ≤ 1 + D/2)
    (markov : (r:ℝ)^2 * D ≤ 2*(d:ℝ)^2*L) : False := by
  have h : 2*(d:ℝ) < (r:ℝ) := by exact_mod_cast hr
  have hn : 0 ≤ (d:ℝ) := by positivity
  have h1 : 2*(d:ℝ)^2 < (r:ℝ)^2 := by nlinarith
  have h2 := mul_lt_mul_of_pos_right h1 (show 0 < D by linarith)
  have h3 := mul_le_mul_of_nonneg_left (show L ≤ D by linarith)
    (show 0 ≤ 2*(d:ℝ)^2 by positivity)
  linarith

#print axioms longGrid
#print axioms gridContradiction
end GridContinuation
