import Std

/- Independent check of oriented answers on both subdivision diagrams.
   The connection to physical words is by an edge image, injective only
   where a vertex occurs in a pair. Invalid words need no chosen inverse. -/
namespace TwoCheck

/- Boolean boundary equations for a pair X -> Y, with old trace bits
   converted back to the unshifted flags. S always clears Y.U, so
   P's U equation is exactly X.U = Y.marker. -/
theorem arrival (u e b i z : Bool) :
    ((u && e) = false ∧ b = (u || e) ∧ z = u ∧ e = (b && i)) ↔
    (u = false ∧ e = false ∧ b = false ∧ z = false) ∨
    (u = true ∧ e = false ∧ b = true ∧ z = true ∧ i = false) ∨
    (u = false ∧ e = true ∧ b = true ∧ z = false ∧ i = true) := by
  cases u <;> cases e <;> cases b <;> cases i <;> cases z <;> decide

/-- The backward marker writer selects the only B copy that can launch. -/
theorem launch (b o t z zt : Bool) :
    (t = (b && o) ∧ b = t ∧ z = (t && zt)) ↔
    (b = false ∧ t = false ∧ z = false) ∨
    (b = true ∧ t = true ∧ o = true ∧ z = zt) := by
  cases b <;> cases o <;> cases t <;> cases z <;> cases zt <;> decide

#print axioms arrival
#print axioms launch

variable {X Y W : Type}

def hasOut (E : X → X → Prop) (x : X) := ∃ y, E x y
def hasIn (E : X → X → Prop) (y : X) := ∃ x, E x y
def used (E : X → X → Prop) (x : X) := hasOut E x ∨ hasIn E x

/-- The true direction requests a source, the false direction a sink. -/
def answer (E : X → X → Prop) (s : X) (b : Bool) (x : X) :=
  x ≠ s ∧ (if b then hasOut E x ∧ ¬hasIn E x else hasIn E x ∧ ¬hasOut E x)

def exactImage (E : X → X → Prop) (s : X) (A : Y → Y → Prop) (a : Y) (encode : X → Y) :=
  ∀ b y, answer A a b y ↔ ∃ x, answer E s b x ∧ y = encode x

inductive Place (X : Type) where
  | blank
  | root
  | hub (x : X) (marked : Bool)
  | left (x : X) (length : Nat)
  | right (y : X) (length : Nat)

open Place

section Diagram

variable [DecidableEq X]

/-- With pad=false this is the interface, and with pad=true this is the
    second stage. Length zero denotes an empty secondary register. -/
inductive step (E : X → X → Prop) (s : X) (d : Nat) (pad : Bool) :
    Place X → Place X → Prop where
  | loop (p : pad = true) : step E s d pad blank blank
  | attach (p : pad = true) : step E s d pad root (hub s true)
  | launch {x y} (e : E x y) :
      step E s d pad (hub x (pad && decide (x = s))) (left x 0)
  | grow {x y k} (e : E x y) (lt : k < d) :
      step E s d pad (left x k) (left x (k+1))
  | cross {x y} (e : E x y) : step E s d pad (left x d) (right y d)
  | shrink {x y k} (e : E x y) (lt : k < d) :
      step E s d pad (right y (k+1)) (right y k)
  | arrive {x y} (e : E x y) : step E s d pad (right y 0) (hub y false)

def origin (s : X) (pad : Bool) : Place X := if pad then root else hub s false

variable (E : X → X → Prop) (s : X) (d : Nat) (pad : Bool)

private theorem leftOut (x : X) (k : Nat) :
    hasOut (step E s d pad) (left x k) ↔ k ≤ d ∧ hasOut E x := by
  constructor
  · rintro ⟨_, h⟩
    cases h with
    | grow e lt => exact ⟨Nat.le_of_lt lt, _, e⟩
    | cross e => exact ⟨Nat.le_refl _, _, e⟩
  · rintro ⟨le, y, e⟩
    rcases Nat.lt_or_eq_of_le le with lt | eq
    · exact ⟨_, .grow e lt⟩
    · subst k; exact ⟨_, .cross e⟩

private theorem leftIn (x : X) (k : Nat) :
    hasIn (step E s d pad) (left x k) ↔ k ≤ d ∧ hasOut E x := by
  constructor
  · rintro ⟨_, h⟩
    cases h with
    | launch e => exact ⟨Nat.zero_le _, _, e⟩
    | grow e lt => exact ⟨lt, _, e⟩
  · rintro ⟨le, y, e⟩
    cases k with
    | zero => exact ⟨_, .launch e⟩
    | succ j => exact ⟨_, .grow e le⟩

