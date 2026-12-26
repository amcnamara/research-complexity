import Std

namespace Potentials

/- Integer units for finite potentials with a common denominator.
   Neither feasibility nor combination needs a sign assumption on reward. -/
variable {X : Type} {m : Nat} {b : Int}
abbrev Domain (X : Type) := Nat → X → Prop
abbrev Family (X : Type) := Nat → X → Int

structure Feasible (m : Nat) (D : Domain X) (U V : Family X) (b : Int) : Prop where
  first : ∀ x, V 0 x = 0
  last : ∀ x, V m x = b
  increment : ∀ i, i < m → ∀ x, D i x → V i x + U i x ≤ V (i+1) x

def glue (j : Nat) (P Q : Family X) : Family X :=
  fun i x => if i ≤ j then min (P i x) (Q i x) else max (P i x) (Q i x)

theorem combine {j : Nat} {D L R : Domain X} {P Q U : Family X}
    (hj : j < m) (left : Feasible m L U P b) (right : Feasible m R U Q b)
    (shared : ∀ i, i < m → i ≠ j → ∀ x, D i x → L i x ∧ R i x)
    (cover : ∀ x, D j x → L j x ∨ R j x) : Feasible m D U (glue j P Q) b := by
  constructor
  · intro x
    simp [glue, left.first, right.first]
  · intro x
    simp [glue, left.last, right.last]
  · intro i hi x h
    by_cases e : i = j
    · subst i
      unfold glue
      rw [if_pos (Nat.le_refl _), if_neg (by omega)]
      rcases cover x h with hL | hR
      · have := left.increment j hj x hL
        omega
      · have := right.increment j hj x hR
        omega
    obtain ⟨hL, hR⟩ := shared i hi e x h
    have := left.increment i hi x hL
    have := right.increment i hi x hR
    unfold glue
    split <;> split <;> omega

theorem cut (i j : Nat) (x : X) (P Q : Family X) (a : Int) :
    (a ≤ glue j P Q i x) ↔
    if i ≤ j then a ≤ P i x ∧ a ≤ Q i x else a ≤ P i x ∨ a ≤ Q i x := by
  unfold glue
  split <;> omega

/- A leaf vote count at boundary i is H i. Its minimum net increments
   are encoded by p (i+1) - p i. At the end we may raise the potential. -/
theorem normalize {D : Domain X} {H U : Family X} {p : Nat → Int}
    (len : 0 < m) (z : ∀ x, H 0 x = 0) (endH : ∀ x, H m x = 0)
    (start : p 0 = 0) (budget : -p m ≤ b)
    (net : ∀ i, i < m → ∀ x, D i x →
      p (i+1) - p i ≤ H (i+1) x - H i x - U i x) :
    Feasible m D U (fun i x => if i = m then b else H i x - p i) b := by
  constructor
  · intro x
    simp [Nat.ne_of_lt len, z, start]
  · intro x
    simp
  · intro i hi x hx
    have h := net i hi x hx
    simp only [if_neg (Nat.ne_of_lt hi)]
    split
    · rename_i e
      rw [e, endH] at h
      omega
    · omega

/- Aggregate expectations with denominators cleared. At each position
   right i is the outgoing potential on that position, left i the incoming.
   Across a link the earlier outgoing mean exceeds the next incoming one
   by at most the integrated drop d. -/
def sumBefore (u : Nat → Int) : Nat → Int
  | 0 => 0
  | k+1 => sumBefore u k + u k

theorem telescope {d : Int} (left right u : Nat → Int) (len : 0 < m)
    (start : left 0 = 0) (endB : right (m-1) = b)
    (inc : ∀ i, i < m → left i + u i ≤ right i)
    (link : ∀ i, i+1 < m → right i ≤ left (i+1) + d) :
    sumBefore u m ≤ b + (↑(m-1) : Int) * d := by
  have aux (k : Nat) (hk : k < m) :
      sumBefore u (k+1) ≤ right k + (↑k : Int) * d := by
    induction k with
    | zero =>
      have := inc 0 len
      simp [sumBefore]
      omega
    | succ k ih =>
      have a := ih (by omega)
      have h := inc (k+1) hk
      have l := link k hk
      rw [sumBefore, Int.natCast_succ, Int.add_mul, Int.one_mul]
      omega
  have h := aux (m-1) (by omega)
  rwa [endB, Nat.sub_add_cancel len] at h

#print axioms combine
#print axioms cut
#print axioms normalize
#print axioms telescope
end Potentials
