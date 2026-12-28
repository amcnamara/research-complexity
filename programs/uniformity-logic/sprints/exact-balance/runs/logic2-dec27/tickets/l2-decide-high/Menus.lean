import Distance

namespace NearHigh
open Finset CommonErrors

-- Whole positions can be changed in either direction.
def received (E : ℕ) (X Y : Cells) :=
  (pos ((X \ Y) ∪ (Y \ X))).card ≤ E

-- The same report (including its edits) must work at every possible
-- choice of the unique high member when no hint distinguishes the cases.
theorem allMasks (S : Finset ℕ) (Y : Cells) (decode : Cells → Finset ℕ)
    (emptyHigh : decode Y ⊆ S)
    (oneHigh : ∀ i ∈ S, i ∈ decode Y) : decode Y = S :=
  Subset.antisymm emptyHigh (fun i hi => oneHigh i hi)

theorem overlap (A B : Cells) (E : ℕ) (mono : A ⊆ B)
    (close : B.card ≤ A.card + 2*E) :
    ∃ Y, received E A Y ∧ received E B Y := by
  have near : (pos (B \ A)).card ≤ 2*E := by
    apply (show (pos (B \ A)).card ≤ (B \ A).card from card_image_le).trans
    rw [card_sdiff mono]
    omega
  obtain ⟨Y,low,up,miss,extra⟩ := common B A E near
  have sub : A ⊆ Y := fun x hx => low (mem_inter.mpr ⟨mono hx,hx⟩)
  exact ⟨Y, by simpa [received, sdiff_eq_empty_iff_subset.mpr sub] using extra,
    by simpa [received, sdiff_eq_empty_iff_subset.mpr up] using miss⟩

def key (E : ℕ) (hint : ℕ → ℕ) (F : ℕ → ℕ → Cells) (i : ℕ) :=
  (hint i, (F (hint i) i).card / (2*E+1))

-- On input i, labels at least i are low. If i is positive, i-1 is high.
-- Every fixed hint has a nested path, even at indices not receiving it.
theorem menus (N V E Q : ℕ) (hint : ℕ → ℕ) (F : ℕ → ℕ → Cells)
    (D : ℕ → Cells → Finset ℕ)
    (hints : ∀ i ≤ N, hint i < Q)
    (fit : ∀ a < Q, ∀ i ≤ N, (F a i).card ≤ V)
    (mono : ∀ a < Q, ∀ i j, i < j → j ≤ N → F a i ⊆ F a j)
    (ok : ∀ i ≤ N, ∀ Y, received E (F (hint i) i) Y →
      D (hint i) Y ⊆ range i ∧ (0 < i → i-1 ∈ D (hint i) Y)) :
    N+1 ≤ Q*(V/(2*E+1)+1) := by
  have separated (i j : ℕ) (lt : i < j) (hj : j ≤ N)
      (same : key E hint F i = key E hint F j) : False := by
    have a : hint i = hint j := congrArg Prod.fst same
    have b : (F (hint i) i).card / (2*E+1) =
        (F (hint j) j).card / (2*E+1) := congrArg Prod.snd same
    have close : (F (hint j) j).card ≤ (F (hint i) i).card + 2*E := by
      have lo := Nat.div_mul_le_self (F (hint i) i).card (2*E+1)
      rw [b] at lo
      have hi := Nat.mod_lt (F (hint j) j).card (show 0 < 2*E+1 by omega)
      have eq := Nat.mod_add_div (F (hint j) j).card (2*E+1)
      rw [Nat.mul_comm (2*E+1)] at eq
      omega
    have subset : F (hint i) i ⊆ F (hint j) j := by
      rw [a]
      exact mono _ (hints j hj) _ _ lt hj
    obtain ⟨Y,h1,h2⟩ := overlap _ _ E subset close
    have high := (ok j hj Y h2).2 (by omega)
    have low := (ok i (by omega) Y h1).1
    rw [a] at low
    have := mem_range.mp (low high)
    omega
  have inj : Set.InjOn (key E hint F) ↑(range (N+1)) := by
    intro i hi j hj eq
    have hi' := mem_range.mp hi
    have hj' := mem_range.mp hj
    rcases lt_trichotomy i j with h|h|h
    · exact (separated i j h (by omega) eq).elim
    · exact h
    · exact (separated j i h (by omega) eq.symm).elim
  have bound : (range (N+1)).image (key E hint F) ⊆
      range Q ×ˢ range (V/(2*E+1)+1) := by
    intro p hp
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hp
    have h := Nat.le_of_lt_succ (mem_range.mp hi)
    exact mem_product.mpr ⟨mem_range.mpr (hints i h),
      mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right (fit _ (hints i h) i h)))⟩
  have := card_le_card bound
  simpa only [card_image_of_injOn inj, card_product, card_range] using this

#print axioms allMasks
#print axioms overlap
#print axioms menus
end NearHigh
