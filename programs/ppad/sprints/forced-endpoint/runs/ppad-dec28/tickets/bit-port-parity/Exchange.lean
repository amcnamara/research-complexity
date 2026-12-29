import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Prod

/-!
F indexes permutations, I the ordinary columns and E the encodings of one table.
There are h+1 controls per deletion. Their distinguished rows have type R.
An acceptance transcript records at least its heavy rows. For fixed deletion and
encoding, slots rank accepting names. On a transported transcript we require recovery
of the original encoding given the control index j. The singleton E case is row access.
-/

namespace PortParity
open Finset Equiv
open scoped Classical
noncomputable section

variable {I F E R : Type} {h : ℕ}

def lost (shift : Fin h → Perm I) (q : Finset I) : Finset I :=
  univ.biUnion fun r => q.image (shift r).symm

theorem charge (shift : Fin h → Perm I) (q : Finset I) :
    (lost shift q).card ≤ h * q.card := by
  unfold lost
  apply le_trans (card_biUnion_le)
  calc
    _ ≤ ∑ _ : Fin h, q.card := sum_le_sum fun _ _ => card_image_le
    _ = _ := by simp

theorem misses (shift : Fin h → Perm I) (q : Finset I) (i : I)
    (ok : i ∉ lost shift q) (r : Fin h) : shift r i ∉ q := by
  intro hr
  exact ok (mem_biUnion.mpr ⟨r, mem_univ _, mem_image.mpr
    ⟨shift r i, hr, (shift r).symm_apply_apply _⟩⟩)

variable [Fintype I] [Fintype F] [Fintype E] [Nonempty F] [Nonempty E]

theorem capacity (h u cap : ℕ) (shift : Fin h → Perm I)
    (change : I → Fin (h+1) → Perm F)
    (touch : F → E → Finset I) (small : ∀ g e, (touch g e).card ≤ u)
    (row : F → I → Fin (h+1) → R)
    (reads : F → I → E → Fin cap → R → Prop)
    (back : F → I → E → Fin cap → Fin (h+1) → E)
    (replay : ∀ f i j e, (∀ r, shift r i ∉ touch (change i j f) e) →
      ∃ a l, (∀ j', reads f i a l (row f i j') ↔ j' = j) ∧ back f i a l j = e) :
    (h+1) * Fintype.card I ≤ cap * Fintype.card I + (h+1) * (h*u) := by
  let pick (f : F) (i : I) (a : E) (l : Fin cap) :=
    if p : ∃ j, reads f i a l (row f i j) then p.choose else (0 : Fin (h+1))
  let A := F × Fin (h+1) × E
  let B := F × I × E × Fin cap
  let decode (p : B) : Σ _ : A, I :=
    let j := pick p.1 p.2.1 p.2.2.1 p.2.2.2
    ⟨(change p.2.1 j p.1, j, back p.1 p.2.1 p.2.2.1 p.2.2.2 j), p.2.1⟩
  let bad (p : A) := lost shift (touch p.1 p.2.2)
  have cover : (univ : Finset A).sigma (fun _ => (univ : Finset I)) ⊆
      univ.image decode ∪ univ.sigma bad := by
    rintro ⟨⟨g,j,e⟩,i⟩ _
    apply mem_union.mpr
    by_cases hi : i ∈ lost shift (touch g e)
    · exact Or.inr (mem_sigma.mpr ⟨mem_univ _, hi⟩)
    left
    let f := (change i j).symm g
    have hf : change i j f = g := (change i j).apply_symm_apply _
    obtain ⟨a,l,ha,hl⟩ := replay f i j e (by rw [hf]; exact misses _ _ _ hi)
    have hp : pick f i a l = j := by
      have ht : ∃ v, reads f i a l (row f i v) := ⟨j, (ha j).mpr rfl⟩
      unfold pick
      rw [dif_pos ht]
      exact (ha _).mp ht.choose_spec
    refine mem_image.mpr ⟨(f,i,a,l), mem_univ _, ?_⟩
    change Sigma.mk (change i (pick f i a l) f, pick f i a l, back f i a l (pick f i a l)) i =
      (⟨(g,j,e),i⟩ : Σ _ : A, I)
    rw [hp, hf, hl]
  have cost : (univ.sigma bad).card ≤ Fintype.card A * (h*u) := by
    rw [card_sigma]
    refine (sum_le_card_nsmul _ _ (h*u) ?_).trans (by simp)
    intro p _
    exact (charge _ _).trans (Nat.mul_le_mul_left h (small _ _))
  have tot := (card_le_card cover).trans ((card_union_le _ _).trans
    (Nat.add_le_add card_image_le cost))
  rw [card_sigma, sum_const, Nat.nsmul_eq_mul, card_univ, card_univ, card_univ] at tot
  simp only [A, B, Fintype.card_prod, Fintype.card_fin] at tot
  apply Nat.le_of_mul_le_mul_left _ (Nat.mul_pos (Fintype.card_pos (α := F))
    (Fintype.card_pos (α := E)))
  rw [Nat.mul_add]
  exact le_trans (le_of_eq (by ac_rfl : _ = Fintype.card F * ((h+1) * Fintype.card E) *
    Fintype.card I)) (tot.trans (le_of_eq (by congr 1 <;> ac_rfl)))

#print axioms capacity
end
end PortParity
