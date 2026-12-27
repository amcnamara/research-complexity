import Mathlib.Data.Matrix.Rank

/-!
Independent rank check for one fixed vertex cut. A term t records a tree
and a surjection to slots. W t indexes all its edge assignments. Splitting
the edges gives boundary, internal and external labels E t, I t and O t.
D t specifies the tuples of repeated slots read on the inside. Their true
values are a function of the column. Terms need not have the same tree,
the same boundary or the same repeated slots.
-/

namespace GridReview

variable {K X Y T : Type} [Field K] [Fintype Y] [Fintype T]
variable {W E I O D : T → Type}
  [∀ t, Fintype (W t)] [∀ t, Fintype (E t)] [∀ t, Fintype (I t)]
  [∀ t, Fintype (O t)] [∀ t, Fintype (D t)]

/-- Bound the rank after summing both the internal indices and the terms.
The split and the local dependence of the weights are explicit premises. -/
theorem groupRank
    (A : Matrix X Y K) (weight : ∀ t, X → Y → W t → K)
    (expand : ∀ x y, A x y = ∑ t, ∑ w, weight t x y w)
    (join : ∀ t, E t × I t × O t ≃ W t)
    (read : ∀ t, Y → D t)
    (left : ∀ t, X → E t → D t → I t → K)
    (right : ∀ t, Y → E t → O t → K)
    (locality : ∀ t x y e i o,
      weight t x y (join t (e,i,o)) = left t x e (read t y) i * right t y e o)
    (a b : ℕ) (he : ∀ t, Fintype.card (E t) ≤ a)
    (hd : ∀ t, Fintype.card (D t) ≤ b) :
    A.rank ≤ Fintype.card T * (a * b) := by
  classical
  let Z := Σ t, E t × D t
  let U : Matrix X Z K := Matrix.of fun x z => ∑ i, left z.1 x z.2.1 z.2.2 i
  let V : Matrix Z Y K := Matrix.of fun z y =>
    if z.2.2 = read z.1 y then ∑ o, right z.1 y z.2.1 o else 0
  have fac : A = U * V := by
    ext x y
    rw [expand, Matrix.mul_apply, Fintype.sum_sigma]
    apply Fintype.sum_congr
    intro t
    rw [← (join t).sum_comp (weight t x y), Fintype.sum_prod_type, Fintype.sum_prod_type]
    apply Fintype.sum_congr
    intro e
    rw [Fintype.sum_prod_type]
    simp only [U, V, Matrix.of_apply, mul_ite, mul_zero, Fintype.sum_ite_eq',
      Finset.sum_mul_sum, locality]
  rw [fac]
  refine (Matrix.rank_mul_le_left U V).trans (U.rank_le_card_width.trans ?_)
  unfold Z
  rw [Fintype.card_sigma]
  calc
    _ ≤ ∑ _ : T, a * b := by
      exact Finset.sum_le_sum fun t _ =>
        (Fintype.card_prod (E t) (D t)).trans_le (Nat.mul_le_mul (he t) (hd t))
    _ = _ := by simp

#print axioms groupRank
end GridReview
