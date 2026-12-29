import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Sigma
import Mathlib.Data.Fintype.Prod
import Mathlib.Order.Lattice

namespace Interleaved

/-- Each retained test takes one of the two endpoint values on the
coordinatewise join and meet, with the choice allowed to vary by test. -/
theorem fiber {X I V : Type} [Lattice X] (f : I → X → V) (target : I → V)
    (x y : X)
    (hx : ∀ i, f i x = target i) (hy : ∀ i, f i y = target i)
    (h : ∀ i, (f i (x ⊔ y) = f i x ∨ f i (x ⊔ y) = f i y) ∧
              (f i (x ⊓ y) = f i x ∨ f i (x ⊓ y) = f i y)) :
    (∀ i, f i (x ⊔ y) = target i) ∧ (∀ i, f i (x ⊓ y) = target i) := by
  constructor
  · intro i
    rcases (h i).1 with h₁ | h₂
    · exact h₁.trans (hx i)
    · exact h₂.trans (hy i)
  · intro i
    rcases (h i).2 with h₁ | h₂
    · exact h₁.trans (hx i)
    · exact h₂.trans (hy i)

/-- The endpoint property for a test depending on one coordinate in a slab. -/
theorem endpoints {I A V : Type} [LinearOrder A] (i : I) (g : A → V)
    (x y : I → A) :
    (g ((x ⊔ y) i) = g (x i) ∨ g ((x ⊔ y) i) = g (y i)) ∧
    (g ((x ⊓ y) i) = g (x i) ∨ g ((x ⊓ y) i) = g (y i)) := by
  change (g (x i ⊔ y i) = _ ∨ g (x i ⊔ y i) = _) ∧
    (g (x i ⊓ y i) = _ ∨ g (x i ⊓ y i) = _)
  rcases le_total (x i) (y i) with h | h
  · exact ⟨Or.inr (congrArg g (sup_eq_right.mpr h)),
           Or.inl (congrArg g (inf_eq_left.mpr h))⟩
  · exact ⟨Or.inl (congrArg g (sup_eq_left.mpr h)),
           Or.inr (congrArg g (inf_eq_right.mpr h))⟩

variable {X G J : Type} [Lattice X]

/-- G indexes the good points. Slab counts depend on the bin.
The retained predicate means agreement with the retained digits including the split.
There is no restriction on later digits beyond monotonicity of p. -/
theorem grid [Fintype G] [Fintype J] (S : J → Type) [∀ j, Fintype (S j)]
    (p : X → ℕ) (mono : Monotone p) (lo hi : J → ℕ)
    (pt : G → X) (inj : Function.Injective pt) (bin : G → J) (side : G → Bool)
    (slab : (j : J) → X → S j) (retained : J → Bool → X → Prop)
    (member : ∀ g, lo (bin g) ≤ p (pt g) ∧ p (pt g) ≤ hi (bin g))
    (good : ∀ g x, (pt g ≤ x ∨ x ≤ pt g) →
      lo (bin g) ≤ p x → p x ≤ hi (bin g) → pt g = x)
    (keep : ∀ g, retained (bin g) (side g) (pt g))
    (closed : ∀ j b x y, slab j x = slab j y →
      retained j b x → retained j b y →
      retained j b (x ⊔ y) ∧ retained j b (x ⊓ y))
    (lower : ∀ j x, retained j false x → p x ≤ hi j)
    (upper : ∀ j x, retained j true x → lo j ≤ p x) :
    Fintype.card G ≤ ∑ j, 2 * Fintype.card (S j) := by
  let code : G → Σ j, Bool × S j := fun g =>
    ⟨bin g, side g, slab (bin g) (pt g)⟩
  have inject : Function.Injective code := by
    intro g h eq
    have ej : bin g = bin h := congrArg Sigma.fst eq
    have et : (side g, slab (bin g) (pt g)) = (side h, slab (bin g) (pt h)) := by
      dsimp [code] at eq
      rw [← ej] at eq
      exact eq_of_heq (Sigma.mk.inj eq).2
    have es : side g = side h := congrArg Prod.fst et
    have same : slab (bin g) (pt g) = slab (bin g) (pt h) := congrArg Prod.snd et
    have kh : retained (bin g) (side g) (pt h) := by rw [ej, es]; exact keep h
    have ck := closed _ _ _ _ same (keep g) kh
    apply inj
    cases e : side g with
    | false =>
      rw [e] at ck
      have top := lower _ _ ck.1
      have eqg := good g (pt g ⊔ pt h) (Or.inl le_sup_left)
        ((member g).1.trans (mono le_sup_left)) top
      rw [ej] at top
      exact eqg.trans (good h _ (Or.inl le_sup_right)
        ((member h).1.trans (mono le_sup_right)) top).symm
    | true =>
      rw [e] at ck
      have bot := upper _ _ ck.2
      have eqg := good g (pt g ⊓ pt h) (Or.inr inf_le_left)
        bot ((mono inf_le_left).trans (member g).2)
      rw [ej] at bot
      exact eqg.trans (good h _ (Or.inr inf_le_right)
        bot ((mono inf_le_right).trans (member h).2)).symm
  simpa only [Fintype.card_sigma, Fintype.card_prod, Fintype.card_bool] using
    Fintype.card_le_of_injective code inject

#print axioms fiber
#print axioms endpoints
#print axioms grid

end Interleaved
