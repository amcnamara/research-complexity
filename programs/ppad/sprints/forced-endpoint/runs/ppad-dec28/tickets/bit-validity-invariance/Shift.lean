import Mathlib.Data.Fintype.Basic

namespace Shift

structure Word (X D : Type) where
  x : X
  y : X
  z : X
  i : Bool
  j : Bool
  h : Bool
  d : D

variable {X D : Type} [DecidableEq X] (o : X) (e : D) (T : X → Bool)

def origin : Word X D := ⟨o, o, o, false, false, false, e⟩

def S (w : Word X D) : Word X D :=
  ⟨w.z, w.x, o, false, w.i, decide (w.z = o), e⟩

def P (w : Word X D) : Word X D :=
  ⟨w.y, o, w.x, T w.x, false, false, e⟩

def valid (w : Word X D) : Prop :=
  P o e T (S o e w) ≠ w ∨
    (w ≠ origin o e ∧ S o e (P o e T w) ≠ w)

theorem reciprocal (h : T o = false) :
    P o e T (origin o e) = origin o e ∧ S o e (origin o e) ≠ origin o e ∧
    P o e T (S o e (origin o e)) = origin o e := by
  simp [origin, S, P, h]

theorem invalid (h : T o = false) (w : Word X D) :
    ¬ valid o e T w ↔
    w = ⟨w.x, o, o, false, false, false, e⟩ ∧ T w.x = false := by
  rcases w with ⟨x, y, z, i, j, b, d⟩
  simp only [valid, not_or, not_not]
  constructor
  · rintro ⟨fw, back⟩
    by_cases eq : (⟨x, y, z, i, j, b, d⟩ : Word X D) = origin o e
    · have hx : x = o := congrArg Word.x eq
      rw [eq]
      simp [origin, h, hx]
    have rev := not_not.mp (fun h' => back ⟨eq, h'⟩)
    simp [P, S] at fw rev
    obtain ⟨rfl, rfl, rfl, rfl, rfl⟩ := fw
    simp_all
  · simp only [Word.mk.injEq]
    rintro ⟨⟨_, hy, hz, hi, hj, hb, hd⟩, eq⟩
    subst y z i j b d
    by_cases isOrigin : x = o
    · subst x
      simp [S, P, origin, h]
    · simp [S, P, origin, h, eq, isOrigin]

/-- Two binary labels suffice to prove the identity at a shared cut.
    pass and colour are taken in invalid and exceptional polarity. -/
theorem force (cut pass colour : Bool → Bool) (chosen F G : Bool)
    (off : pass (cut false) = false) (on : pass (cut true) = F)
    (constantOn : F = true → cut true = chosen)
    (labelOn : colour (cut true) = G) :
    F = ((cut false != cut true) && pass chosen) ∧
      (F = true → G = colour chosen) := by
  constructor
  · cases F
    · cases h₀ : cut false <;> cases h₁ : cut true <;> cases chosen <;>
        simp_all
    · have neq : cut false ≠ cut true := fun e => by
        rw [e, on] at off
        contradiction
      have val : pass chosen = true := (congrArg pass (constantOn rfl)).symm.trans on
      simp [val, neq]
  · intro ok
    exact labelOn.symm.trans (congrArg colour (constantOn ok))

/-- Unary sensitivity multiplies along a chain. -/
theorem serial (step rest : Bool → Bool) :
    (rest (step false) != rest (step true)) =
      ((step false != step true) && (rest false != rest true)) := by
  cases e : step false <;> cases f : step true <;>
    cases h : rest false <;> cases g : rest true <;> rfl

#print axioms serial
#print axioms force
#print axioms reciprocal
#print axioms invalid

end Shift
