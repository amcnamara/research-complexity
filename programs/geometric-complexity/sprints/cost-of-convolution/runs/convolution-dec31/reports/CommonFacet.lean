import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card

/- Finite parts of the joint facet test. Geometry supplies the witness
   table, rank truncations, and the capacity per negative point. -/
namespace CommonFacet
open Finset

/-- Compression is only required on the chosen witness list. A single
    representative works for all tests using a given compressed key. -/
theorem common_point {Test Key Point : Type}
    (table : Point → Prop) (win : Test → Point → Prop)
    (tight : Key → Point → Prop) (usesKey : Test → Key → Prop)
    (witness : ∀ f i, usesKey f i → ∃ y, table y ∧ tight i y)
    (enough : ∀ f i, usesKey f i → ∀ y, table y → tight i y → win f y)
    (i : Key) (used : ∃ f, usesKey f i) :
    ∃ y, table y ∧ ∀ f, usesKey f i → win f y := by
  obtain ⟨f, hf⟩ := used
  obtain ⟨y, ht, hi⟩ := witness f i hf
  exact ⟨y, ht, fun g hg => enough g i hg y ht hi⟩

/-- Projection to the third alphabet before counting. A key may occur
    with many different values of the other two coordinates. -/
theorem projected_loss {First Second Third Key : Type} [DecidableEq Third]
    (keys : Finset Key) (bad : Finset Third) (cover : Key → Finset Third)
    (useAt : First → Second → Third → Key → Prop) (bound : ℕ)
    (small : ∀ i ∈ keys, (cover i).card ≤ bound)
    (hit : ∀ u v w i, useAt u v w i → w ∈ cover i)
    (projected : ∀ w ∈ bad, ∃ u v i, i ∈ keys ∧ useAt u v w i) :
    bad.card ≤ keys.card * bound := by
  have sub : bad ⊆ keys.biUnion cover := by
    intro w hw
    obtain ⟨u, v, i, hi, h⟩ := projected w hw
    exact mem_biUnion.mpr ⟨i, hi, hit u v w i h⟩
  calc
    bad.card ≤ (keys.biUnion cover).card := card_le_card sub
    _ ≤ ∑ i ∈ keys, (cover i).card := card_biUnion_le
    _ ≤ ∑ _i ∈ keys, bound := sum_le_sum small
    _ = keys.card * bound := by simp

/-- Once the restrictions are proportional on each component, a
    common point of unit slack gives a single scale for their union. -/
theorem common_scale {Branch Point R : Type} [Monoid R]
    (part : Branch → Point → Prop) (f s : Point → R) (scale : Branch → R)
    (e : Point) (shared : ∀ b, part b e) (unit : s e = 1)
    (on_part : ∀ b x, part b x → f x = scale b * s x) :
    ∀ x, (∃ b, part b x) → f x = f e * s x := by
  rintro x ⟨b, h⟩
  have eq : f e = scale b := by rw [on_part b e (shared b), unit, mul_one]
  rw [eq, on_part b x h]

#print axioms common_point
#print axioms projected_loss
#print axioms common_scale
end CommonFacet
