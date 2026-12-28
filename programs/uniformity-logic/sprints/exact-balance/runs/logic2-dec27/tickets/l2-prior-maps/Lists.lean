import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-!
Zero-error list recovery. Count the labels in a box, retaining multiple
labels even if their entire vectors agree.
-/

namespace MapLists
open Finset
variable {X Y I : Type*} [DecidableEq Y]

def boxes (g : I → X → Y) (U : Finset X) (d l : ℕ) : Prop :=
  ∀ A : I → Finset Y, (∀ i, (A i).card ≤ l) →
  ∀ T ⊆ U, (∀ x ∈ T, ∀ i, g i x ∈ A i) → T.card < d

theorem criterion (g : I → X → Y) (U : Finset X) (d l : ℕ) :
    boxes g U d l ↔ ∀ T ⊆ U, T.card = d → ∃ i, l < (T.image (g i)).card := by
  constructor
  · intro h T ht he
    by_contra no
    have bound : ∀ i, (T.image (g i)).card ≤ l :=
      fun i => Nat.le_of_not_lt (fun hr => no ⟨i, hr⟩)
    have := h (fun i => T.image (g i)) bound T ht
      (fun _ hx _ => mem_image_of_mem _ hx)
    omega
  · intro h A ha T ht inside
    by_contra no
    obtain ⟨S, hs, he⟩ := exists_subset_card_eq (Nat.le_of_not_lt no)
    obtain ⟨i, hi⟩ := h S (hs.trans ht) he
    have sub : S.image (g i) ⊆ A i := image_subset_iff.mpr
      (fun x hx => inside x (hs hx) i)
    exact Nat.not_lt_of_ge ((card_le_card sub).trans (ha i)) hi

def load (T : Finset X) (f : X → Y) (y : Y) : ℕ :=
  (T.filter fun x => f x = y).card

def peers (T : Finset X) (f : X → Y) : ℕ :=
  ∑ y ∈ T.image f, if 2 ≤ load T f y then load T f y else 0

theorem loss (T : Finset X) (f : X → Y) :
    T.card - (T.image f).card ≤ peers T f ∧
    peers T f ≤ 2 * (T.card - (T.image f).card) := by
  have total : ∑ y ∈ T.image f, load T f y = T.card := by
    have hf : T.filter (fun i => f i ∈ T.image f) = T :=
      filter_true_of_mem fun _ hx => mem_image_of_mem _ hx
    unfold load
    rw [sum_card_fiberwise_eq_card_filter, hf]
  have pos : ∀ y ∈ T.image f, 1 ≤ load T f y := by
    intro y hy
    obtain ⟨x, hx, rfl⟩ := mem_image.mp hy
    exact card_pos.mpr ⟨x, mem_filter.mpr ⟨hx, rfl⟩⟩
  let a := fun y => if 2 ≤ load T f y then load T f y else 0
  have lower : ∑ y ∈ T.image f, load T f y ≤ ∑ y ∈ T.image f, (a y + 1) := by
    apply sum_le_sum
    intro y _
    unfold a
    split <;> omega
  have upper : ∑ y ∈ T.image f, (a y + 2) ≤ ∑ y ∈ T.image f, 2 * load T f y := by
    apply sum_le_sum
    intro y hy
    have := pos y hy
    unfold a
    split <;> omega
  simp only [total, sum_add_distrib, sum_const, Nat.nsmul_eq_mul, Nat.mul_one,
    ← mul_sum] at lower upper
  change T.card - (T.image f).card ≤ ∑ y ∈ T.image f, a y ∧
    ∑ y ∈ T.image f, a y ≤ 2 * (T.card - (T.image f).card)
  omega

theorem sufficient (g : I → X → Y) (U : Finset X) (d s : ℕ)
    (box : boxes g U d (d-s/2-1)) (T : Finset X) (ht : T ⊆ U) (he : T.card = d) :
    ∃ i, peers T (g i) ≤ s := by
  obtain ⟨i, hi⟩ := (criterion ..).mp box T ht he
  refine ⟨i, ?_⟩
  have := (loss T (g i)).2
  omega

theorem necessary (g : I → X → Y) (U : Finset X) (d s : ℕ) (hs : s < d)
    (good : ∀ T ⊆ U, T.card = d → ∃ i, peers T (g i) ≤ s) :
    boxes g U d (d-s-1) := by
  apply (criterion ..).mpr
  intro T ht he
  obtain ⟨i, hi⟩ := good T ht he
  refine ⟨i, ?_⟩
  have := (loss T (g i)).1
  omega

#print axioms criterion
#print axioms loss
#print axioms sufficient
#print axioms necessary
end MapLists
