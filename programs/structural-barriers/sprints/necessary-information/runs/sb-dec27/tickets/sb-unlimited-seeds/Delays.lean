import Prices

/-! Either end of a comparison. The count works with arbitrary gaps
and with the next address at the very rank being charged. -/
namespace RareTransition
open Finset

theorem delays (X Y : Finset ℕ) (next : ℕ → ℕ) (a d Q C : ℕ)
    (hc : 0 < C) (slot : X ⊆ Ioc a (a+d))
    (hit : ∀ x ∈ X, next x ∈ Y ∧ x ≤ next x ∧
      ∀ y ∈ Y, x ≤ y → next x ≤ y)
    (short : ∀ x ∈ X, (next x - x + 1)*C < d)
    (few : (∀ x ∈ X, (Y.filter fun y => x ≤ y ∧ y < x+d).card ≤ Q) ∨
      (∀ x ∈ X, (Y.filter fun y => y < x ∧ x ≤ y+d).card ≤ Q)) :
    X.card * C ≤ (Q+1)*d := by
  by_cases ne : X.Nonempty
  case neg => simp [not_nonempty_iff_eq_empty.mp ne]
  let z := X.max' ne
  let l := X.min' ne
  have hz : z ∈ X := max'_mem X ne
  have hl : l ∈ X := min'_mem X ne
  have lo := mem_Ioc.mp (slot hl)
  have hi := mem_Ioc.mp (slot hz)
  have bound : (X.image next).card ≤ Q+1 := by
    have before (x) (hx : x ∈ X) (h : next x ≠ next z) : next x < z := by
      have h₁ : next x ≤ next z :=
        (hit x hx).2.2 _ (hit z hz).1 ((le_max' _ _ hx).trans (hit z hz).2.1)
      by_contra! no
      exact h (Nat.le_antisymm h₁ ((hit z hz).2.2 _ (hit x hx).1 no))
    rcases few with forward | backward
    · let A := Y.filter fun y => l ≤ y ∧ y < l+d
      have sub : X.image next ⊆ insert (next z) A := by
        intro y hy
        obtain ⟨x,hx,rfl⟩ := mem_image.mp hy
        by_cases eq : next x = next z
        · exact mem_insert.mpr (Or.inl eq)
        have early := before x hx eq
        exact mem_insert_of_mem (mem_filter.mpr ⟨(hit x hx).1,
          (min'_le _ _ hx).trans (hit x hx).2.1,by omega⟩)
      exact (card_le_card sub).trans ((card_insert_le _ _).trans
        (Nat.add_le_add_right (forward l hl) 1))
    · let A := Y.filter fun y => y < z ∧ z ≤ y+d
      have sub : X.image next ⊆ insert (next z) A := by
        intro y hy
        obtain ⟨x,hx,rfl⟩ := mem_image.mp hy
        by_cases eq : next x = next z
        · exact mem_insert.mpr (Or.inl eq)
        have hxlo : l ≤ next x := (min'_le _ _ hx).trans (hit x hx).2.1
        exact mem_insert_of_mem (mem_filter.mpr ⟨(hit x hx).1,before x hx eq,by omega⟩)
      exact (card_le_card sub).trans ((card_insert_le _ _).trans
        (Nat.add_le_add_right (backward z hz) 1))
  have fibre (y : ℕ) : (X.filter fun x => next x = y).card ≤ d/C := by
    have lift : (X.filter fun x => next x = y).card ≤ (Icc 1 (d/C)).card := by
      refine card_le_card_of_injOn (fun x => y - x + 1) ?_ ?_
      · intro x hx
        obtain ⟨hx₁,ex⟩ := mem_filter.mp hx
        change y - x + 1 ∈ Icc 1 (d/C)
        rw [← ex]
        exact mem_Icc.mpr ⟨by omega,(Nat.le_div_iff_mul_le hc).mpr (short x hx₁).le⟩
      intro x hx w hw eq
      obtain ⟨hx,ex⟩ := mem_filter.mp hx
      obtain ⟨hw,ew⟩ := mem_filter.mp hw
      have xle := (hit x hx).2.1
      have wle := (hit w hw).2.1
      change y - x + 1 = y - w + 1 at eq
      omega
    simpa [Nat.card_Icc] using lift
  have maps : Set.MapsTo next ↑X ↑(X.image next) := fun _ hx => mem_image_of_mem _ hx
  rw [card_eq_sum_card_fiberwise maps, sum_mul]
  exact (sum_le_card_nsmul _ _ d fun y _ =>
      (Nat.mul_le_mul_right C (fibre y)).trans (Nat.div_mul_le_self d C)).trans
    (by simpa using Nat.mul_le_mul_right d bound)

theorem separated (b d e x : ℕ) (he : 2*d ≤ e) (early : b < x+5*d)
    (late : x+3*e ≤ b) : False := by omega

#print axioms delays
end RareTransition
