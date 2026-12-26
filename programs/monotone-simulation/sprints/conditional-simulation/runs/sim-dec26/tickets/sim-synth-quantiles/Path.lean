import Std

/- Steps are indexed from zero. There is one link i from X i to X (i+1).
   Internal cut i+1 is restricted only by its implication on that link. -/
namespace Directed

variable {W : Type} (X : Nat → W → Prop) (L : Nat → W → W → Prop)

def reach : Nat → W → Prop
  | 0, x => X 0 x
  | i + 1, y => X (i+1) y ∧ ∃ x, reach i x ∧ L i x y

theorem allowed {i : Nat} {x : W} (h : reach X L i x) : X i x := by
  cases i with
  | zero => exact h
  | succ j => exact h.1

/-- Least upward extension of the reached set at the previous position. -/
def test : Nat → W → Prop
  | 0, _ => True
  | i+1, y => ∃ x, reach X L i x ∧ L i x y

theorem agree (i : Nat) (x : W) (h : X i x) :
    test X L i x ↔ reach X L i x := by
  cases i with
  | zero => exact ⟨fun _ => h, fun _ => trivial⟩
  | succ j => exact ⟨fun h' => ⟨h,h'⟩, And.right⟩

theorem step (diag : ∀ i x, X i x → L i x x) (i : Nat) (x : W)
    (hx : X i x) (h : test X L i x) : test X L (i+1) x :=
  ⟨x, (agree X L i x hx).mp h, diag i x hx⟩

theorem extendsLink (trans : ∀ i x y z, L i x y → L i y z → L i x z)
    (i : Nat) (x y : W) (xy : L i x y) (h : test X L (i+1) x) :
    test X L (i+1) y := by
  obtain ⟨z, before, zx⟩ := h
  exact ⟨z, before, trans i z x y zx xy⟩

theorem obstruction (C : Nat → W → Prop) (t : Nat)
    (first : ∀ x, C 0 x) (last : ∀ x, ¬ C (t+1) x)
    (chain : ∀ i, i ≤ t → ∀ x, X i x → C i x → C (i+1) x)
    (link : ∀ i, i < t → ∀ x y, X i x → X (i+1) y →
      L i x y → C (i+1) x → C (i+1) y) :
    ∀ x, ¬ reach X L t x := by
  have aux (i : Nat) (hi : i ≤ t) (x : W) (h : reach X L i x) : C i x := by
    induction i generalizing x with
    | zero => exact first x
    | succ i ih =>
      obtain ⟨hx,y,hy,hlink⟩ := h
      have yp := allowed X L hy
      exact link i hi y x yp hx hlink
        (chain i (by omega) y yp (ih (by omega) y hy))
  intro x h
  exact last x (chain t (by omega) x (allowed X L h) (aux t (by omega) x h))

/-- The two possible band comparisons used in the construction. -/
def cmp (strict : Bool) (b u : W → Nat) (yes : W → Prop) (x y : W) : Prop :=
  u x ≤ u y ∧ (b x < b y ∨ (b x = b y ∧ (strict = false ∨ yes y)))

theorem transCmp (strict : Bool) (b u : W → Nat) (yes : W → Prop)
    {x y z : W} (h : cmp strict b u yes x y) (g : cmp strict b u yes y z) :
    cmp strict b u yes x z := by
  refine ⟨Nat.le_trans h.1 g.1, ?_⟩
  rcases h.2 with h' | ⟨h',_⟩ <;> rcases g.2 with g' | ⟨g',hz⟩
  · exact .inl (by omega)
  · exact .inl (by omega)
  · exact .inl (by omega)
  · exact .inr ⟨h'.trans g',hz⟩

#print axioms agree
#print axioms step
#print axioms extendsLink
#print axioms obstruction
#print axioms transCmp
end Directed
