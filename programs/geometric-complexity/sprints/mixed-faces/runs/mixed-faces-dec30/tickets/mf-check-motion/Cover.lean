import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Topology.Algebra.InfiniteSum.Real

/-! Counting target masks and passing to a weighted positive-rectangle cover.
    Neither row names nor column names need be unique in the experiment. -/
namespace PrefixCheck
open Finset

variable {J : Type} [Fintype J] [DecidableEq J]

/-- Fix the words, a target position and a paying label j. The possible
    target masks agree at every live label. Replace their live bits by
    a flag just at j. The bits at the other labels recover the mask.
    dx and dy are depths without flags, with 0 for an empty fiber. -/
theorem masks (p : Finset (J → Bool)) (j : J) (live : Finset J)
    (a b : ℕ) (dx dy : J → ℕ) (ha : 0 < a) (hb : 0 < b)
    (hj : j ∈ live)
    (agree : ∀ u ∈ p, ∀ v ∈ p, ∀ k ∈ live, u k = v k)
    (lx : ∀ k, a ≤ dx k → k ∈ live) (ly : ∀ k, b ≤ dy k → k ∈ live) :
    p.card ≤ (univ.filter fun z : J → Bool =>
      z j = true ∧ ∀ k, k ≠ j →
        (if z k then dx k else 0) < a ∧ (if z k then dy k else 0) < b).card := by
  let map (u : J → Bool) (k : J) := if k ∈ live then decide (k = j) else u k
  apply card_le_card_of_injOn map
  · intro u _
    refine mem_filter.mpr ⟨mem_univ _, ?_, ?_⟩
    · simp [map, hj]
    intro k ne
    by_cases h : k ∈ live
    · simp [map, h, ne, ha, hb]
    · have x : dx k < a := lt_of_not_ge (fun h' => h (lx k h'))
      have y : dy k < b := lt_of_not_ge (fun h' => h (ly k h'))
      cases h' : map u k <;> simp [ha, hb, x, y]
  · intro u hu v hv eq
    funext k
    by_cases h : k ∈ live
    · exact agree u hu v hv k h
    · simpa only [map, if_neg h] using congrFun eq k

/-- A finite list of positive observations can carry arbitrary nonnegative
    masses and repeat a table entry. The rectangle family R can be infinite.
    Each observation receives total weight at least one. -/
theorem fractional {O R : Type} [Fintype O] (mass : O → ℝ) (w : R → ℝ)
    (hit : O → R → Prop) [∀ o r, Decidable (hit o r)]
    (hm : ∀ o, 0 ≤ mass o) (hw : ∀ r, 0 ≤ w r) (finite : Summable w)
    (cover : ∀ o, 1 ≤ ∑' r, if hit o r then w r else 0)
    (cap : ℝ) (one : ∀ r, (∑ o, if hit o r then mass o else 0) ≤ cap) :
    ∑ o, mass o ≤ cap * ∑' r, w r := by
  let c (o : O) (r : R) := if hit o r then w r else 0
  have hs (o : O) : Summable (c o) := by
    apply Summable.of_nonneg_of_le _ _ finite
    · intro r
      unfold c
      split <;> [exact hw r; exact le_rfl]
    · intro r
      unfold c
      split <;> [exact le_rfl; exact hw r]
  have h := hasSum_sum (s := univ) (f := fun o r => mass o * c o r)
    (fun o _ => (hs o).hasSum.mul_left (mass o))
  calc
    _ ≤ ∑ o, mass o * ∑' r, c o r := sum_le_sum fun o _ =>
      le_mul_of_one_le_right (hm o) (cover o)
    _ ≤ _ := by
      refine hasSum_le (fun r => ?_) h (finite.hasSum.mul_left cap)
      apply le_trans _ (mul_le_mul_of_nonneg_right (one r) (hw r))
      rw [sum_mul]
      exact le_of_eq (sum_congr rfl fun o _ => by simp [c, mul_ite, ite_mul])

#print axioms masks
#print axioms fractional
end PrefixCheck
