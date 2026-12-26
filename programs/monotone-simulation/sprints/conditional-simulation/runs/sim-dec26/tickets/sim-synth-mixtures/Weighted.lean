import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith

namespace Weighted
open Finset

/-- The mask and the revealed positions are fixed. Averaging the vertex
    sample first gives a predictable coefficient for every live edge. -/
theorem swap {S E : Type} [Fintype S] [Fintype E]
    (a : S → E → ℝ) (u : E → ℝ) :
    (∑ s, ∑ e, a s e * u e) = ∑ e, (∑ s, a s e) * u e := by
  rw [sum_comm]
  simp only [sum_mul]

theorem incidence {S : Type} [Fintype S] (hit good : S → ℝ)
    (hp : ∀ s, 0 ≤ hit s) (hg : ∀ s, 0 ≤ good s ∧ good s ≤ 1) :
    0 ≤ (∑ s, hit s * good s) ∧ (∑ s, hit s * good s) ≤ ∑ s, hit s := by
  constructor
  · exact sum_nonneg fun s _ => mul_nonneg (hp s) (hg s).1
  · exact sum_le_sum fun s _ => mul_le_of_le_one_right (hp s) (hg s).2

/-- A node carries its predictable coefficient. The next query and
    its coefficient may differ in the two subtrees. -/
inductive Tree
  | leaf
  | ask : ℝ → Tree → Tree → Tree

def second (p x : ℝ) : Tree → ℝ
  | .leaf => x^2
  | .ask c l r => (1-p)*second p (x-c*p) l + p*second p (x+c*(1-p)) r

def squares (p : ℝ) : Tree → ℝ
  | .leaf => 0
  | .ask c l r => c^2+(1-p)*squares p l+p*squares p r

def bound (b : ℝ) : Tree → Prop
  | .leaf => True
  | .ask c l r => c^2 ≤ b^2 ∧ bound b l ∧ bound b r

def count (p : ℝ) : Tree → ℝ
  | .leaf => 0
  | .ask _ l r => 1+(1-p)*count p l+p*count p r

theorem variance (p x : ℝ) (t : Tree) :
    second p x t = x^2+p*(1-p)*squares p t := by
  induction t generalizing x with
  | leaf => simp [second, squares]
  | ask c l r il ir =>
    rw [second, squares, il, ir]
    linarith only

theorem charge (p b : ℝ) (lo : 0 ≤ p) (hi : p ≤ 1) (t : Tree)
    (ok : bound b t) : squares p t ≤ b^2 * count p t := by
  induction t with
  | leaf => simp [squares, count]
  | ask c l r il ir =>
    rw [bound] at ok
    rw [squares, count]
    have h := mul_le_mul_of_nonneg_left (il ok.2.1) (sub_nonneg.mpr hi)
    have g := mul_le_mul_of_nonneg_left (ir ok.2.2) lo
    linarith only [h, g, ok.1]

/-- The decision to query an edge and its coefficient must be unchanged
    between the two settings of that edge. -/
theorem bit (p c low high : ℝ) :
    (1-p)*c*(-p)*low+p*c*(1-p)*high = p*(1-p)*c*(high-low) := by
  linarith only

#print axioms swap
#print axioms incidence
#print axioms variance
#print axioms charge
#print axioms bit
end Weighted