private theorem rightOut (y : X) (k : Nat) :
    hasOut (step E s d pad) (right y k) ↔ k ≤ d ∧ hasIn E y := by
  constructor
  · rintro ⟨_, h⟩
    cases h with
    | arrive e => exact ⟨Nat.zero_le _, _, e⟩
    | shrink e lt => exact ⟨lt, _, e⟩
  · rintro ⟨le, x, e⟩
    cases k with
    | zero => exact ⟨_, .arrive e⟩
    | succ j => exact ⟨_, .shrink e le⟩

private theorem rightIn (y : X) (k : Nat) :
    hasIn (step E s d pad) (right y k) ↔ k ≤ d ∧ hasIn E y := by
  constructor
  · rintro ⟨_, h⟩
    cases h with
    | shrink e lt => exact ⟨Nat.le_of_lt lt, _, e⟩
    | cross e => exact ⟨Nat.le_refl _, _, e⟩
  · rintro ⟨le, x, e⟩
    rcases Nat.lt_or_eq_of_le le with lt | eq
    · exact ⟨_, .shrink e lt⟩
    · subst k; exact ⟨_, .cross e⟩

theorem hubOut (x : X) (m : Bool) :
    hasOut (step E s d pad) (hub x m) ↔
      m = (pad && decide (x = s)) ∧ hasOut E x := by
  constructor
  · rintro ⟨_, h⟩
    cases h with
    | launch e => exact ⟨rfl, _, e⟩
  · rintro ⟨rfl, y, e⟩
    exact ⟨_, .launch e⟩

theorem hubIn (x : X) (m : Bool) :
    hasIn (step E s d pad) (hub x m) ↔
      (pad = true ∧ x = s ∧ m = true) ∨ (m = false ∧ hasIn E x) := by
  constructor
  · rintro ⟨_, h⟩
    cases h with
    | attach p => exact Or.inl ⟨p, rfl, rfl⟩
    | arrive e => exact Or.inr ⟨rfl, _, e⟩
  · rintro (⟨p, rfl, rfl⟩ | ⟨rfl, y, e⟩)
    · exact ⟨_, .attach p⟩
    · exact ⟨_, .arrive e⟩

theorem originUsed (out : hasOut E s) : used (step E s d pad) (origin s pad) := by
  left
  cases pad with
  | true => exact ⟨_, .attach rfl⟩
  | false => exact (hubOut E s d false s false).mpr ⟨rfl, out⟩

theorem subdivision (out : hasOut E s) (inc : ¬hasIn E s) :
    exactImage E s (step E s d pad) (origin s pad) (fun x => hub x false) := by
  intro b pos
  cases pos with
  | blank =>
    have h : hasOut (step E s d pad) blank ↔ hasIn (step E s d pad) blank := by
      constructor <;> rintro ⟨_,e⟩ <;> cases e with
      | loop p => exact ⟨_, .loop p⟩
    simp [answer, h]
  | root =>
    cases pad with
    | true => simp [origin, answer]
    | false =>
      have a : ¬hasOut (step E s d false) root := by
        rintro ⟨_, e⟩; cases e with
        | attach p => contradiction
      have c : ¬hasIn (step E s d false) root := by rintro ⟨_, e⟩; cases e
      simp [answer, a, c]
  | left x k => simp [answer, leftOut, leftIn]
  | right y k => simp [answer, rightIn, rightOut]
  | hub x m =>
    by_cases h : x = s
    · subst x
      cases pad <;> cases m <;> simp [answer, hubOut, hubIn, origin, out, inc]
    · cases pad <;> cases m <;> simp [answer, hubOut, hubIn, origin, h]

#print axioms subdivision

end Diagram

/-- The physical edge set is exactly the image of the diagram. Distinct
    vertices must be distinguishable only when both have some incidence. -/
structure Realizes (E : X → X → Prop) (A : Y → Y → Prop) (put : X → Y) : Prop where
  pairs : ∀ y z, A y z ↔ ∃ x w, E x w ∧ y = put x ∧ z = put w
  distinct : ∀ x w, used E x → used E w → put x = put w → x = w

section Image
variable {E : X → X → Prop} {A : Y → Y → Prop} {B : W → W → Prop}
variable {put : X → Y} {next : Y → W} {s : X} {a : Y} {t : W}

theorem Realizes.out (r : Realizes E A put) (x : X) (hx : used E x) :
    hasOut A (put x) ↔ hasOut E x := by
  constructor
  · rintro ⟨z, edge⟩
    obtain ⟨w,v,e,eq,_⟩ := (r.pairs _ _).mp edge
    have := r.distinct x w hx (Or.inl ⟨_, e⟩) eq
    exact this.symm ▸ (show hasOut E w from ⟨v, e⟩)
  · rintro ⟨v,e⟩
    exact ⟨put v, (r.pairs _ _).mpr ⟨x,v,e,rfl,rfl⟩⟩

