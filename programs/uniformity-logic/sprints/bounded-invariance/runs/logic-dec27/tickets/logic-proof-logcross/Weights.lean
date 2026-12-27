import Std

/- Natural weights for finite paths. Use distinct entries of S, with R a
   common multiple of all block sizes. Resampling from a block of size N
   gives each member R/N parallel choices. A list of partitions is given
   nearest first, so its tail describes the more distant cuts. -/
namespace LogWeights

variable {V G : Type}

def total (s : List V) (f : V → Nat) : Nat :=
  (s.map f).sum

private theorem scale (s : List V) (c : Nat) (f : V → Nat) :
    total s (fun v => c * f v) = c * total s f := by
  induction s with
  | nil => simp [total]
  | cons v s ih => simp [total, Nat.mul_add] at ih ⊢; exact ih

private theorem ones (s : List V) : total s (fun _ => 1) = s.length := by
  induction s with
  | nil => rfl
  | cons v s ih =>
    unfold total at *
    simp [ih, Nat.add_comm]

structure Part (V G : Type) where
  key : V → G
  mult : G → Nat

variable [DecidableEq G]

def block (s : List V) (p : Part V G) (y : V) : List V :=
  s.filter fun x => decide (p.key x = p.key y)

def weight (p : Part V G) (x y : V) : Nat :=
  if p.key x = p.key y then p.mult (p.key y) else 0

theorem symmetric (p : Part V G) (x y : V) : weight p x y = weight p y x := by
  by_cases h : p.key x = p.key y
  · simp [weight, h]
  · simp [weight, h, Ne.symm h]

theorem column (s : List V) (p : Part V G) (y : V) (f : V → Nat) :
    total s (fun x => weight p x y * f x) =
    p.mult (p.key y) * total (block s p y) f := by
  induction s with
  | nil => simp [block, total]
  | cons x s ih =>
    unfold total block at *
    by_cases h : p.key x = p.key y
    · simp [weight, h, Nat.mul_add] at ih ⊢; exact ih
    · simp [weight, h] at ih ⊢; exact ih

def balanced (s : List V) (R : Nat) (p : Part V G) : Prop :=
  ∀ y, p.mult (p.key y) * (block s p y).length = R

def arrivals (s : List V) : List (Part V G) → V → Nat
  | [], _ => 1
  | p :: ps, y => total s fun x => arrivals s ps x * weight p x y

theorem flat (s : List V) (R : Nat) (ps : List (Part V G))
    (ok : ∀ p ∈ ps, balanced s R p) (y : V) :
    arrivals s ps y = R ^ ps.length := by
  induction ps generalizing y with
  | nil => simp [arrivals]
  | cons p ps ih =>
    have hu := ih (fun q h => ok q (.tail _ h))
    have hw := column s p y (fun _ => 1)
    simp only [Nat.mul_one, ones, ok p (.head _) y] at hw
    simp only [arrivals, hu, scale, hw, List.length_cons, Nat.pow_succ]

/- After the other side of a cut is fixed, y is its adjacent vector. For
   every choice of the distant probe, the conditional bad weight is at
   most 1/r of the whole weight if the event is that rare in this block. -/
theorem conditional (s : List V) (R r : Nat) (ps : List (Part V G))
    (ok : ∀ p ∈ ps, balanced s R p) (cut : Part V G) (y : V)
    (f : V → Nat) (rare : r * total (block s cut y) f ≤ (block s cut y).length) :
    r * total s (fun x => arrivals s ps x * weight cut x y * f x) ≤
      arrivals s (cut :: ps) y := by
  have hu := flat s R ps ok
  have hw := column s cut y (fun _ => 1)
  simp only [Nat.mul_one, ones] at hw
  rw [arrivals]
  simp only [hu, Nat.mul_assoc, scale, column, hw]
  rw [Nat.mul_left_comm r, Nat.mul_left_comm r]
  exact Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ rare)

#print axioms symmetric
#print axioms flat
#print axioms conditional
end LogWeights
