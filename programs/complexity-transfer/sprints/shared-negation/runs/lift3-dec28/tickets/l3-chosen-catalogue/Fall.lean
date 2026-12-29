import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Choose

namespace ChosenCatalogue

/-- Adding a whole multiple, then rounding down, cannot lose that multiple. -/
theorem blocks {a b d r : ℕ} (hd : 0 < d) (h : b + r * d ≤ a) :
    b / d + r ≤ a / d := by
  apply (Nat.le_div_iff_mul_le hd).2
  rw [Nat.add_mul]
  exact le_trans (Nat.add_le_add_right (Nat.div_mul_le_self _ _) _) h

/-- Dominance by the fall in the large-component count.
The last digit can be selected arbitrarily in its block. -/
theorem reversing {tx ty ux uy extraX extraY bound width divisor dx dy : ℕ}
    (hd : 0 < divisor) (hw : 0 < width)
    (hr : uy ≤ ux + bound)
    (h : ty + (bound + 2 * width) * divisor ≤ tx)
    (hc : extraY ≤ extraX + 1) (hy : dy < width) :
    (extraY + (uy + ty / divisor) / width) * width + dy <
      (extraX + (ux + tx / divisor) / width) * width + dx := by
  have h₀ := blocks hd h
  have h₁ : (uy + ty / divisor) + 2 * width ≤ ux + tx / divisor := by omega
  have h₂ := blocks hw h₁
  have h₃ : (extraY + (uy + ty / divisor) / width) + 1 ≤
      extraX + (ux + tx / divisor) / width := by omega
  have h₄ := Nat.mul_le_mul_right width h₃
  rw [Nat.add_mul, Nat.one_mul] at h₄
  omega

/-- Full fibers force at least one accepted tuple per choice of the other labels. -/
theorem fibers {α β : Type} [Fintype α] (s : Finset (α × β))
    (h : ∀ a : α, ∃ b : β, (a, b) ∈ s) :
    Fintype.card α ≤ s.card := by
  classical
  choose f hmem using h
  let g : α → α × β := fun a => (a, f a)
  have hg : Function.Injective g := fun _ _ eq => congrArg Prod.fst eq
  have hs : Finset.univ.image g ⊆ s := by
    intro p hp
    obtain ⟨a, _, rfl⟩ := Finset.mem_image.mp hp
    exact hmem a
  simpa only [Finset.card_image_of_injective _ hg, Finset.card_univ] using
    Finset.card_le_card hs

#print axioms blocks
#print axioms reversing
#print axioms fibers

end ChosenCatalogue
