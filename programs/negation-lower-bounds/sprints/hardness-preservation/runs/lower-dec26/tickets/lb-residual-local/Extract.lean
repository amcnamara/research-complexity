import Std.Tactic

namespace LocalExtract

variable {X I : Type}

abbrev Bits (X : Type) := X → Prop
def sub (A B : Bits X) := ∀ x, A x → B x
def dropOne (A : Bits X) (x : X) : Bits X := fun y => A y ∧ y ≠ x

/-- A row predicate means existence of a witness of that type.
    R is the optional fixed background. A is minimal above R for all rows.
    K i is private to witness S i and lies outside R. -/
theorem extract (row : I → Bits X → Prop) (R A : Bits X) (S K : I → Bits X)
    (mono : ∀ i V W, sub V W → row i V → row i W)
    (minimal : ∀ x, A x → ¬R x → ¬∀ i, row i (dropOne A x))
    (valid : ∀ i, row i (S i))
    (inside : ∀ i, sub (S i) A)
    (own : ∀ i, sub (K i) (S i))
    (fresh : ∀ i x, K i x → ¬R x)
    (only : ∀ i j x, K i x → S j x → i = j)
    (W : Bits X) (below : sub W A)
    (pins : ∀ x, A x → (∀ j, ¬K j x) → W x) :
    (∃ i, row i W) ↔ ∃ i, sub (K i) W := by
  constructor
  · rintro ⟨i,pass⟩
    refine ⟨i,fun x hx => ?_⟩
    apply Classical.byContradiction
    intro absent
    apply minimal x (inside i x (own i x hx)) (fresh i x hx)
    intro j
    by_cases e : i = j
    · subst j
      refine mono i W _ (fun y hy => ⟨below y hy,?_⟩) pass
      exact fun h => absent (h ▸ hy)
    · refine mono j (S j) _ (fun y hy => ⟨inside j y hy,?_⟩) (valid j)
      exact fun h => e (only i j x hx (h ▸ hy))
  · rintro ⟨i,full⟩
    refine ⟨i,mono i (S i) W ?_ (valid i)⟩
    intro x hx
    by_cases p : K i x
    · exact full x p
    · apply pins x (inside i x hx)
      intro j hj
      exact p ((only j i x hj hx) ▸ hj)

/-- In the unmodified calculation an input is a base score, its score now
    and its actual answer. Erasing low leaves affects only answers. -/
structure Data where
  base : Nat
  now : Nat
  answer : Bool
  erased : Bool

def good (d : Data) :=
  d.base ≤ d.now ∧ d.answer.toNat ≤ d.now ∧
  d.erased.toNat ≤ d.answer.toNat ∧
  (d.base = d.now → d.answer.toNat ≤ d.erased.toNat)

def maj (a b c : Bool) : Bool := decide (2 ≤ a.toNat + b.toNat + c.toNat)

def join (x y z : Data) : Data :=
  ⟨x.base + y.base + z.base - 1, x.now + y.now + z.now - 1,
   maj x.answer y.answer z.answer, maj x.erased y.erased z.erased⟩

theorem maj_spec (x y z : Bool) :
    ((maj x y z).toNat = 1 ∧ 2 ≤ x.toNat + y.toNat + z.toNat) ∨
    ((maj x y z).toNat = 0 ∧ x.toNat + y.toNat + z.toNat < 2) := by
  cases x <;> cases y <;> cases z <;> decide

theorem step (x y z : Data) (hx : good x) (hy : good y) (hz : good z) :
    good (join x y z) := by
  have a := maj_spec x.answer y.answer z.answer
  have b := maj_spec x.erased y.erased z.erased
  unfold good at *
  simp only [join]
  omega

inductive Tree where
  | leaf (base score answer : Bool)
  | node (left right fresh : Tree)

def run : Tree → Data
  | .leaf b s a => ⟨b.toNat,s.toNat,a,b && a⟩
  | .node x y z => join (run x) (run y) (run z)

def allowed : Tree → Prop
  | .leaf b s a => (b = true → s = true) ∧ (a = true → s = true)
  | .node x y z => allowed x ∧ allowed y ∧ allowed z

theorem tree (T : Tree) (h : allowed T) : good (run T) := by
  induction T with
  | leaf b s a =>
    cases b <;> cases s <;> cases a <;> simp_all [good, allowed,run]
  | node x y z hx hy hz => exact step _ _ _ (hx h.1) (hy h.2.1) (hz h.2.2)

theorem eraseLow (T : Tree) (h : allowed T) (flat : (run T).base = (run T).now) :
    (run T).answer = (run T).erased := by
  obtain ⟨_,_,le,ge⟩ := tree T h
  specialize ge flat
  cases h₁ : (run T).answer <;> cases h₂ : (run T).erased <;>
    simp_all

#print axioms extract
#print axioms step
#print axioms tree
#print axioms eraseLow
end LocalExtract
