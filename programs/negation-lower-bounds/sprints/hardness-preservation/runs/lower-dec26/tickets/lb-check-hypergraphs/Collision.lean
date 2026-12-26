import Terminal

/- One set per slot. It may contain every nonsingleton core and the
   entire small terminal support. The two distinct witness points and
   the deletion point need only be in the same set. -/
namespace HyperReview
open Finset GraphReview
variable {F I J : Type} [Field F] [DecidableEq F] [DecidableEq I]

def two (W : Finset F) (maps : Finset (F × F)) (B : Finset F) :=
  B.offDiag.biUnion (pairHit W maps)

def one (Ω : Finset I) (H : I → Finset F) (B : Finset F) :=
  B.biUnion (atPoint Ω H)

def collisions (W : Finset F) (maps : Finset (F × F)) (Ω : Finset I)
    (H : I → Finset F) (slots : Finset J) (B : J → Finset F) :=
  slots.biUnion fun j => two W maps (B j) ×ˢ one Ω H (B j)

/-- A full edge and any listed point in B suffice, whether or not the
    listed point belongs to this edge. Use the same test for a full core. -/
theorem caught (W : Finset F) (maps : Finset (F × F)) (Ω : Finset I)
    (H : I → Finset F) (slots : Finset J) (B : J → Finset F)
    {j : J} (hj : j ∈ slots) {a : F × F} (ha : a ∈ maps)
    {i : I} (hi : i ∈ Ω) {x : F} (hx : x ∈ H i) (hb : x ∈ B j)
    {s : Finset F} (hs : 1 < s.card) (sub : s ⊆ B j)
    (full : ∀ v ∈ s, invAt a v ∈ W) :
    (a,i) ∈ collisions W maps Ω H slots B := by
  obtain ⟨v,hv,w,hw,ne⟩ := one_lt_card.mp hs
  apply mem_biUnion.mpr
  refine ⟨j,hj,mem_product.mpr ⟨?_,?_⟩⟩
  · exact mem_biUnion.mpr ⟨(v,w),mem_offDiag.mpr ⟨sub hv,sub hw,ne⟩,
      mem_filter.mpr ⟨ha,full v hv,full w hw⟩⟩
  · exact mem_biUnion.mpr ⟨x,hb,mem_filter.mpr ⟨hi,hx⟩⟩

theorem twoCount (W : Finset F) (maps : Finset (F × F))
    (nz : ∀ a ∈ maps, a.1 ≠ 0) (B : Finset F) :
    (two W maps B).card ≤ B.card * B.card * (W.card * W.card - W.card) := by
  refine card_biUnion_le.trans ?_
  refine (sum_le_card_nsmul B.offDiag _ _ (fun e he =>
    pairBound W maps nz e (mem_offDiag.mp he).2.2)).trans ?_
  simp only [nsmul_eq_mul, Nat.cast_id, offDiag_card]
  exact Nat.mul_le_mul_right _ (Nat.sub_le _ _)

omit [Field F] in
theorem oneCount (Ω : Finset I) (H : I → Finset F) (q h : ℕ)
    (marginal : ∀ x, q * (atPoint Ω H x).card ≤ 4*h*Ω.card) (B : Finset F) :
    q * (one Ω H B).card ≤ B.card * (4*h*Ω.card) := by
  refine (Nat.mul_le_mul_left q card_biUnion_le).trans ?_
  rw [mul_sum]
  exact (sum_le_sum fun x _ => marginal x).trans (le_of_eq (by simp))

/-- Cleared denominators for a uniform product of maps and list draws.
    No dependence assumption between positions of a list or between slots. -/
theorem collisionCount (W : Finset F) (maps : Finset (F × F))
    (nz : ∀ a ∈ maps, a.1 ≠ 0) (Ω : Finset I) (H : I → Finset F)
    (slots : Finset J) (B : J → Finset F) (q h L : ℕ)
    (marginal : ∀ x, q * (atPoint Ω H x).card ≤ 4*h*Ω.card)
    (small : ∀ j ∈ slots, (B j).card ≤ L) :
    q * (collisions W maps Ω H slots B).card ≤
      slots.card * ((L * L * (W.card * W.card - W.card)) * (L * (4*h*Ω.card))) := by
  refine (Nat.mul_le_mul_left q card_biUnion_le).trans ?_
  rw [mul_sum]
  refine (sum_le_card_nsmul slots _ ((L * L * (W.card * W.card - W.card)) *
    (L * (4*h*Ω.card))) ?_).trans (le_of_eq (by simp))
  intro j hj
  have bound := small j hj
  rw [card_product, mul_left_comm]
  exact Nat.mul_le_mul
    ((twoCount W maps nz (B j)).trans (Nat.mul_le_mul_right _ (Nat.mul_le_mul bound bound)))
    ((oneCount Ω H q h marginal (B j)).trans (Nat.mul_le_mul_right _ bound))

#print axioms caught
#print axioms twoCount
#print axioms oneCount
#print axioms collisionCount
end HyperReview
