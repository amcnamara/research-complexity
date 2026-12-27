import Std

namespace GuardedEntries

/-- Adjacent vertices in a spanning tree. A raw column is encoded by
    propositions on local tuples. Toggling one incident address preserves
    the pass bit iff the corresponding table has equal entries. -/
theorem complementary {V T : Type} [Nonempty T]
    (edge constant : V → V → Prop) (flip : V → V → T → T)
    (col y : V → T → Prop)
    (symm : ∀ u v, edge u v → edge v u)
    (same : ∀ u v, edge u v → constant u v → constant v u)
    (connected : ∀ S : V → Prop, (∃ u, S u) →
      (∀ u v, edge u v → S u → S v) → ∀ u, S u)
    (law : ∀ u v, edge u v → ∀ t,
      ((col u t ↔ col u (flip u v t)) ↔ constant u v))
    (odd : ¬ (∀ u t, col u t))
    (below : ∀ u t, y u t → col u t)
    (guard : ∀ u v, edge u v → ∀ t, y u t ∨ y u (flip u v t)) :
    ∀ u v, edge u v → ∀ t, y u (flip u v t) ↔ ¬ y u t := by
  let full := fun u => ∀ t, col u t
  have fill : ∀ u v, edge u v → constant u v → full u := by
    intro u v e h t
    rcases guard u v e t with l | r
    · exact below u _ l
    · exact ((law u v e t).mpr h).mpr (below u _ r)
  have spreads : ∀ u v, edge u v → full u → full v := by
    intro u v e f
    obtain ⟨t⟩ := (inferInstance : Nonempty T)
    have c := (law u v e t).mp ⟨fun _ => f _,fun _ => f _⟩
    exact fill v u (symm u v e) (same u v e c)
  intro u v e t
  constructor
  · intro r l
    have c := (law u v e t).mp ⟨fun _ => below u _ r, fun _ => below u _ l⟩
    exact odd (connected full ⟨u,fill u v e c⟩ spreads)
  · intro h
    exact (guard u v e t).resolve_left h

variable {I : Type}

/-- A single physical cut. The field guard includes both the spanning tree
    test and the increasing test for at most one missing marker. -/
structure Bits (I : Type) where
  f : Prop
  h : Prop
  guard : Prop
  p : I → Prop
  d : I → Prop

namespace Bits

def base (x : Bits I) := x.f ∧ x.h
def side (x : Bits I) (i : I) := x.h ∧ x.p i
def parent (x : Bits I) (i : I) := ¬ x.h ∨ x.side i
def mark (x : Bits I) (i : I) := (x.f ∧ x.p i) ∨ (x.h ∧ x.guard ∧ x.d i)
def term (x : Bits I) (i : I) := x.parent i ∧ x.mark i
def output (x : Bits I) := x.base ∨ ∃ i, x.term i

def Pos (x : Bits I) := x.f ∧ (¬ x.h → ∃ i, x.p i)
def Neg (y : Bits I) := ¬ y.f ∧ (y.guard →
  (∀ i, y.d i ↔ ¬ y.p i) ∧ (∀ i j, ¬ y.p i → ¬ y.p j → i = j))

theorem accepts (x : Bits I) (pos : x.Pos) : x.output := by
  by_cases h : x.h
  · exact .inl ⟨pos.1,h⟩
  obtain ⟨i,p⟩ := pos.2 h
  exact .inr ⟨i,.inl h,.inl ⟨pos.1,p⟩⟩

theorem miss (y : Bits I) (neg : y.Neg) (i : I) (m : y.mark i) :
    y.h ∧ y.guard ∧ ¬ y.p i := by
  rcases m with h | ⟨h,g,d⟩
  · exact False.elim (neg.1 h.1)
  · exact ⟨h,g,((neg.2 g).1 i).mp d⟩

theorem rejects (y : Bits I) (neg : y.Neg) : ¬ y.output := by
  rintro (b | ⟨i,a,m⟩)
  · exact neg.1 b.1
  obtain ⟨h,_,p⟩ := miss y neg i m
  rcases a with r | s
  · exact r h
  · exact p s.2

/-- At a disagreeing term a traversal can exit into its mark,
    or into its parent's side. The other exit is the NOT. -/
def Forced (x y : Bits I) :=
  ¬ (x.base ∧ ¬ y.base) ∧
  ∀ i, x.term i → ¬ y.term i →
    ¬ (x.mark i ∧ ¬ y.mark i) ∧
    ((x.parent i ∧ ¬ y.parent i) → ¬ (x.side i ∧ ¬ y.side i))

def Row (x : Bits I) (i : I) := ¬ x.h ∧ x.p i ∧ ∀ j, x.p j → i = j
def Column (y : Bits I) (i : I) := y.h ∧ y.guard ∧ ¬ y.p i

theorem exact_blocks (x y : Bits I) (pos : x.Pos) (neg : y.Neg) :
    Forced x y ↔ ∃ i, x.Row i ∧ y.Column i := by
  constructor
  · intro F
    have hx : ¬ x.h := fun h => F.1 ⟨⟨pos.1,h⟩,fun b => neg.1 b.1⟩
    have all : ∀ j, x.p j → y.Column j := by
      intro j p
      have m : x.mark j := .inl ⟨pos.1,p⟩
      have tx : x.term j := ⟨.inl hx,m⟩
      have ty : ¬ y.term j := fun t => rejects y neg (.inr ⟨j,t⟩)
      apply miss y neg j
      exact Classical.byContradiction (fun hn => (F.2 j tx ty).1 ⟨m,hn⟩)
    obtain ⟨i,pi⟩ := pos.2 hx
    have ci := all i pi
    exact ⟨i,⟨hx,pi,fun j pj => (neg.2 ci.2.1).2 i j ci.2.2 (all j pj).2.2⟩,ci⟩
  · rintro ⟨i,⟨hx,_,unique⟩,⟨hy,g,p⟩⟩
    refine ⟨fun b => hx b.1.2, fun j t _ => ?_⟩
    have pj : x.p j := by
      rcases t.2 with h | h
      · exact h.2
      · exact False.elim (hx h.1)
    have eq := unique j pj
    subst j
    have m : y.mark i := .inr ⟨hy,g,((neg.2 g).1 i).mpr p⟩
    exact ⟨fun bad => bad.2 m, fun _ bad => hx bad.1.1⟩

end Bits

#print axioms complementary
#print axioms Bits.accepts
#print axioms Bits.miss
#print axioms Bits.rejects
#print axioms Bits.exact_blocks

end GuardedEntries