theorem Realizes.inc (r : Realizes E A put) (x : X) (hx : used E x) :
    hasIn A (put x) ↔ hasIn E x := by
  constructor
  · rintro ⟨z, edge⟩
    obtain ⟨v,w,e,_,eq⟩ := (r.pairs _ _).mp edge
    have := r.distinct x w hx (Or.inr ⟨_, e⟩) eq
    exact this.symm ▸ (show hasIn E w from ⟨v, e⟩)
  · rintro ⟨v,e⟩
    exact ⟨put v, (r.pairs _ _).mpr ⟨v,x,e,rfl,rfl⟩⟩

private theorem incident {b : Bool} {x : X} (h : answer E s b x) : used E x := by
  cases b <;> simp [answer] at h
  · exact Or.inr h.2.1
  · exact Or.inl h.2.1

theorem Realizes.transfer (r : Realizes E A put) (hs : used E s) :
    exactImage E s A (put s) put := by
  intro b y
  have atWord (x : X) (hx : used E x) : answer A (put s) b (put x) ↔ answer E s b x := by
    have eq : put x = put s ↔ x = s := ⟨r.distinct x s hx hs, congrArg put⟩
    simp only [answer, ne_eq, eq, r.out x hx, r.inc x hx]
  constructor
  · intro h
    rcases incident h with ⟨z,k⟩ | ⟨z,k⟩
    · obtain ⟨x,_,edge,rfl,_⟩ := (r.pairs _ _).mp k
      exact ⟨x, (atWord _ (Or.inl ⟨_, edge⟩)).mp h, rfl⟩
    · obtain ⟨_,x,edge,_,rfl⟩ := (r.pairs _ _).mp k
      exact ⟨x, (atWord _ (Or.inr ⟨_, edge⟩)).mp h, rfl⟩
  · rintro ⟨x, h, rfl⟩
    exact (atWord _ (incident h)).mpr h

theorem chain (r : exactImage E s A a put) (q : exactImage A a B t next) :
    exactImage E s B t (fun x => next (put x)) := by
  intro b w
  rw [q b w]
  constructor
  · rintro ⟨y,hy,rfl⟩
    obtain ⟨x,hx,rfl⟩ := (r b y).mp hy
    exact ⟨x,hx,rfl⟩
  · rintro ⟨x,hx,rfl⟩
    exact ⟨put x, (r b _).mpr ⟨x,hx,rfl⟩, rfl⟩
end Image

/-- Compose both edge-level verifications without assuming lifting or
    coverage of answers. The middle relation is the flagged interface. -/
theorem composed [DecidableEq X] [DecidableEq Y]
    (E : X → X → Prop) (A : Y → Y → Prop) (B : W → W → Prop)
    (s : X) (out : hasOut E s) (inc : ¬hasIn E s) (D d : Nat)
    (p : Place X → Y) (q : Place Y → W)
    (r : Realizes (step E s D false) A p)
    (g : Realizes (step A (p (hub s false)) d true) B q) :
    exactImage E s B (q root) (fun x => q (hub (p (hub x false)) false)) := by
  have first : used (step E s D false) (hub s false) := originUsed E s D false out
  have out' : hasOut A (p (hub s false)) :=
    (r.out _ first).mpr ((hubOut _ _ _ _ _ _).mpr ⟨rfl, out⟩)
  have inc' : ¬hasIn A (p (hub s false)) := by
    rw [r.inc _ first, hubIn]; simp [inc]
  have second := originUsed A (p (hub s false)) d true out'
  have r1 := chain (subdivision E s D false out inc) (r.transfer first)
  have r2 := chain (subdivision A _ d true out' inc') (g.transfer second)
  have image := chain r1 r2
  exact image

/-- Once a fixed projection and bit position read the hub encoding,
    the projection is also a right inverse on arbitrary raw answers. -/
theorem readback {E : X → X → Prop} {B : W → W → Prop} {s : X} {t : W}
    {encode : X → W} (h : exactImage E s B t encode)
    (proj : W → X) (label : X → Bool) (bit : W → Bool)
    (leftInv : ∀ x, proj (encode x) = x)
    (reads : ∀ x, x ≠ s → bit (encode x) = label x) (b : Bool) (w : W) :
    answer B t b w ↔ answer E s b (proj w) ∧ w = encode (proj w) ∧ bit w = label (proj w) := by
  rw [h b w]
  constructor
  · rintro ⟨x,hx,rfl⟩
    rw [leftInv]
    exact ⟨hx, rfl, reads x hx.1⟩
  · rintro ⟨hx,eq,_⟩
    exact ⟨_, hx, eq⟩

#print axioms Realizes.transfer
#print axioms composed
#print axioms readback
end TwoCheck
