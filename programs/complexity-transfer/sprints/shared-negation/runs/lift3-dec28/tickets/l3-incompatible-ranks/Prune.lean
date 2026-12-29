import Mathlib.Data.Set.Lattice

namespace Prune
variable {P : Type}

def positive (R : Set (Set P)) (x : Set P) := ∃ r ∈ R, r ⊆ x

def applyFilter (allowed : P → Set P → Prop) (x : Set P) : Set P :=
  {p | p ∈ x ∧ allowed p x}

theorem below (allowed : P → Set P → Prop) (x : Set P) :
    applyFilter allowed x ⊆ x := fun _ h => h.1

theorem grows {allowed : P → Set P → Prop}
    (inc : ∀ p x y, x ⊆ y → allowed p x → allowed p y) :
    Monotone (applyFilter allowed) := by
  intro x y h p a
  exact ⟨h a.1, inc p x y h a.2⟩

theorem preserves {allowed : P → Set P → Prop} {R : Set (Set P)}
    (keep : ∀ r ∈ R, ∀ x, r ⊆ x → ∀ p ∈ r, allowed p x) (x : Set P) :
    positive R (applyFilter allowed x) ↔ positive R x := by
  constructor
  · rintro ⟨r,a,b⟩
    exact ⟨r,a,Set.Subset.trans b (below _ _)⟩
  · rintro ⟨r,a,b⟩
    exact ⟨r,a,fun p h => ⟨b h, keep r a x b p h⟩⟩

theorem negative (allowed : P → Set P → Prop) (V : Set (Set P))
    (down : ∀ x ∈ V, ∀ y, y ⊆ x → y ∈ V) (x : Set P) (bad : x ∈ V) :
    applyFilter allowed x ∈ V :=
  down x bad _ (below _ _)

/-- Monotonicity plus removal at the endpoint suffices on every
intermediate step, as soon as a row supports the retained subset. -/
theorem interval {f : Set P → Set P} (inc : Monotone f) {lo hi x : Set P}
    (fixed : lo ⊆ f lo) (trim : f hi ⊆ lo) (a : lo ⊆ x) (b : x ⊆ hi) :
    f x = lo :=
  Set.Subset.antisymm (Set.Subset.trans (inc b) trim) (Set.Subset.trans fixed (inc a))

/-- No chain length charge. The order allowing repeated terms
is exactly the form needed for the filtered chain. -/
theorem chains {I : Type} [Preorder I] {f : Set P → Set P}
    (inc : Monotone f) (R : Set (Set P))
    (stay : ∀ x, positive R x → positive R (f x))
    (x : I → Set P) (sorted : Monotone x) (pos : ∀ i, positive R (x i)) :
    Monotone (fun i => f (x i)) ∧ ∀ i, positive R (f (x i)) :=
  ⟨inc.comp sorted, fun i => stay _ (pos i)⟩

#print axioms below
#print axioms grows
#print axioms preserves
#print axioms negative
#print axioms interval
#print axioms chains
end Prune

namespace Prune
variable {P : Type}

/-- A stabilized result of several competing filters is constant
when one of them already drops all differences on an interval. -/
theorem overlap (h : Set P → Set P) (inc : Monotone h)
    (idem : ∀ y, h (h y) = h y) (lo hi : Set P)
    (ordered : lo ⊆ hi) (drops : h hi ⊆ lo) : h lo = h hi := by
  apply Set.Subset.antisymm (inc ordered)
  have le : h (h hi) ⊆ h lo := inc drops
  rwa [idem hi] at le

#print axioms overlap
end Prune
