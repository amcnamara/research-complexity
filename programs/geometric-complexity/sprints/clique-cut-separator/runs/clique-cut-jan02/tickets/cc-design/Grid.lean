import Mathlib.Data.Real.Basic
import Mathlib.Combinatorics.Nullstellensatz
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma

/-! Counting cuts using the product of all marked polynomials, restricted
    to each facet box and to a common line with distinct intersections. -/
namespace MemberGrid
open Finset

theorem price {Cut Rule Var : Type*} [Fintype Cut] [Fintype Rule] [Finite Var]
    (slots deg exceptions : ℕ)
    (skip : Rule → Finset Cut)
    (small : ∀ i, (skip i).card ≤ exceptions)
    (points : Var → Finset ℝ)
    (width : ∀ i, Fintype.card Cut ≤ (points i).card)
    (box : Cut → MvPolynomial Var ℝ)
    (boxDeg : ∀ c, (box c).totalDegree ≤ Fintype.card Rule * (slots*deg))
    (vanish : ∀ c, (∀ i, c ∉ skip i) → ∀ x : Var → ℝ,
      (∀ i, x i ∈ points i) → MvPolynomial.eval x (box c) = 0)
    (line : Polynomial ℝ) (nonzero : line ≠ 0)
    (lineDeg : line.natDegree ≤ Fintype.card Rule * (slots*deg))
    (hit : Cut → ℝ) (distinct : Function.Injective hit)
    (pullback : ∀ c, box c = 0 → line.eval (hit c) = 0) :
    Fintype.card Cut ≤ Fintype.card Rule * (exceptions + slots*deg) := by
  classical
  rw [Nat.mul_add]
  by_cases wide : Fintype.card Cut ≤ Fintype.card Rule * (slots*deg)
  · exact wide.trans (Nat.le_add_left _ _)
  let bad : Finset Cut := univ.biUnion skip
  have hb : bad.card ≤ Fintype.card Rule * exceptions := by
    simpa only [card_univ] using
      card_biUnion_le_card_mul univ skip exceptions (fun i _ => small i)
  let rest := (univ : Finset Cut) \ bad
  have zero (c : Cut) (h : c ∈ rest) : box c = 0 := by
    have hskip : ∀ i, c ∉ skip i := fun i hi =>
      (mem_sdiff.mp h).2 (mem_biUnion.mpr ⟨i, mem_univ _, hi⟩)
    exact MvPolynomial.eq_zero_of_eval_zero_at_prod_finset (box c) points
      (fun i => ((MvPolynomial.degreeOf_le_totalDegree (box c) i).trans
        (boxDeg c)).trans_lt ((lt_of_not_ge wide).trans_le (width i)))
      (vanish c hskip)
  have tail : rest.card ≤ Fintype.card Rule * (slots*deg) := by
    rw [← card_image_of_injective rest distinct]
    refine (Polynomial.card_le_degree_of_subset_roots (p := line) ?_).trans lineDeg
    intro x hx
    obtain ⟨c, hc, rfl⟩ := mem_image.mp (show x ∈ rest.image hit from hx)
    exact (Polynomial.mem_roots nonzero).mpr (pullback c (zero c hc))
  have htotal : bad.card + rest.card = Fintype.card Cut := by
    rw [Nat.add_comm, card_sdiff_add_card_eq_card (subset_univ bad), card_univ]
  exact htotal.ge.trans (Nat.add_le_add hb tail)

#print axioms price
end MemberGrid
