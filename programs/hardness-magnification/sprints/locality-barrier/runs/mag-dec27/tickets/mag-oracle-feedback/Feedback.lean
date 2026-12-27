import Std

namespace ConditionalReset

/-- f is the source after fixing its earlier arguments.
    k is the head given its other, possibly later, arguments. -/
def code (f : Bool → Bool) (k : Bool → Bool → Bool) (z a : Bool) : Bool :=
  if f false = f true then z else k a (f z)

def atAdd (f : Bool → Bool) (c : Bool) : Bool :=
  if f false = f true then xor c (f false) else f false

def atHead (f : Bool → Bool) (k : Bool → Bool → Bool) (c : Bool) : Bool :=
  if f false = f true then k false (f false) else c

/-- The additive exit is decoded without knowing even the head's other arguments. -/
theorem localReplay (f : Bool → Bool) (k : Bool → Bool → Bool)
    (stall : f false = f true → k false (f false) = k true (f false)) (z a : Bool) :
    atAdd f (code f k z a) = xor z (f z) ∧
    atHead f k (code f k z a) = k a (f z) := by
  cases z <;> cases a <;> cases h : f false <;> cases g : f true <;>
    simp_all [code, atAdd, atHead]

#print axioms localReplay

/-- At update i, the control is v with required value b.
    The controls using its first predecessor and its result ask for ru and ri. -/
theorem mismatch (x u v c b ru ri : Bool)
    (bad : x ≠ xor (xor ri ru) c) :
    v ≠ b ∨ u ≠ ru ∨ (xor (xor x u) c && decide (v = b)) ≠ ri := by
  by_cases h : v = b
  · by_cases k : u = ru
    · subst v
      subst u
      cases x <;> cases ri <;> cases ru <;> cases c <;> simp_all
    · exact Or.inr (Or.inl k)
  · exact Or.inl h

#print axioms mismatch
end ConditionalReset

namespace SwitchBudget

def w (b : Bool) : Nat := if b then 1 else 0
def d (p q : Bool) : Nat := w (xor p q)

/-- The enabling pairs after the input signs are 11 and 00.
    XORs at the outputs encode the update signs and the private bits. -/
theorem motion (a b u v x y : Bool) :
    d (xor x (a && b)) (u && v) + d (xor y (!a && !b)) (!u && !v)
    ≤ d a u + d b v + (w x + w y) := by
  cases a <;> cases b <;> cases u <;> cases v <;> cases x <;> cases y <;> decide

variable {V : Type}

structure GatePair (V : Type) where
  a : V
  b : V
  i : V
  j : V

def srcs (gs : List (GatePair V)) := gs.flatMap fun g => [g.a,g.b]
def dsts (gs : List (GatePair V)) := gs.flatMap fun g => [g.i,g.j]
def mass (f : V → Nat) (xs : List V) := (xs.map f).sum

theorem total (err raw : V → Nat) (gs : List (GatePair V))
    (step : ∀ g ∈ gs, err g.i + err g.j ≤ err g.a + err g.b + (raw g.i + raw g.j)) :
    mass err (dsts gs) ≤ mass err (srcs gs) + mass raw (dsts gs) := by
  induction gs with
  | nil => simp [mass, srcs, dsts]
  | cons g gs ih =>
    have e := step g (by simp)
    have t := ih (fun j hj => step j (by simp [hj]))
    simp [mass, srcs, dsts] at t ⊢
    omega

private theorem sameSum {xs ys : List Nat} (p : xs.Perm ys) : xs.sum = ys.sum := by
  induction p with
  | nil => rfl
  | cons _ _ h => simp [h]
  | swap => simp [Nat.add_left_comm]
  | trans _ _ h k => exact h.trans k

private theorem splitSum (xs ys : List Nat) : (xs ++ ys).sum = xs.sum + ys.sum := by
  induction xs with
  | nil => simp
  | cons _ _ h => simp [h, Nat.add_assoc]

/-- The permutation and the zero term express the two decompositions
    of the kept vertices and agreement outside the destinations. -/
theorem support (err raw : V → Nat) (gs : List (GatePair V)) (fixed boundary : List V)
    (cover : (dsts gs ++ fixed).Perm (srcs gs ++ boundary))
    (zero : mass err fixed = 0)
    (step : ∀ g ∈ gs, err g.i + err g.j ≤ err g.a + err g.b + (raw g.i + raw g.j)) :
    mass err boundary ≤ mass raw (dsts gs) := by
  have sum := sameSum (cover.map err)
  have bound := total err raw gs step
  simp only [List.map_append, splitSum] at sum
  unfold mass at zero bound ⊢
  omega

/-- At switch destinations the reading uses the uncorrected earlier values.
    Other readers may apply exactly the boundary support before reading. -/
abbrev Word (V : Type) := V → Bool

def readAt (switch : V → Bool) (e u : Word V) (i j : V) : Bool :=
  if switch i then u j else xor (u j) (e j)

theorem uniqueReplay (time : V → Nat) (switch : V → Bool)
    (F : V → Word V → Bool)
    (order : ∀ i p q, (∀ j, time j < time i → p j = q j) → F i p = F i q)
    (e u v : Word V)
    (hu : ∀ i, u i = F i (readAt switch e u i))
    (hv : ∀ i, v i = F i (readAt switch e v i)) : u = v := by
  have eq : ∀ n, ∀ i, time i < n → u i = v i := by
    intro n
    induction n with
    | zero => intro i hi; omega
    | succ n ih =>
      intro i hi
      rw [hu i, hv i]
      apply order
      intro j hj
      simp [readAt, ih j (by omega)]
  funext i
  exact eq (time i + 1) i (by omega)

#print axioms motion
#print axioms total
#print axioms support
#print axioms uniqueReplay
end SwitchBudget

namespace TriplePolicy

/-- Site zero is hidden. Positions in the unprotected set contribute
    their reference bits to y, with zero for the other entries. -/
def guess (y0 y1 y2 : Bool) : Bool := y0 && !(y1 || y2)

def decode (x0 x1 x2 y0 y1 y2 : Bool) :=
  if x1 || x2 then x0 else guess y0 y1 y2

/-- Compare any two legal choices, rotated to the first two positions. -/
theorem atMostOne (a b c x y z : Bool) :
    decode a b c x y z = a ∨ decode b a c y x z = b := by
  cases a <;> cases b <;> cases c <;> cases x <;> cases y <;> cases z <;> decide

/-- If all unprotected entries match their reference, any choice works.
    u and v give the membership of the other two positions. -/
theorem safe (a b c u v : Bool) : decode a b c a (b && u) (c && v) = a := by
  cases a <;> cases b <;> cases c <;> cases u <;> cases v <;> decide

theorem survives (a b x y z : Bool) :
    decode a false false x y z = decode b false false x y z := by
  rfl

#print axioms atMostOne
#print axioms safe
#print axioms survives
end TriplePolicy
