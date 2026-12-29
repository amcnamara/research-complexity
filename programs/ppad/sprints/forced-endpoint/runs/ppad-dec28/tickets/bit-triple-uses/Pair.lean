import Chains

/-! The colour construction. A chain on the live positions supplies the
first block. Address changes affect both the p and live y predecessors. -/
namespace Pair
open Chains
structure Data (I B Z : Type) where
  g : I → B
  b : B → Z
  d : Z → Option I
  pos : I → Z
  prev : I → Option I
  o : I

structure V (I B Z : Type) where
  c : Bool
  q : Bool
  x : Z → Bool
  y : Z → Bool
  t : Z → Bool
  d : Z → Bool
  p : I → Bool
  a : B → Bool
  w : B → Bool

variable {I B Z : Type} (D : Data I B Z)
def h (i : I) := D.d (D.b (D.g i))
def anchor (u : V I B Z) (i : I) := (D.prev i).elim u.c (fun j => u.x (D.pos j))
def s (u : V I B Z) : V I B Z :=
  ⟨!u.q, u.c, fun z => bit true (D.d z), fun z => copyOr (anchor D u) (D.d z) (u.d z),
    u.y, fun _ => false, fun _ => true, fun b => u.x (D.b b), u.a⟩
def p (u : V I B Z) : V I B Z :=
  ⟨u.q, u.t (D.pos D.o), u.y, fun z => copyOr (fun i => u.w (D.g i)) (D.d z) (u.d z),
    fun _ => false, fun _ => false, fun i => u.a (D.g i), fun b => u.t (D.b b), fun _ => false⟩

inductive linked (prev : I → Option I) : I → Prop
  | first {i} : prev i = none → linked prev i
  | next {i j} : prev i = some j → linked prev j → linked prev i

structure Layout : Prop where
  index : ∀ i, D.d (D.pos i) = some i
  chain : ∀ i, linked D.prev i

def input (e f : Bool) : V I B Z :=
  ⟨e, f, fun z => bit e (D.d z), fun z => bit f (D.d z),
   fun _ => false, fun _ => false, fun i => bit e (h D i),
   fun b => bit f (D.d (D.b b)), fun _ => false⟩

def output (e f : Bool) : V I B Z :=
  ⟨!f, e, fun z => bit true (D.d z), fun z => bit e (D.d z),
   fun z => bit f (D.d z), fun _ => false, fun _ => true,
   fun b => bit e (D.d (D.b b)), fun b => bit f (D.d (D.b b))⟩

theorem step (ok : Layout D) (e f : Bool) : s D (input D e f) = output D e f := by
  have eq : anchor D (input D e f) = fun _ => e := by
    funext i
    cases h : D.prev i <;> simp [anchor, h, input, ok.index, bit]
  simp only [s, eq]
  rfl

theorem tail (ok : Layout D) (on : Bool) (cycle : follow (h D) on)
    (u : V I B Z) : p D (s D u) = u ↔ ∃ e f, (f = true → on = true) ∧ u = input D e f := by
  constructor
  · intro eq
    have dz : u.d = fun _ => false := congrArg V.d eq.symm
    have xx (z) : u.x z = takeBit (anchor D u) (D.d z) := by
      have a : u.x z = copyOr (anchor D u) (D.d z) (u.d z) :=
        congrArg (fun v => v.x z) eq.symm
      rw [dz] at a
      exact a
    have live (i) : u.x (D.pos i) = anchor D u i := by
      have b := xx (D.pos i)
      rw [ok.index] at b
      exact b
    have same : anchor D u = fun _ => u.c := by
      funext i
      induction ok.chain i with
      | first r => simp [anchor, r]
      | @next i j e _ ih =>
        rw [anchor, e]
        exact (live j).trans ih
    have xu : u.x = fun z => bit u.c (D.d z) := by
      funext z
      have a := xx z
      rw [same] at a
      exact a
    let l : I → Bool := fun i => u.a (D.g i)
    have yy (z) : u.y z = takeBit l (D.d z) := congrArg (fun v => v.y z) eq.symm
    have ay (b) : u.a b = u.y (D.b b) := congrArg (fun v => v.a b) eq.symm
    have fixed (i) : l i = takeBit l (h D i) := (ay (D.g i)).trans (yy _)
    obtain ⟨f, good, lf⟩ := (cycle l).mp fixed
    have yu : u.y = fun z => bit f (D.d z) := by
      funext z
      have a := yy z
      rw [lf] at a
      exact a
    have qf : u.q = f := by
      have a : u.q = u.y (D.pos D.o) := congrArg V.q eq.symm
      simp only [yu, ok.index] at a
      exact a
    have tu : u.t = fun _ => false := congrArg V.t eq.symm
    have wu : u.w = fun _ => false := congrArg V.w eq.symm
    have pu : u.p = fun i => u.x (D.b (D.g i)) := congrArg V.p eq.symm
    refine ⟨u.c, f, good, ?_⟩
    have eta : u = ⟨u.c,u.q,u.x,u.y,u.t,u.d,u.p,u.a,u.w⟩ := rfl
    rw [eta]
    simp only [input, qf, tu, wu, pu, funext ay, yu, xu, dz]
    rfl
  · rintro ⟨e,f,good,rfl⟩
    have r := (cycle (fun _ => f)).mpr ⟨f,good,rfl⟩
    have stable : (fun i => bit f (D.d (D.b (D.g i)))) = fun _ => f :=
      funext fun i => (r i).symm
    rw [step D ok]
    simp only [p, output, input, ok.index, stable]
    rfl

def zero : V I B Z :=
  ⟨false, false, fun _ => false, fun _ => false, fun _ => false, fun _ => false,
   fun _ => false, fun _ => false, fun _ => false⟩

theorem origin : input D false false = zero := by
  have dark (j : Option I) : bit false j = false := by cases j <;> rfl
  simp [input, zero, dark]

theorem valid (ok : Layout D) : p D zero = zero ∧ s D zero ≠ zero ∧ p D (s D zero) = zero := by
  have dark (j : Option I) : copyOr (fun _ => false) j false = false := by cases j <;> rfl
  refine ⟨by simp [zero,p,dark], fun e => Bool.noConfusion (congrArg V.c e), ?_⟩
  rw [← origin D, step D ok]
  have off (j : Option I) : bit false j = false := by cases j <;> rfl
  simp [p, input, output, off, dark]

def out (a : V I B Z) := p D (s D a) = a
def into (a : V I B Z) := s D (p D a) = a
def endpt (a : V I B Z) := a ≠ zero ∧
  ((out D a ∧ ¬into D a) ∨ (into D a ∧ ¬out D a))

theorem head (ok : Layout D) (on : Bool) (cy : follow (h D) on) (v : V I B Z) :
    into D v ↔ ∃ e f, (f = true → on = true) ∧ v = output D e f := by
  constructor
  · intro hd
    have t : p D (s D (p D v)) = p D v := congrArg (p D) hd
    obtain ⟨e,f,yes,eq⟩ := (tail D ok on cy _).mp t
    exact ⟨e,f,yes,hd.symm.trans ((congrArg (s D) eq).trans (step D ok e f))⟩
  · rintro ⟨e,f,yes,rfl⟩
    rw [← step D ok]
    exact congrArg (s D) ((tail D ok on cy _).mpr ⟨e,f,yes,rfl⟩)

#print axioms step
#print axioms tail
#print axioms origin
#print axioms valid
#print axioms head
end Pair
