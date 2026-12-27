import Mathlib.Order.Monotone.Basic
import Mathlib.Order.WellFounded
import Mathlib.Data.Fin.Basic

/-! A causal feedback interface yields one nonincidence rectangle
    per regional output and realized incoming transcript. -/
namespace RegionalInterface

variable {Z X Y : Type} {m : ℕ} {F : Fin m → Type}
  [∀ i, Preorder (F i)]

/-- f uses the exterior x and earlier regional signals. The point and
    column being compared both use exactly the same exterior x. -/
theorem reversal (p : (i : Fin m) → Z → F i → Prop)
    (f : (i : Fin m) → X → Z → F i)
    (a b : Z) (x : X)
    (pos : ∀ i z, Monotone (p i z))
    (causal : ∀ i, (∀ j : Fin m, j < i →
      p j a (f j x a) → p j b (f j x b)) → f i x a ≤ f i x b)
    (out : (Fin m → Prop) → Prop) (mono : Monotone out)
    (yes : out (fun i => p i a (f i x a)))
    (no : ¬ out (fun i => p i b (f i x b))) :
    ∃ i, p i a (f i x a) ∧ ¬ p i b (f i x a) := by
  by_contra bad
  apply no
  apply mono _ yes
  intro i
  change p i a (f i x a) → p i b (f i x b)
  have wf : WellFounded ((· < ·) : Fin m → Fin m → Prop) :=
    InvImage.wf Fin.val Nat.lt_wfRel.wf
  induction i using wf.induction with
  | h i ih =>
    intro hi
    have hb : p i b (f i x a) := by
      by_contra h
      exact bad ⟨i, hi, h⟩
    exact pos i b (causal i ih) hb

/-- Incidences have a comparable variant. On a nonincidence the receiver
    accepts the point and rejects the column. These are the only semantic
    hypotheses needed. -/
theorem rectangles [Preorder Z] (inc : X → Y → Prop) (a : X → Z) (b : Y → Z)
    (p : (i : Fin m) → Z → F i → Prop) (f : (i : Fin m) → X → Z → F i)
    (pos : ∀ i z, Monotone (p i z))
    (localPos : ∀ i u, Monotone (fun z => p i z u))
    (variant : ∀ x y, inc x y → ∃ z, z ≤ b y ∧
      ∀ i u, p i (a x) u → p i z u)
    (causal : ∀ x y i, (∀ j : Fin m, j < i →
      p j (a x) (f j x (a x)) → p j (b y) (f j x (b y))) →
      f i x (a x) ≤ f i x (b y))
    (out : X → (Fin m → Prop) → Prop) (mono : ∀ x, Monotone (out x))
    (yes : ∀ x, out x (fun i => p i (a x) (f i x (a x))))
    (no : ∀ x y, ¬ inc x y → ¬ out x (fun i => p i (b y) (f i x (b y))))
    (x : X) (y : Y) :
    ¬ inc x y ↔ ∃ i u, (∃ z, f i z (a z) = u) ∧
      p i (a x) u ∧ ¬ p i (b y) u := by
  constructor
  · intro hn
    obtain ⟨i, h⟩ := reversal p f (a x) (b y) x pos (causal x y)
      (out x) (mono x) (yes x) (no x y hn)
    exact ⟨i, f i x (a x), ⟨x, rfl⟩, h⟩
  · rintro ⟨i, u, _, hi, hj⟩ h
    obtain ⟨z, hz, he⟩ := variant x y h
    exact hj (localPos i u hz (he i u hi))

#print axioms reversal
#print axioms rectangles

end RegionalInterface
