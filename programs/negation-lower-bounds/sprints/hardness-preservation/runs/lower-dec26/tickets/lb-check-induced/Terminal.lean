import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Field.Basic
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.Ring

namespace GraphReview
open Finset
variable {F I J : Type} [Field F] [DecidableEq F] [DecidableEq I]

/-- Parameter pairs describe inverse maps. A graph lists each edge once. -/
def invAt (a : F × F) (x : F) := a.1 * x + a.2

def pairHit (W : Finset F) (maps : Finset (F × F)) (e : F × F) :=
  maps.filter fun a => invAt a e.1 ∈ W ∧ invAt a e.2 ∈ W

theorem pairBound (W : Finset F) (maps : Finset (F × F))
    (nz : ∀ a ∈ maps, a.1 ≠ 0) (e : F × F) (ne : e.1 ≠ e.2) :
    (pairHit W maps e).card ≤ W.card * W.card - W.card := by
  rw [← offDiag_card]
  let f := fun a => (invAt a e.1, invAt a e.2)
  apply card_le_card_of_injOn f
  · intro a ha
    obtain ⟨mem, h, k⟩ := mem_filter.mp ha
    refine mem_offDiag.mpr ⟨h, k, ?_⟩
    exact fun eq => ne ((mul_right_inj' (nz a mem)).mp (add_right_cancel eq))
  · intro a _ b _ eq
    have d : ∀ z, (f z).1 - (f z).2 = z.1 * (e.1 - e.2) := by
      intro z
      simp only [f, invAt]
      ring
    have h : a.1 = b.1 := by
      apply mul_right_cancel₀ (sub_ne_zero.mpr ne)
      rw [← d, ← d, eq]
    have g : a.1 * e.1 + a.2 = b.1 * e.1 + b.2 := congrArg Prod.fst eq
    rw [h] at g
    exact Prod.ext h (add_left_cancel g)

def atPoint (Ω : Finset I) (H : I → Finset F) (x : F) := Ω.filter fun i => x ∈ H i

def meetEdge (Ω : Finset I) (H : I → Finset F) (e : F × F) :=
  atPoint Ω H e.1 ∪ atPoint Ω H e.2

/-- Independent choices are recorded by a Cartesian product. The list
    can hit either endpoint of any edge, including a different edge. -/
def bad (W : Finset F) (maps : Finset (F × F)) (Ω : Finset I) (H : I → Finset F)
    (slots : Finset J) (G : J → Finset (F × F)) :=
  slots.biUnion fun j =>
    ((G j).biUnion (pairHit W maps)) ×ˢ ((G j).biUnion (meetEdge Ω H))

private theorem scaleUnion {T U : Type} [DecidableEq U] (A : Finset T)
    (f : T → Finset U) (q B : ℕ) (budget : ∀ a ∈ A, q * (f a).card ≤ B) :
    q * (A.biUnion f).card ≤ A.card * B := by
  refine (Nat.mul_le_mul_left q card_biUnion_le).trans ?_
  rw [mul_sum]
  exact (sum_le_sum budget).trans (by simp)

/-- Clear denominators in (24) before taking the union over readers
    and rows. No distributional assumption on the original witness. -/
theorem terminal (W : Finset F) (maps : Finset (F × F)) (nz : ∀ a ∈ maps, a.1 ≠ 0)
    (Ω : Finset I) (H : I → Finset F) (slots : Finset J) (G : J → Finset (F × F))
    (q h L : ℕ) (marginal : ∀ x, q * (atPoint Ω H x).card ≤ 4*h*Ω.card)
    (small : ∀ j ∈ slots, (G j).card ≤ L)
    (loopless : ∀ j ∈ slots, ∀ e ∈ G j, e.1 ≠ e.2) :
    q * (bad W maps Ω H slots G).card ≤
      slots.card * ((L * (W.card * W.card - W.card)) * (L * (8*h*Ω.card))) := by
  apply scaleUnion
  intro j hj
  rw [card_product, mul_left_comm]
  apply Nat.mul_le_mul
  · have one := scaleUnion (G j) (pairHit W maps) 1 (W.card * W.card - W.card)
      (fun e he => by simpa using pairBound W maps nz e (loopless j hj e he))
    rw [one_mul] at one
    exact one.trans (Nat.mul_le_mul_right _ (small j hj))
  · refine (scaleUnion (G j) (meetEdge Ω H) q (8*h*Ω.card) ?_).trans
      (Nat.mul_le_mul_right _ (small j hj))
    intro e _
    unfold meetEdge
    refine (Nat.mul_le_mul_left q (card_union_le _ _)).trans ?_
    rw [mul_add]
    refine (Nat.add_le_add (marginal e.1) (marginal e.2)).trans ?_
    exact le_of_eq (by ring)

#print axioms pairBound
#print axioms terminal
end GraphReview
