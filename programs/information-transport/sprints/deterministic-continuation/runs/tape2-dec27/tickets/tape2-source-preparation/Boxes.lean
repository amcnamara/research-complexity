import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Group.Action.Defs
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.Abel

/- Finite images of boxes in an abelian group. No assumption of unique
   coordinates, distinct offsets, or lack of torsion. -/
namespace Schedule
open Finset

variable {G I : Type} [AddCommGroup G] [DecidableEq G]

/-- Each exit along a given displacement has a disjoint run behind it. -/
theorem exits (X : Finset G) (d : G) (L : ℕ)
    (room : ∀ x ∈ X, x + d ∉ X → ∀ k < L, x - k • d ∈ X) :
    (X.filter fun x => x + d ∉ X).card * L ≤ X.card := by
  let E := X.filter fun x => x + d ∉ X
  have order : ∀ x ∈ E, ∀ y ∈ E, ∀ i < L, ∀ j < L,
      x - i • d = y - j • d → i ≤ j := by
    intro x hx y hy i hi j _ eq
    by_contra h
    obtain ⟨hx', hxe⟩ := mem_filter.mp hx
    obtain ⟨_, hye⟩ := mem_filter.mp hy
    let k := i - j - 1
    have ek : i = k + 1 + j := by dsimp [k]; omega
    rw [ek, add_nsmul, add_nsmul, one_nsmul] at eq
    have ey : y + d = x - k • d := by
      calc
        y + d = y - j • d + j • d + d := by abel
        _ = x - (k • d + d + j • d) + j • d + d := by rw [eq]
        _ = x - k • d := by abel
    apply hye
    rw [ey]
    exact room x hx' hxe k (by omega)
  change E.card * L ≤ _
  have he : E.card * L = (E ×ˢ range L).card := by simp
  rw [he]
  apply card_le_card_of_injOn (fun z : G × ℕ => z.1 - z.2 • d)
  · rintro ⟨x, i⟩ hx
    obtain ⟨hx, hi⟩ := mem_product.mp hx
    exact room _ (mem_filter.mp hx).1 (mem_filter.mp hx).2 i (mem_range.mp hi)
  · rintro ⟨x, i⟩ hx ⟨y, j⟩ hy eq
    obtain ⟨hx, hi⟩ := mem_product.mp hx
    obtain ⟨hy, hj⟩ := mem_product.mp hy
    have e := le_antisymm (order x hx y hy i (mem_range.mp hi) j (mem_range.mp hj) eq)
      (order y hy x hx j (mem_range.mp hj) i (mem_range.mp hi) eq.symm)
    subst j
    exact Prod.ext (sub_left_injective eq) rfl

variable [Fintype I] [DecidableEq I]

def box (d : I → G) (L : ℕ) : Finset G :=
  univ.image fun f : I → Fin L => ∑ i : I, (f i).val • d i

theorem box_size (d : I → G) (L : ℕ) :
    (box d L).card ≤ L ^ Fintype.card I := by
  have h := card_image_le (s := (univ : Finset (I → Fin L)))
    (f := fun f => ∑ i, (f i).val • d i)
  simpa [box, Fintype.card_fun] using h

/-- The layer of exits is small in the set of distinct sums. -/
theorem box_exits (d : I → G) (L : ℕ) (i : I) :
    ((box d L).filter fun x => x + d i ∉ box d L).card * L ≤ (box d L).card := by
  apply exits
  intro x hx bad k hk
  obtain ⟨f, _, rfl⟩ := mem_image.mp hx
  let u := ∑ j ∈ univ.erase i, (f j).val • d j
  have e : (∑ j, (f j).val • d j) = u + (f i).val • d i :=
    (sum_erase_add _ _ (mem_univ i)).symm
  have line : ∀ t < L, u + t • d i ∈ box d L := by
    intro t ht
    refine mem_image.mpr ⟨Function.update f i ⟨t, ht⟩, mem_univ _, ?_⟩
    rw [← sum_erase_add _ _ (mem_univ i), Function.update_self]
    congr 1
    exact sum_congr rfl (fun j hj => by rw [Function.update_of_ne (mem_erase.mp hj).1])
  rw [e] at bad ⊢
  have top : ¬ (f i).val + 1 < L := by
    intro lt
    apply bad
    simpa [add_nsmul, add_assoc] using line _ lt
  have eq : (f i).val = ((f i).val - k) + k := by omega
  have back : (f i).val • d i = ((f i).val - k) • d i + k • d i := by
    rw [← add_nsmul, ← eq]
  rw [back, ← add_assoc, add_sub_cancel_right]
  exact line _ (by omega)

#print axioms exits
#print axioms box_size
#print axioms box_exits
end Schedule
