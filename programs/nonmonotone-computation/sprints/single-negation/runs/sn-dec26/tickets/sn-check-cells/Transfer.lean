import Std

/- Logical part of the positive separator. The order, join, meet and
   mask maps are abstract. The circuit costs and the choice of special
   grid positions are proved separately. -/
namespace CellTransfer

variable {X I J H : Type}
abbrev PredX (X : Type) := X → Prop
def mono (le : X → X → Prop) (p : PredX X) :=
  ∀ x y, le x y → p x → p y

structure Source (X : Type) where
  le : X → X → Prop
  sup : X → X → X
  inf : X → X → X
  f : PredX X
  G : PredX X
  A : PredX X
  B : PredX X
  increase : mono le f
  guard : mono le G
  one : ∀ x, G x → (A x ↔ f x)
  zero : ∀ x, ¬G x → (B x ↔ f x)
  lower : ∀ x, A x → f x
  upper : ∀ x, f x → B x
  above : ∀ x z, le x (sup x z) ∧ le z (sup x z)
  below : ∀ x z, le (inf x z) x ∧ le (inf x z) z
  absorbJoin : ∀ x z, le z x → sup x z = x
  absorbMeet : ∀ x z, le x z → inf x z = x

variable (s : Source X)
def active (x : X) := ¬s.A x ∧ s.B x

theorem side (x : X) (on : active s x) : s.G x ↔ ¬s.f x := by
  constructor
  · exact fun g f => on.1 ((s.one x g).mpr f)
  · intro nf
    by_cases g : s.G x
    · exact g
    · exact False.elim (nf ((s.zero x g).mp on.2))

-- When the threshold is forced to zero, each false input dominates
-- one of the high-guard entries, decoded to the original domain.
theorem highList (x : X) (on : active s x) (z : H → X)
    (valid : ∀ i, s.G (z i)) (caught : s.G x → ∃ i, s.le (z i) x) :
    (∀ i, s.A (s.sup x (z i))) ↔ s.f x := by
  constructor
  · intro h
    by_cases f : s.f x
    · exact f
    · obtain ⟨i,hi⟩ := caught ((side s x on).mpr f)
      have a := h i
      rw [s.absorbJoin x _ hi] at a
      exact s.lower x a
  · intro f i
    obtain ⟨a,b⟩ := s.above x (z i)
    exact (s.one _ (s.guard _ _ b (valid i))).mpr (s.increase _ _ a f)

theorem lowList (x : X) (on : active s x) (w : H → X)
    (valid : ∀ i, ¬s.G (w i)) (caught : ¬s.G x → ∃ i, s.le x (w i)) :
    (∃ i, s.B (s.inf x (w i))) ↔ s.f x := by
  constructor
  · rintro ⟨i,b⟩
    obtain ⟨u,v⟩ := s.below x (w i)
    have ng := fun g => valid i (s.guard _ _ v g)
    exact s.increase _ _ u ((s.zero _ ng).mp b)
  · intro f
    obtain ⟨i,hi⟩ := caught (fun g => (side s x on).mp g f)
    exact ⟨i,by rw [s.absorbMeet x _ hi]; exact on.2⟩

-- A guess is enabled by a conjunction of the guessed ones. It
-- sets ALL guessed coordinates to constants. On enabled inputs the
-- new word is below the old one. A matching guess is the identity.
structure Branch (s : Source X) where
  enable : X → Prop
  setBits : X → X
  localBit : X → Prop
  down : ∀ x, enable x → s.le (setBits x) x

def cell (P : PredX X) (b : Branch s) (x : X) :=
  b.enable x ∧ s.B (b.setBits x) ∧ P (b.setBits x) ∧ b.localBit (b.setBits x)

theorem assemble (P : I → PredX X) (Q : J → PredX X)
    (up : ∀ j, mono s.le (Q j))
    (yes : ∀ x, active s x → s.f x → ∃ i, P i x)
    (no : ∀ x, active s x → ¬s.f x → ∃ j, ¬Q j x)
    (branches : I → J → Branch s → Prop)
    (matchWord : ∀ i j x, ∃ b, branches i j b ∧ b.enable x ∧ b.setBits x = x)
    (exactAt : ∀ i j b, branches i j b → ∀ x, b.enable x →
      active s (b.setBits x) → P i (b.setBits x) → ¬Q j (b.setBits x) →
      (b.localBit (b.setBits x) ↔ s.f (b.setBits x))) (x : X) :
    (s.A x ∨ (s.B x ∧ ∃ i, ∀ j, Q j x ∨
        ∃ b, branches i j b ∧ cell s (P i) b x)) ↔ s.f x := by
  constructor
  · rintro (a | ⟨bx,i,h⟩)
    · exact s.lower _ a
    by_cases fx : s.f x
    · exact fx
    have ax : ¬s.A x := fun a => fx (s.lower _ a)
    obtain ⟨j,nq⟩ := no x ⟨ax,bx⟩ fx
    obtain ⟨b,hb,en,bc,pc,out⟩ := (h j).resolve_left nq
    have below := b.down x en
    have ac : ¬s.A (b.setBits x) :=
      fun a => fx (s.increase _ _ below (s.lower _ a))
    have qc : ¬Q j (b.setBits x) := fun q => nq (up j _ _ below q)
    exact s.increase _ _ below ((exactAt i j b hb x en ⟨ac,bc⟩ pc qc).mp out)
  · intro fx
    by_cases a : s.A x
    · exact .inl a
    have bx := s.upper _ fx
    obtain ⟨i,pi⟩ := yes x ⟨a,bx⟩ fx
    refine .inr ⟨bx,i,fun j => ?_⟩
    by_cases q : Q j x
    · exact .inl q
    obtain ⟨b,hb,en,e⟩ := matchWord i j x
    have h := exactAt i j b hb x en
    rw [e] at h
    refine .inr ⟨b,hb,en,?_⟩
    rw [e]
    exact ⟨bx,pi,(h ⟨a,bx⟩ pi q).mpr fx⟩

#print axioms side
#print axioms highList
#print axioms lowList
#print axioms assemble
end CellTransfer
