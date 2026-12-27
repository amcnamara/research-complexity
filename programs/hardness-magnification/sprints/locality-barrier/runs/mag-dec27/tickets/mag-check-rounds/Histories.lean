import Mathlib.Algebra.BigOperators.Field
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Data.Finset.Prod
import Mathlib.Data.Fintype.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-!
Summing histories under global advice. I indexes the active blocks in
order, S the local random seeds and H the histories. A seed is sampled
independently at each stage. The allowed continuations may depend on
the entire incoming history. A terminal record need only distinguish
the true inputs for each fixed tuple of seeds.
-/
namespace RoundsCheck
open Finset

section Seeds
variable {I S H : Type*} [DecidableEq I] [DecidableEq S] [DecidableEq H]

def trials (seeds : I → Finset S) : List I → Finset (List (I × S))
  | [] => {[]}
  | i :: tail => ((seeds i) ×ˢ trials seeds tail).image fun p => (i,p.1) :: p.2

theorem trialCount (seeds : I → Finset S) (is : List I) :
    (trials seeds is).card = (is.map fun i => (seeds i).card).prod := by
  induction is with
  | nil => simp [trials]
  | cons i tail ih =>
    rw [trials, card_image_of_injective, card_product, ih, List.map_cons, List.prod_cons]
    rintro ⟨x, a⟩ ⟨y, b⟩ eq
    simpa using eq

def leaves (step : I → H → S → Finset H) (h : H) : List (I × S) → Finset H
  | [] => {h}
  | (i,s) :: tail => (step i h s).biUnion fun next => leaves step next tail

/-- Sum the number of attainable leaves over the product law of the
seeds. A local bound for each history suffices. -/
theorem leafSum (seeds : I → Finset S) (step : I → H → S → Finset H)
    (cap : I → ℕ) (budget : ∀ i h, (∑ s ∈ seeds i, (step i h s).card) ≤ cap i)
    (is : List I) (h : H) :
    (∑ t ∈ trials seeds is, (leaves step h t).card) ≤ (is.map cap).prod := by
  induction is generalizing h with
  | nil => simp [trials, leaves]
  | cons i tail ih =>
    rw [trials, sum_image, sum_product, List.map_cons, List.prod_cons]
    · refine le_trans ?_ (Nat.mul_le_mul_right (tail.map cap).prod (budget i h))
      rw [sum_mul]
      apply sum_le_sum
      intro s _
      simp only [leaves]
      refine le_trans (sum_le_sum fun _ _ => card_biUnion_le) ?_
      rw [sum_comm]
      exact sum_le_card_nsmul _ _ _ (fun next _ => ih next)
    · rintro ⟨x, a⟩ _ ⟨y, b⟩ _ eq
      simpa using eq

/-- Only actual encodings must be injective. The branching bound may
use a different hypothetical policy for every advice string. -/
theorem adviceBound {X Z : Type*} [Fintype X] [Fintype Z]
    (seeds : I → Finset S) (step : Z → I → H → S → Finset H)
    (init : Z → H) (cap : I → ℕ)
    (budget : ∀ z i h, (∑ s ∈ seeds i, (step z i h s).card) ≤ cap i)
    (is : List I) (code : List (I × S) → X → Z × H)
    (inj : ∀ t ∈ trials seeds is, Function.Injective (code t))
    (valid : ∀ t ∈ trials seeds is, ∀ x, (code t x).2 ∈
      leaves (step (code t x).1) (init (code t x).1) t) :
    (is.map fun i => (seeds i).card).prod * Fintype.card X ≤
      Fintype.card Z * (is.map cap).prod := by
  classical
  have each (t) (ht : t ∈ trials seeds is) :
      Fintype.card X ≤ ∑ z, (leaves (step z) (init z) t).card := by
    let group (z : Z) := (leaves (step z) (init z) t).image fun h => (z,h)
    have fit : Fintype.card X ≤ #(univ.biUnion group) := by
      rw [← card_univ]
      refine card_le_card_of_injOn (code t) ?_ (inj t ht).injOn
      intro x _
      exact mem_biUnion.mpr ⟨(code t x).1, mem_univ _,
        mem_image.mpr ⟨(code t x).2, valid t ht x, rfl⟩⟩
    exact fit.trans (card_biUnion_le.trans (sum_le_sum fun _ _ => card_image_le))
  rw [← trialCount]
  have sum := sum_le_sum each
  rw [sum_const, nsmul_eq_mul, sum_comm] at sum
  refine sum.trans ?_
  simpa only [card_univ, nsmul_eq_mul] using
    (sum_le_card_nsmul univ
      (fun z => ∑ t ∈ trials seeds is, (leaves (step z) (init z) t).card)
      (is.map cap).prod (fun z _ => leafSum seeds (step z) cap (budget z) is (init z)))

#print axioms RoundsCheck.trialCount
#print axioms RoundsCheck.leafSum
#print axioms RoundsCheck.adviceBound
end Seeds

section Walk

/-- In either normalization (ordinary or weighted), old is the norm
of the previous density multiplied by sqrt(a). The new density before
division by the surviving mass has scaled norm num. -/
theorem densityStep (a err old num mass mean : ℝ) (pos : 0 < a)
    (noise : 0 ≤ err) (tiny : 100 * err ≤ a) (prior : old ≤ 3)
    (half : a / 2 ≤ mean)
    (lower : mean - err * old ≤ mass) (upper : mass ≤ mean + err * old)
    (norm : num ≤ a + err * old) :
    0 < mass ∧ num / mass ≤ 3 ∧
    mean - 3*a/100 ≤ mass ∧ mass ≤ mean + 3*a/100 := by
  have small : err * old ≤ 3*a/100 := by linarith [mul_le_mul_of_nonneg_left prior noise]
  have live : 0 < mass := by linarith
  refine ⟨live, (div_le_iff₀ live).mpr ?_, ?_, ?_⟩ <;> linarith

/-- The ratios of weighted to ordinary surviving masses need not
contract at every layer. A mean skipped fraction of 47 percent suffices. -/
theorem layerProduct {J : Type*} (layers : Finset J) (u ratio : J → ℝ)
    (skip : 47 * (layers.card : ℝ) ≤ 100 * ∑ j ∈ layers, u j)
    (pos : ∀ j ∈ layers, 0 ≤ ratio j)
    (bound : ∀ j ∈ layers, 97 * ratio j ≤ 103 - 50 * u j) :
    (∏ j ∈ layers, ratio j) ≤ Real.exp (-(layers.card : ℝ)/6) := by
  calc
    _ ≤ ∏ j ∈ layers, Real.exp ((6 - 50 * u j) / 97) := by
      apply prod_le_prod pos
      intro j hj
      exact le_trans (by linarith [bound j hj]) (Real.add_one_le_exp _)
    _ ≤ _ := by
      rw [← Real.exp_sum]
      apply Real.exp_le_exp.mpr
      rw [← sum_div, sum_sub_distrib, sum_const, nsmul_eq_mul, ← mul_sum]
      linarith [Nat.cast_nonneg (α := ℝ) layers.card]

#print axioms RoundsCheck.densityStep
#print axioms RoundsCheck.layerProduct
end Walk

end RoundsCheck
