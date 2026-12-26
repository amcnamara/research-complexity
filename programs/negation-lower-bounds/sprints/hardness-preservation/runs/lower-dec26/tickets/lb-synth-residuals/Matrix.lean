import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/- A product restricted to a weight slice need not be a product.
   Within one weight class, row and column projections can be crossed.
   The same cross condition can come directly from residual implications. -/
namespace ResidualMatrix

variable {A B : Type}

theorem sliceCross {a : A → Prop} {b : B → Prop}
    {wa : A → ℕ} {wb : B → ℕ} {p : ℕ} {accept : A → B → Prop}
    (sound : ∀ x y, a x → b y → wa x + wb y = p → accept x y)
    {x x' : A} {y : B} (hx : a x) (hy : b y) (eq : wa x = wa x')
    (onSlice : wa x' + wb y = p) : accept x y :=
  sound x y hx hy (eq.symm ▸ onSlice)

variable {I X W Z : Type} [DecidableEq W]

/-- The type W may include inadmissible words. Only the row projection is restricted. -/
theorem smallSide (S : Finset X) (a b : X → W) (allowed : W → Prop)
    (mark : W → W → Prop) (R : ℕ)
    (good : ∀ x ∈ S, allowed (a x))
    (hit : ∀ A B : Finset W, (∀ u ∈ A, allowed u) →
      R ≤ A.card → R ≤ B.card → ∃ u ∈ A, ∃ v ∈ B, mark u v)
    (cross : ∀ x ∈ S, ∀ y ∈ S, ¬ mark (a x) (b y)) :
    (S.image a).card < R ∨ (S.image b).card < R := by
  by_cases h : (S.image a).card < R
  · exact Or.inl h
  right
  refine lt_of_not_ge fun hb => ?_
  have ok : ∀ u ∈ S.image a, allowed u := by
    intro u hu
    obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp hu
    exact good x hx
  obtain ⟨u, hu, v, hv, hm⟩ := hit _ _ ok (le_of_not_gt h) hb
  obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp hu
  obtain ⟨y, hy, rfl⟩ := Finset.mem_image.mp hv
  exact cross x hx y hy hm

/-- Choose a small side independently in every pair. No independence
    of the words in the finite set is required for this cardinal bound. -/
theorem selectedWords [Fintype I] [DecidableEq I]
    (S : Finset X) (a b : I → X → W) (ctx : I → X → Z) (t : I → Z)
    (allowed : W → Prop) (mark : Z → W → W → Prop) (R : ℕ)
    (good : ∀ i, ∀ x ∈ S, allowed (a i x))
    (hit : ∀ z, ∀ A B : Finset W, (∀ u ∈ A, allowed u) →
      R ≤ A.card → R ≤ B.card → ∃ u ∈ A, ∃ v ∈ B, mark z u v)
    (fixed : ∀ i, ∀ y ∈ S, ctx i y = t i)
    (cross : ∀ i, ∀ x ∈ S, ∀ y ∈ S, ¬ mark (ctx i y) (a i x) (b i y)) :
    ∃ useRaw : I → Bool,
      (S.image fun x => fun i => if useRaw i then a i x else b i x).card ≤
        (R - 1) ^ Fintype.card I := by
  classical
  have sides : ∀ i, (S.image (a i)).card < R ∨ (S.image (b i)).card < R := by
    intro i
    apply smallSide S (a i) (b i) allowed (mark (t i)) R (good i) (hit (t i))
    intro x hx y hy
    rw [← fixed i y hy]
    exact cross i x hx y hy
  let useRaw : I → Bool := fun i => decide ((S.image (a i)).card < R)
  let f : I → X → W := fun i => if useRaw i then a i else b i
  let choices : I → Finset W := fun i => S.image (f i)
  have small : ∀ i, (choices i).card ≤ R - 1 := by
    intro i
    have lt : (choices i).card < R := by
      by_cases ha : (S.image (a i)).card < R
      · simp [choices, f, useRaw, ha]
      · simpa [choices, f, useRaw, ha] using (sides i).resolve_left ha
    exact Nat.le_sub_one_of_lt lt
  refine ⟨useRaw, le_trans (Finset.card_le_card (t := Fintype.piFinset choices) ?_) ?_⟩
  · intro z hz
    obtain ⟨x, hx, rfl⟩ := Finset.mem_image.mp hz
    rw [Fintype.mem_piFinset]
    intro i
    simpa [choices, f, ite_apply] using Finset.mem_image_of_mem (f i) hx
  · rw [Fintype.card_piFinset]
    calc
      _ ≤ ∏ _i : I, (R - 1) := Finset.prod_le_prod
        (fun _ _ => Nat.zero_le _) (fun i _ => small i)
      _ = _ := by simp

#print axioms sliceCross
#print axioms smallSide
#print axioms selectedWords
end ResidualMatrix
