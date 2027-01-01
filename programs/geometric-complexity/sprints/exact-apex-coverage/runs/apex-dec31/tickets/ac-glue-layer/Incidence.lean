import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Perm
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/- An exact finite count. J indexes the t positions, X the labels, Z the
   marker strings. R x z means that a fixed matrix hits label x at z. -/
namespace LayerIncidence
open Finset
open scoped Classical
variable {J X Z W : Type} [Fintype J] [Fintype X] [Fintype Z] [Fintype W]

theorem hitUnique {I : Type} {x y : I → ℚ} {a : ℚ} {b : I → ℚ} (ne : a ≠ 0)
    (hx : ∀ i, b i + x i * a = 0) (hy : ∀ i, b i + y i * a = 0) : x = y := by
  funext i
  exact mul_right_cancel₀ ne (by linarith [hx i, hy i] : x i*a = y i*a)

noncomputable def words (R : X → Z → Prop) (a : J ↪ X) : Finset (J → Z) :=
  univ.filter fun f => ∀ j, R (a j) (f j)

theorem disjointWords (R : X → Z → Prop)
    (uniq : ∀ z x y, R x z → R y z → x = y) :
    (∑ a : J ↪ X, (words R a).card) ≤ Fintype.card (J → Z) := by
  have dis : (↑(univ : Finset (J ↪ X)) : Set (J ↪ X)).PairwiseDisjoint (words R) := by
    intro a _ b _ diff
    apply Finset.disjoint_left.mpr
    intro f ha hb
    apply diff
    ext j
    exact uniq (f j) (a j) (b j) ((mem_filter.mp ha).2 j) ((mem_filter.mp hb).2 j)
  rw [← card_biUnion dis]
  exact card_le_univ _

noncomputable def hits (R : X → Z → Prop) (c : X → Z) : Finset (J ↪ X) :=
  univ.filter fun a => ∀ j, R (a j) (c (a j))

omit [Fintype Z] in
theorem manyOrders (R : X → Z → Prop) (c : X → Z)
    (h : (hits (J := J) R c).Nonempty) :
    (Fintype.card J).factorial ≤ (hits (J := J) R c).card := by
  obtain ⟨a,ha⟩ := h
  let f (p : Equiv.Perm J) := p.toEmbedding.trans a
  have inj : Function.Injective f := by
    intro p q eq
    ext i
    exact a.injective (congrArg (fun e : J ↪ X => e i) eq)
  have sub : univ.image f ⊆ hits R c := by
    intro b hb
    obtain ⟨p,_,rfl⟩ := mem_image.mp hb
    exact mem_filter.mpr ⟨mem_univ _, fun j => (mem_filter.mp ha).2 (p j)⟩
  simpa only [card_image_of_injective _ inj, card_univ, Fintype.card_perm] using
    card_le_card sub

/-- Exact tail bound. On each ordered tuple of distinct labels,
    its marker tuple is uniform for the event specified by R. -/
theorem tail (R : X → Z → Prop) (c : W → X → Z)
    (uniq : ∀ z x y, R x z → R y z → x = y)
    (uniform : ∀ a : J ↪ X,
      Fintype.card (J → Z) * (univ.filter fun w => a ∈ hits R (c w)).card =
      Fintype.card W * (words R a).card)
    [Nonempty Z] :
    (univ.filter fun w => (hits (J := J) R (c w)).Nonempty).card *
        (Fintype.card J).factorial ≤ Fintype.card W := by
  let bad := univ.filter fun w => (hits (J := J) R (c w)).Nonempty
  have h : bad.card * (Fintype.card J).factorial ≤
      ∑ w : W, (hits (J := J) R (c w)).card := by
    calc
      _ = ∑ _w ∈ bad, (Fintype.card J).factorial := by simp
      _ ≤ ∑ w ∈ bad, (hits (J := J) R (c w)).card :=
        sum_le_sum fun w hw => manyOrders R (c w) (mem_filter.mp hw).2
      _ ≤ _ := sum_le_sum_of_subset (subset_univ bad)
  have swap : (∑ w : W, (hits (J := J) R (c w)).card) =
      ∑ a : J ↪ X, (univ.filter fun w => a ∈ hits R (c w)).card := by
    simp only [Finset.card_filter]
    rw [Finset.sum_comm]
    simp
  apply h.trans
  rw [swap]
  apply Nat.le_of_mul_le_mul_left _ (Fintype.card_pos (α := J → Z))
  rw [mul_sum]
  simp_rw [uniform]
  rw [← mul_sum, mul_comm (Fintype.card (J → Z))]
  exact Nat.mul_le_mul_left _ (disjointWords R uniq)

#print axioms hitUnique
#print axioms disjointWords
#print axioms manyOrders
#print axioms tail
end LayerIncidence
