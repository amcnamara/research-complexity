import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.NormNum

/- Extends SharedWindow.tokens from the WINDOW pin. Only multiples of
   the bin weight are queried. The previous cap is not used here. -/
namespace DegreeEdge
open Finset

def tokens (w t r : ℕ) (child : ℕ → Bool) : ℕ :=
  (range (t+1)).sup fun j =>
    if w*j ≤ t ∧ j ≤ r ∧ child (t-w*j) then w*(j+1) else 0

theorem high (w t r : ℕ) (hw : 0 < w) (child : ℕ → Bool)
    (le : w*r ≤ t) (hit : child (t-w*r)) :
    w*r + w ≤ tokens w t r child := by
  have hr : r ≤ t := le_trans (Nat.le_mul_of_pos_left r hw) le
  have mem : r ∈ range (t+1) := mem_range.mpr (by omega)
  unfold tokens
  apply le_trans _ (le_sup (f := fun j =>
    if w*j ≤ t ∧ j ≤ r ∧ child (t-w*j) then w*(j+1) else 0) mem)
  simp [le, hit, Nat.mul_add]

theorem low (w t r : ℕ) (child : ℕ → Bool)
    (miss : w*r ≤ t → child (t-w*r) = false) :
    tokens w t r child ≤ w*r := by
  unfold tokens
  apply Finset.sup_le
  intro j _
  split
  · rename_i ok
    obtain ⟨hj, hr, yes⟩ := ok
    have neq : j ≠ r := by
      intro h
      subst j
      rw [miss hj] at yes
      contradiction
    exact Nat.mul_le_mul_left _ (by omega)
  · exact Nat.zero_le _

theorem reject {n : ℕ} (w score pay : Fin n → ℕ) (t : ℕ)
    (budget : 8 < ∑ i, w i)
    (surplus : ∑ i, score i ≤ t + 8)
    (localBound : ∀ i, pay i ≤ score i) :
    ¬t + ∑ i, w i ≤ ∑ i, pay i := by
  have h : ∑ i, pay i ≤ ∑ i, score i :=
    Finset.sum_le_sum (fun i _ => localBound i)
  omega

theorem heavy_count (h l : ℕ) (cap : 2*h+l ≤ 8) (mixed : 0 < h) :
    h+l ≤ 7 := by omega

theorem route (key keep swap : Bool) :
    ((key && swap) || (!key && keep)) = if key then swap else keep := by
  cases key <;> simp

theorem scanStep (same left seen : Bool) :
    (left || (same && seen)) = true ↔
      left = true ∨ same = true ∧ seen = true := by simp

end DegreeEdge

#print axioms DegreeEdge.high
#print axioms DegreeEdge.low
#print axioms DegreeEdge.reject
#print axioms DegreeEdge.heavy_count
#print axioms DegreeEdge.route
#print axioms DegreeEdge.scanStep
