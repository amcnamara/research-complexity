import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Ring.Pi

/-! Adjacency on a binary cube. Only values on lists of length n are used. -/
namespace CenteredCube
abbrev Signal := List Bool → ℤ

def atBit (b : Bool) (f : Signal) : Signal := fun s => f (b :: s)

theorem split_add (b : Bool) (f g : Signal) :
    atBit b (f+g) = atBit b f + atBit b g := rfl

theorem split_sub (b : Bool) (f g : Signal) :
    atBit b (f-g) = atBit b f - atBit b g := rfl

def mass : ℕ → Signal → ℤ
  | 0, f => f [] ^ 2
  | n+1, f => mass n (atBit false f) + mass n (atBit true f)

def adj : ℕ → Signal → ℤ
  | 0, _ => 0
  | n+1, f =>
    adj n (atBit false f) + adj n (atBit true f) +
    (mass n (atBit false f + atBit true f) -
      mass n (atBit false f) - mass n (atBit true f))

def vanish : ℕ → ℕ → Signal → Prop
  | 0, 0, _ => True
  | 0, _+1, f => f [] = 0
  | _+1, 0, _ => True
  | n+1, t+1, f =>
    vanish n (t+1) (atBit false f + atBit true f) ∧
    vanish n t (atBit false f - atBit true f)

theorem nonneg (n : ℕ) (f : Signal) : 0 ≤ mass n f := by
  induction n generalizing f with
  | zero => exact sq_nonneg _
  | succ n ih => exact add_nonneg (ih _) (ih _)

theorem quad (n : ℕ) (f g : Signal) :
    mass n (f+g) + mass n (f-g) = 2*(mass n f + mass n g) := by
  induction n generalizing f g with
  | zero => simp only [mass, Pi.add_apply, Pi.sub_apply]; ring
  | succ n ih =>
    simp only [mass, split_add, split_sub]
    linarith only [ih (atBit false f) (atBit false g), ih (atBit true f) (atBit true g)]

theorem pair (n : ℕ) (f g : Signal) :
    adj n (f+g) + adj n (f-g) = 2*(adj n f + adj n g) := by
  induction n generalizing f g with
  | zero => simp [adj]
  | succ n ih =>
    simp only [adj, split_add, split_sub]
    have a : atBit false f + atBit false g + (atBit true f + atBit true g) =
        (atBit false f + atBit true f) + (atBit false g + atBit true g) := by
      ext s; simp only [Pi.add_apply]; ring
    have b : atBit false f - atBit false g + (atBit true f - atBit true g) =
        (atBit false f + atBit true f) - (atBit false g + atBit true g) := by
      ext s; simp only [Pi.add_apply, Pi.sub_apply]; ring
    rw [a,b]
    linarith only [ih (atBit false f) (atBit false g), ih (atBit true f) (atBit true g),
      quad n (atBit false f) (atBit false g), quad n (atBit true f) (atBit true g),
      quad n (atBit false f + atBit true f) (atBit false g + atBit true g)]

theorem upper (n : ℕ) (f : Signal) : adj n f ≤ (n:ℤ)*mass n f := by
  induction n generalizing f with
  | zero => simp [adj]
  | succ n ih =>
    rw [adj, mass, Nat.cast_succ]
    linarith only [ih (atBit false f), ih (atBit true f),
      quad n (atBit false f) (atBit true f), nonneg n (atBit false f - atBit true f)]

theorem spectral (n t : ℕ) (f : Signal) (h : vanish n t f) :
    adj n f ≤ ((n:ℤ)-2*t)*mass n f := by
  induction n generalizing f t with
  | zero =>
    cases t with
    | zero => simp [adj]
    | succ t => simp only [vanish] at h; simp [adj, mass, h]
  | succ n ih =>
    cases t with
    | zero => simpa using upper (n+1) f
    | succ t =>
      rw [vanish] at h
      let x := atBit false f
      let y := atBit true f
      rw [adj, mass, Nat.cast_succ, Nat.cast_succ]
      have z := congrArg (fun v : ℤ => ((n:ℤ)-2*t)*v) (quad n x y)
      dsimp only at z
      have a := ih (t+1) (x+y) h.1
      rw [Nat.cast_add, Nat.cast_one] at a
      change adj n x + adj n y + (mass n (x+y) - mass n x - mass n y)
        ≤ ((n:ℤ)+1-2*((t:ℤ)+1))*(mass n x + mass n y)
      linarith only [z, a, ih t (x-y) h.2, pair n x y]

/-- For disjoint nonnegative laws the sum of adjacency forms over
unordered differences is at least -n times total squared mass. -/
theorem ceiling (n t k M D : ℤ) (positive : 0 < M)
    (lower : -n*M ≤ D) (high : D ≤ (n-2*t)*((k-1)*M)) :
    (2*t-n)*k ≤ 2*t := by
  apply le_of_mul_le_mul_right _ positive
  linarith

#print axioms upper
#print axioms spectral
#print axioms ceiling
end CenteredCube
