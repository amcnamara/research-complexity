import Std

/- Characterization of both mutuality tests on the one-input family.
   V indexes the centres, E indexes the extra coordinates.
   No assumptions on endpoints of the indexed pairs are needed here. -/
namespace Copies

structure Word (V E : Type) where
  c : Bool
  t : Bool
  d : Bool
  a : V → Bool
  z : E → Bool

variable {V E : Type}

def zero : Word V E := ⟨false, false, false, fun _ => false, fun _ => false⟩

def copy (j : E → V) (p : Bool) (w : Word V E) : Word V E :=
  ⟨false, p, w.d, w.a, fun e => w.a (j e)⟩

def S (r : E → V) := copy r true
def P (l : E → V) := copy l false

/-- The phase separates tails and heads even if both copy tests hold. -/
theorem fixed (l r : E → V) (p q : Bool) (w : Word V E) :
    copy l p (copy r q w) = w ↔
    w.c = false ∧ w.t = p ∧ ∀ e, w.z e = w.a (l e) := by
  constructor
  · intro h
    exact ⟨(congrArg Word.c h).symm, (congrArg Word.t h).symm,
      fun e => (congrArg (fun u => u.z e) h).symm⟩
  · cases w with
    | mk c t d a z =>
      rintro ⟨hc, ht, hz⟩
      change c = false at hc
      change t = p at ht
      have zz : z = fun e => a (l e) := funext hz
      subst c t z
      rfl

theorem tests (l r : E → V) (w : Word V E) :
    (P l (S r w) = w ↔ w.c = false ∧ w.t = false ∧ ∀ e, w.z e = w.a (l e)) ∧
    (S r (P l w) = w ↔ w.c = false ∧ w.t = true ∧ ∀ e, w.z e = w.a (r e)) :=
  ⟨fixed l r false true w, fixed r l true false w⟩

theorem source (l r : E → V) :
    P l zero = zero ∧ S r zero ≠ zero ∧ P l (S r zero) = zero := by
  refine ⟨rfl, ?_, rfl⟩
  intro h
  exact Bool.noConfusion (congrArg Word.t h)

def Endpoint (l r : E → V) (w : Word V E) : Prop :=
  (P l (S r w) = w ∧ S r (P l w) ≠ w) ∨
  (S r (P l w) = w ∧ P l (S r w) ≠ w)

theorem endpoints (l r : E → V) (w : Word V E) :
    Endpoint l r w ↔
    w.c = false ∧ ∀ e, w.z e = w.a (if w.t then r e else l e) := by
  unfold Endpoint
  have h := tests l r w
  simp only [Ne, h.1, h.2]
  cases ht : w.t <;> simp

/-- The test used by the rank witness survives removal of the source. -/
theorem enabled (l r : E → V) (p : Bool) (a : V → Bool) (z : E → Bool) :
    let w : Word V E := ⟨false, p, true, a, z⟩
    (Endpoint l r w ∧ w ≠ zero) ↔ ∀ e, z e = a (if p then r e else l e) := by
  intro w
  have nz : w ≠ zero := fun h => Bool.noConfusion (congrArg Word.d h)
  rw [endpoints, and_iff_left nz, and_iff_right (show w.c = false from rfl)]

#print axioms tests
#print axioms source
#print axioms endpoints
#print axioms enabled

end Copies
