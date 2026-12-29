import Std

/- The two-input construction. The parent hypothesis is explicit, so no finite
   graph library or connectivity oracle is required in the formal statements. -/
namespace Selectors

inductive Reaches {V : Type} (p : V → V) (root : V) : V → Prop where
  | here : Reaches p root root
  | step (i : V) : Reaches p root (p i) → Reaches p root i

structure Graph (V E : Type) where
  root : V
  p : V → V
  connected : ∀ i, Reaches p root i
  l : E → V
  r : E → V

structure Word (V E : Type) where
  c : Bool
  t : Bool
  h : V → Bool
  a : V → Bool
  d : E → Bool
  z : E → Bool
  f : E → Bool
  g : E → Bool

variable {V E : Type} (G : Graph V E) (b : Bool)

def off {X : Type} : X → Bool := fun _ => false
def zero : Word V E := ⟨false, false, off, off, off, off, off, off⟩

def S (u : Word V E) : Word V E :=
  ⟨b, true, u.h, u.a, u.d, u.z,
   fun e => !u.d e && u.a (G.l e),
   fun e => u.d e && u.a (G.r e)⟩

def P (v : Word V E) : Word V E :=
  ⟨b && v.h G.root, false, fun i => v.h (G.p i),
   fun i => v.h i && v.a i, fun e => v.h (G.l e) && v.d e,
   fun e => v.f e || v.g e, off, off⟩

def Tail (a : V → Bool) (d : E → Bool) : Word V E :=
  ⟨b, false, fun _ => true, a, d,
   fun e => if d e then a (G.r e) else a (G.l e), off, off⟩

theorem source :
    P G b zero = zero ∧ S G b zero ≠ zero ∧ P G b (S G b zero) = zero := by
  refine ⟨?_, ?_, ?_⟩
  · cases b <;> rfl
  · exact fun h => Bool.noConfusion (congrArg Word.t h)
  · cases b <;> rfl

theorem selectBit (d x y : Bool) :
    ((!d && x) || (d && y)) = (if d then y else x) := by
  cases d <;> simp

theorem coherent (h : V → Bool) (eq : ∀ i, h (G.p i) = h i) (i : V) :
    h i = h G.root := by
  induction G.connected i with
  | here => rfl
  | step j _ ih => exact (eq j).symm.trans ih

theorem tails (u : Word V E) :
    P G b (S G b u) = u ↔ u = zero ∨ ∃ a d, u = Tail G b a d := by
  constructor
  · intro hu
    have hp : ∀ i, u.h (G.p i) = u.h i :=
      fun i => congrArg (fun w => w.h i) hu
    have hh : u.h = fun _ => u.h G.root := funext (coherent G u.h hp)
    have ha : ∀ i, (u.h i && u.a i) = u.a i :=
      fun i => congrArg (fun w => w.a i) hu
    have hd : ∀ e, (u.h (G.l e) && u.d e) = u.d e :=
      fun e => congrArg (fun w => w.d e) hu
    cases hroot : u.h G.root with
    | false =>
      left
      rw [hroot] at hh
      have az : u.a = off := funext fun i => by
        have hi := ha i
        rw [hh] at hi
        exact hi.symm
      have dz : u.d = off := funext fun e => by
        have he := hd e
        rw [hh] at he
        exact he.symm
      exact hu.symm.trans (by
        simp [P, S, hh, az, dz, zero, off]
        exact ⟨rfl,rfl⟩)
    | true =>
      right
      rw [hroot] at hh
      exact ⟨u.a, u.d, hu.symm.trans (by simp [P, S, hh, Tail, selectBit])⟩
  · rintro (rfl | ⟨a,d,rfl⟩)
    · exact (source G b).2.2
    · simp [P, S, Tail, selectBit]

theorem edges (u v : Word V E) :
    (S G b u = v ∧ P G b v = u) ↔
    (u = zero ∧ v = S G b zero) ∨
    ∃ a d, u = Tail G b a d ∧ v = S G b (Tail G b a d) := by
  constructor
  · rintro ⟨rfl, h⟩
    rcases (tails G b u).mp h with h0 | ⟨a,d,rfl⟩
    · subst u
      exact Or.inl ⟨rfl,rfl⟩
    · exact Or.inr ⟨a,d,rfl,rfl⟩
  · rintro (⟨rfl,rfl⟩ | ⟨a,d,rfl,rfl⟩)
    · exact ⟨rfl,(source G b).2.2⟩
    · exact ⟨rfl,(tails G b _).mpr (Or.inr ⟨a,d,rfl⟩)⟩

theorem disjoint (w : Word V E) (ho : P G b (S G b w) = w)
    (hi : S G b (P G b w) = w) : False := by
  have he : false = w.t := congrArg Word.t ho
  have ht : true = w.t := congrArg Word.t hi
  exact Bool.noConfusion (he.trans ht.symm)

theorem colour (w : Word V E) (hn : w ≠ zero)
    (h : P G b (S G b w) = w ∨ S G b (P G b w) = w) : w.c = b := by
  rcases h with ho | hi
  · rcases (tails G b w).mp ho with h0 | ⟨a,d,rfl⟩
    · exact (hn h0).elim
    · rfl
  · exact (congrArg Word.c hi).symm

#print axioms source
#print axioms tails
#print axioms edges
#print axioms disjoint
#print axioms colour

end Selectors
