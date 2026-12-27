import Std

/- The local gate step and the exact box-union characterization.
   I indexes the variables of one fixed non-tautological clause.
   A row can carry extra information, and columns need only supply
   one table for each prescribed pattern of falsifying addresses. -/

namespace LiftCover

section Gate
variable {W : Type} (X Y : W → Prop)

/-- On an empty rectangle this specification is vacuous. -/
def separates (f : W → Prop) : Prop :=
  ∀ x y, X x → Y y → f x ∧ ¬f y

/-- Each child's separator may separate a larger rectangle. No disjointness,
    nesting, unique incoming edge or shared history is needed. -/
theorem binary_join (f g : W → Prop)
    (h : ∀ x y, X x → Y y → (f x ∧ ¬f y) ∨ (g x ∧ ¬g y)) :
    separates X Y f ∨ separates X Y g ∨
    separates X Y (fun w => f w ∧ g w) ∨ separates X Y (fun w => f w ∨ g w) := by
  have offF (miss : ¬∀ x, X x → g x) (y) (hy : Y y) : ¬f y := by
    intro fy
    apply miss
    intro x hx
    exact (h x y hx hy).elim (fun p => False.elim (p.2 fy)) And.left
  have offG (miss : ¬∀ x, X x → f x) (y) (hy : Y y) : ¬g y := by
    intro gy
    apply miss
    intro x hx
    exact (h x y hx hy).elim And.left (fun p => False.elim (p.2 gy))
  by_cases hf : ∀ x, X x → f x
  · by_cases hg : ∀ x, X x → g x
    · refine .inr (.inr (.inl ?_))
      intro x y hx hy
      exact ⟨⟨hf x hx, hg x hx⟩, fun q =>
        (h x y hx hy).elim (fun p => p.2 q.1) (fun p => p.2 q.2)⟩
    · exact .inl (fun x y hx hy => ⟨hf x hx, offF hg y hy⟩)
  · by_cases hg : ∀ x, X x → g x
    · exact .inr (.inl (fun x y hx hy => ⟨hg x hx, offG hf y hy⟩))
    · refine .inr (.inr (.inr ?_))
      intro x y hx hy
      exact ⟨(h x y hx hy).elim (fun p => .inl p.1) (fun p => .inr p.1),
        fun q => q.elim (offF hg y hy) (offG hf y hy)⟩

end Gate

section Boxes
variable {A B I M K : Type} {r : Nat}
variable (addr : A → I → M) (bad : B → I → M → Prop)

def inside (P : I → M → Prop) (t : I → M) : Prop := ∀ i, P i (t i)

def proj (X : A → Prop) (i : I) (u : M) : Prop := ∃ a, X a ∧ addr a i = u

/-- The active predicate allows fewer than r boxes, including none for an
    empty product. The budget counts labels and tolerates repeated entries. -/
def generates (D : K → I → M → Prop) (budget : Nat) : Prop :=
  ∀ P : I → M → Prop, ∃ (f : Fin budget → K) (active : Fin budget → Prop),
    ∀ t, inside P t ↔ ∃ j, active j ∧ inside (D (f j)) t

/-- Arbitrary local port maps with C fixed as their decoder. Each valid sink
    has a list of r ports covering the whole product. This forces a single
    box dictionary generating every product with the same budget. -/
theorem necessary (fullRows : ∀ t, ∃ a, addr a = t)
    (fullCols : ∀ P : I → M → Prop, ∃ b, ∀ i u, bad b i u ↔ P i u)
    (x : A → K → Prop) (y : B → K → Prop)
    (sound : ∀ k a b, x a k → ¬y b k → inside (bad b) (addr a))
    (refineSink : ∀ (X : A → Prop) (Y : B → Prop),
      (∀ a b, X a → Y b → inside (bad b) (addr a)) →
      ∃ f : Fin r → K, ∀ a b, X a → Y b → ∃ j, x a (f j) ∧ ¬y b (f j)) :
    generates (fun k => proj addr (fun a => x a k)) r := by
  intro P
  obtain ⟨b, hb⟩ := fullCols P
  obtain ⟨f, hf⟩ := refineSink (fun a => inside P (addr a)) (fun z => z = b)
    (by
      intro a z ha hz i
      change z = b at hz
      subst z
      exact (hb i _).mpr (ha i))
  refine ⟨f, fun j => ¬y b (f j), ?_⟩
  intro t
  constructor
  · intro ht
    obtain ⟨a, rfl⟩ := fullRows t
    obtain ⟨j, h, hn⟩ := hf a b ht rfl
    exact ⟨j, hn, fun _ => ⟨a, h, rfl⟩⟩
  · rintro ⟨j, hn, h⟩ i
    obtain ⟨a, ha, he⟩ := h i
    rw [← he]
    exact (hb i _).mp (sound (f j) a b ha hn i)

/-- The derived ports split on Alice alone after reaching the old sink.
    Each selected port then works for the whole column side. -/
theorem sufficient (D : K → I → M → Prop) (gen : generates D r)
    (X : A → Prop) (Y : B → Prop)
    (valid : ∀ a b, X a → Y b → inside (bad b) (addr a)) :
    ∃ f : Fin r → K, ∀ a, X a → ∃ j, inside (D (f j)) (addr a) ∧
      ∀ b, Y b → ∀ i u, D (f j) i u → bad b i u := by
  classical
  obtain ⟨f, active, hf⟩ := gen (proj addr X)
  refine ⟨f, ?_⟩
  intro a ha
  obtain ⟨j, hj, ht⟩ := (hf (addr a)).mp (fun _ => ⟨a, ha, rfl⟩)
  refine ⟨j, ht, ?_⟩
  intro b hb i u hu
  let t := fun l => if l = i then u else addr a l
  have mem : inside (D (f j)) t := by
    intro l
    by_cases h : l = i
    · subst l
      simpa [t] using hu
    · simpa [t, h] using ht l
  obtain ⟨a', ha', he⟩ := (hf t).mpr ⟨j, hj, mem⟩ i
  have e : addr a' i = u := by simpa [t] using he
  exact e ▸ valid a' b ha' hb i

end Boxes

#print axioms binary_join
#print axioms necessary
#print axioms sufficient

end LiftCover
