import Std

namespace Rectangle

/- Old and requested matchings between the two endpoint sets of
   one complete record class. No finiteness hypothesis is needed. -/
structure Pairing (A B : Type) where
  f : A → B
  g : B → A
  gf : ∀ a, g (f a) = a
  fg : ∀ b, f (g b) = b

variable {A B D V C : Type}

/-- A colour reserved for an active neighbour cannot also receive a
    witness from the centre, except on that same pair. -/
theorem quiet (c : V → C) (edge msg : V → V → Prop)
    (apart : ∀ x y z, edge x y → msg x z → c y = c z → y = z)
    (x y a b : V) (xb : edge x b) (ya : edge y a)
    (cb : c b = c y) (ca : c a = c x) (by' : b ≠ y) (ax : a ≠ x) :
    ¬msg x y ∧ ¬msg y x :=
  ⟨fun h => by' (apart x b y xb h cb), fun h => ax (apart y a x ya h ca)⟩

def AtLeast (k : Nat) (p : V → Prop) :=
  ∃ w : Fin k → V, (∀ i j, w i = w j → i = j) ∧ ∀ i, p (w i)

theorem transport {p q : V → Prop} (k : Nat) (b : Pairing V V)
    (test : ∀ v, p v ↔ q (b.f v)) : AtLeast k p ↔ AtLeast k q := by
  constructor
  · rintro ⟨w,h,g⟩
    refine ⟨fun i => b.f (w i), ?_, fun i => (test _).mp (g i)⟩
    intro i j e
    exact h i j ((b.gf _).symm.trans ((congrArg b.g e).trans (b.gf _)))
  · rintro ⟨w,h,g⟩
    refine ⟨fun i => b.g (w i), ?_, ?_⟩
    · intro i j e
      exact h i j ((b.fg _).symm.trans ((congrArg b.f e).trans (b.fg _)))
    · intro i
      apply (test _).mpr
      rw [b.fg]
      exact g i

variable (old req : Pairing A B) (d : A → B → D)

/-- Permute entire columns. Each entry is a diagram in both directions. -/
def columns : Pairing B B where
  f y := old.f (req.g y)
  g y := req.f (old.g y)
  gf y := by rw [old.gf, req.fg]
  fg y := by rw [req.gf, old.fg]

def rows : Pairing A A where
  f x := old.g (req.f x)
  g x := req.g (old.f x)
  gf x := by rw [old.fg, req.gf]
  fg x := by rw [req.fg, old.gf]

def copy (x : A) (y : B) : D := d x ((columns old req).f y)

/-- Every pair test has the same multiplicity in each row. -/
theorem row_counts (P : D → Prop) (k : Nat) (x : A) :
    AtLeast k (fun y => P (copy old req d x y)) ↔ AtLeast k (fun y => P (d x y)) :=
  transport k (columns old req) (fun _ => Iff.rfl)

/-- Covers active status, each direction of a carried successor, and
    each witness bit in either direction. An ordinary bit allowed on
    a silent pair need not have this support. -/
theorem support (P : D → Prop) (onEdge : Prop)
    (h : ∀ x y, P (d x y) ↔ old.f x = y ∧ onEdge) (x : A) (y : B) :
    P (copy old req d x y) ↔ req.f x = y ∧ onEdge := by
  change P (d x (old.f (req.g y))) ↔ _
  rw [h]
  constructor
  · rintro ⟨e,t⟩
    have a : x = req.g y :=
      (old.gf _).symm.trans ((congrArg old.g e).trans (old.gf _))
    exact ⟨by rw [a, req.fg], t⟩
  · rintro ⟨e,t⟩
    exact ⟨by rw [← e, req.gf], t⟩

theorem column_counts (P : D → Prop) (onEdge : Prop)
    (h : ∀ x y, P (d x y) ↔ old.f x = y ∧ onEdge) (k : Nat) (y : B) :
    AtLeast k (fun x => P (copy old req d x y)) ↔ AtLeast k (fun x => P (d x y)) := by
  apply transport k (rows old req)
  intro x
  change P (copy old req d x y) ↔ P (d (old.g (req.f x)) y)
  rw [support old req d P onEdge h, h, old.fg]

theorem allowed (P : D → Prop) (h : ∀ x y, P (d x y)) (x : A) (y : B) :
    P (copy old req d x y) := h _ _

#print axioms quiet
#print axioms row_counts
#print axioms support
#print axioms column_counts
#print axioms allowed
end Rectangle
