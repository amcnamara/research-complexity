import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

namespace TruthCover
open Finset

/-- A tree carries its uniform mass and a bound on targeted sample mass.
    A branch with no targeted hits may use zero-mass children. -/
inductive Tree (w : ℕ) (a bias : ℝ) : ℕ → ℝ → ℝ → Prop
  | leaf {m p : ℝ} (estimate : p ≤ m + bias) : Tree w a bias 0 m p
  | split {l : ℕ} {m p : ℝ} (f g : Fin w → ℝ)
      (mass : ∑ i, f i ≤ m * a)
      (cover : p ≤ ∑ i, g i)
      (sub : ∀ i, Tree w a bias l (f i) (g i)) :
      Tree w a bias (l+1) m p

theorem decay {w l : ℕ} {a bias m p : ℝ} (ha : 0 ≤ a)
    (tree : Tree w a bias l m p) :
    p ≤ m * a^l + (w : ℝ)^l * bias := by
  induction tree with
  | leaf e => simpa
  | @split l m p f g mass cover sub ih =>
    have h : (∑ i, g i) ≤ (∑ i, f i) * a^l + (w : ℝ) * ((w : ℝ)^l * bias) := by
      simpa [sum_add_distrib, ← sum_mul] using sum_le_sum (s := univ) (fun i _ => ih i)
    have h' := mul_le_mul_of_nonneg_right mass (pow_nonneg ha l)
    rw [pow_succ, pow_succ]
    linarith only [cover, h, h']

theorem quarter {M w l : ℕ} {a bias total : ℝ}
    (ha : 0 ≤ a) (p : Fin M → ℝ) (cover : total ≤ ∑ i, p i)
    (trees : ∀ i, Tree w a bias l 1 (p i))
    (small : (M : ℝ)*a^l ≤ 1/8)
    (sample : (M : ℝ)*(w : ℝ)^l*bias ≤ 1/8) :
    total ≤ 1/4 := by
  have h : (∑ i, p i) ≤ (M : ℝ)*(a^l+(w : ℝ)^l*bias) := by
    simpa using sum_le_sum (s := univ) (fun i _ => decay ha (trees i))
  linarith only [h, cover, small, sample]

end TruthCover
#print axioms TruthCover.decay
#print axioms TruthCover.quarter
