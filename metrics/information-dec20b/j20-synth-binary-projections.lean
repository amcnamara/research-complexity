import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Data.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith

open Polynomial
namespace BinaryProjections

theorem nodeRange {d : ℕ} (hd : 0 < d) (i : Fin (d+1)) :
    (0:ℝ) ≤ (i.val:ℝ)/d ∧ (i.val:ℝ)/d ≤ 1 := by
  have h : (0:ℝ) < d := by exact_mod_cast hd
  refine ⟨div_nonneg (Nat.cast_nonneg _) h.le, (div_le_one h).2 ?_⟩
  exact_mod_cast Nat.le_of_lt_succ i.isLt

theorem nodes {d : ℕ} (hd : 0 < d) (p : ℝ[X]) (hp : p.natDegree ≤ d)
    (he : ∀ i : Fin (d+1), p.eval ((i.val:ℝ)/d) = 0) :
    p = 0 := by
  have h : (0:ℝ) < d := by exact_mod_cast hd
  have hi : Function.Injective (fun i : Fin (d+1) => (i.val:ℝ)/d) := by
    intro i j e
    apply Fin.ext
    have h' : (i.val:ℝ) = j.val := (div_left_inj' h.ne').mp e
    exact_mod_cast h'
  apply eq_zero_of_natDegree_lt_card_of_eval_eq_zero p hi he
  rw [Fintype.card_fin]
  exact Nat.lt_succ_of_le hp

theorem count (d : ℕ) (hd : 2 ≤ d) :
    4 + 6 * (d - 1) = 6 * d - 2 := by omega

#print axioms nodeRange
#print axioms nodes
#print axioms count
end BinaryProjections
