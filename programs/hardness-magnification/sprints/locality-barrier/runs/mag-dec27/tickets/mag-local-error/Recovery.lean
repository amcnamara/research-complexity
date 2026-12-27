import Mathlib.Data.Finset.Card
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Fintype.Powerset

/-! Counting information that one fixed image must carry. -/
namespace SparseRecovery
open Finset

/-- A fixed accepted context plus one context recovering each switch.
The decoding guarantee need only hold on G, a common set of good settings. -/
theorem contexts {I A B : Type} (G : Finset (I → Bool)) (Y : Finset (A × B))
    (msg : (I → Bool) → A) (spare : B) (read : I → B)
    (onSpare : ∀ x ∈ G, (msg x, spare) ∈ Y)
    (decode : ∀ x ∈ G, ∀ i, (msg x, read i) ∈ Y ↔ x i = false) :
    G.card ≤ Y.card := by
  refine card_le_card_of_injOn (fun x => (msg x, spare)) onSpare ?_
  intro x hx y hy eq
  have same : msg x = msg y := congrArg Prod.fst eq
  funext i
  have h : x i = false ↔ y i = false := by
    rw [← decode x hx, ← decode y hy, same]
  cases a : x i <;> cases b : y i <;> simp_all

/-- If positions in P can be read from an accepted output, the other
positions and the output together encode each successful assignment. -/
theorem private_count {I A : Type} [DecidableEq I] (G : Finset (Finset I))
    (T P : Finset I) (Y : Finset A) (F : Finset I → A) (sub : P ⊆ T)
    (valid : ∀ x ∈ G, x ⊆ T) (ok : ∀ x ∈ G, F x ∈ Y)
    (read : ∀ x ∈ G, ∀ y ∈ G, F x = F y → ∀ i ∈ P, (i ∈ x ↔ i ∈ y)) :
    G.card * 2^P.card ≤ Y.card * 2^T.card := by
  have bound : G.card ≤ (Y ×ˢ (T \ P).powerset).card := by
    refine card_le_card_of_injOn (fun x => (F x, x \ P)) ?_ ?_
    · intro x hx
      refine mem_product.mpr ⟨ok x hx, mem_powerset.mpr ?_⟩
      intro i hi
      exact mem_sdiff.mpr ⟨valid x hx (mem_sdiff.mp hi).1, (mem_sdiff.mp hi).2⟩
    · intro x hx y hy eq
      obtain ⟨h₁,h₂⟩ := Prod.mk.inj eq
      ext i
      by_cases hi : i ∈ P
      · exact read x hx y hy h₁ i hi
      · have m : i ∈ x \ P ↔ i ∈ y \ P := by rw [h₂]
        simpa [hi] using m
  rw [card_product, card_powerset] at bound
  refine (Nat.mul_le_mul_right _ bound).trans ?_
  rw [Nat.mul_assoc, ← pow_add, card_sdiff_add_card_eq_card sub]

/-- A component tuple changing under an involution except on E has
point masses at most half plus half the exceptional fraction. -/
theorem flip {I A : Type} [DecidableEq I] (U E S : Finset I)
    (f : I → I) (g : I → A) (a : A) (inside : S ⊆ U)
    (closed : ∀ x ∈ U, f x ∈ U) (inv : Function.Involutive f)
    (same : ∀ x ∈ S, g x = a)
    (change : ∀ x ∈ U, g x = g (f x) → x ∈ E) :
    S.card + S.card ≤ U.card + E.card := by
  have inter : S ∩ S.image f ⊆ E := by
    intro x hx
    obtain ⟨mem,out⟩ := mem_inter.mp hx
    obtain ⟨y,hy,rfl⟩ := mem_image.mp out
    exact change _ (inside mem) (by rw [inv y, same _ mem, same _ hy])
  have union : S ∪ S.image f ⊆ U := by
    refine union_subset inside ?_
    intro x hx
    obtain ⟨y,hy,rfl⟩ := mem_image.mp hx
    exact closed y (inside hy)
  have bound := Nat.add_le_add (card_le_card union) (card_le_card inter)
  rwa [card_union_add_card_inter, card_image_of_injective _ inv.injective] at bound

end SparseRecovery
#print axioms SparseRecovery.contexts
#print axioms SparseRecovery.private_count
#print axioms SparseRecovery.flip
