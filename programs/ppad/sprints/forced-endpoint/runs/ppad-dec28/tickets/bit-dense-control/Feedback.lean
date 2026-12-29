import Std

namespace DenseFeedback

variable {I : Type} (S T P : (I → Bool) → I → Bool)
    (A B : I → I → Prop) (i : I)

/- Change one cell of successor row i. For distinct rows the table is
   unchanged and has its listed dependencies. A, B are the name relations. -/
theorem sameReturn
    (other : ∀ j, j ≠ i → ∀ u v, (∀ k, A j k → u k = v k) → S u j = T v j)
    (back : ∀ u v, (∀ j, B i j → u j = v j) → P u i = P v i)
    (direct : ¬ B i i) (via : ∀ j, B i j → ¬ A j i) (u : I → Bool) :
    P (S (S u)) i = P (T (T u)) i := by
  apply back
  intro j hj
  have hji : j ≠ i := by
    intro e
    exact direct (e ▸ hj)
  apply other j hji
  intro k hk
  have hki : k ≠ i := by
    intro e
    exact via j hj (e ▸ hk)
  exact other k hki u u (fun _ _ => rfl)

theorem incompatible (u : I → Bool)
    (agree : P (S (S u)) i = P (T (T u)) i)
    (split : S u i ≠ T u i) :
    ¬(P (S (S u)) = S u ∧ P (T (T u)) = T u) := by
  rintro ⟨left, right⟩
  rw [left, right] at agree
  exact split agree

/- Product with a guarded background whose only mutual edge is a loop. -/
theorem productEdge {X Y : Type} (F G : X → X) (R Q : Y → Y) (z : Y)
    (tails : ∀ y, Q (R y) = y ↔ y = z) (loop : R z = z) (x w : X) (y v : Y) :
    ((F x, R y) = (w,v) ∧ (G w, Q v) = (x,y)) ↔
    F x = w ∧ G w = x ∧ y = z ∧ v = z := by
  simp only [Prod.mk.injEq]
  constructor
  · rintro ⟨⟨hx, hy⟩, hw, hv⟩
    have hz := (tails y).mp (by rw [hy, hv])
    exact ⟨hx, hw, hz, by rw [← hy, hz, loop]⟩
  · rintro ⟨hx, hw, hy, hv⟩
    rw [hy, hv]
    have hz := (tails z).mpr rfl
    rw [loop] at hz
    exact ⟨⟨hx, loop⟩, hw, hz⟩

end DenseFeedback
#print axioms DenseFeedback.sameReturn
#print axioms DenseFeedback.incompatible
#print axioms DenseFeedback.productEdge
