import Std

/-! Coordinate restrictions and the three contractions in exchange.md.
    Equality of total times removes every strictly triangular term.
    The last theorem identifies all intermediate group labels uniquely. -/

namespace Controlled

variable {α : Type}

def time : List (Nat × α) → Nat
  | [] => 0
  | (a, _) :: xs => a + time xs

def step (g : α → α) (p : Nat × α) : Nat × α := (p.1, g p.2)

/-- The support below the diagonal is completely arbitrary. -/
def supp (g : α → α) (lower : (Nat × α) → (Nat × α) → Prop) :
    List (Nat × α) → List (Nat × α) → Prop
  | [], [] => True
  | (a, i) :: xs, (b, j) :: ys =>
      ((a < b ∧ lower (a, i) (b, j)) ∨ (a = b ∧ g i = j)) ∧ supp g lower xs ys
  | _, _ => False

theorem time_le (g : α → α) (lo : (Nat × α) → (Nat × α) → Prop)
    (xs ys : List (Nat × α)) (s : supp g lo xs ys) : time xs ≤ time ys := by
  induction xs generalizing ys with
  | nil => simp [time]
  | cons x xs ih =>
    rcases x with ⟨a, i⟩
    cases ys with
    | nil => simp [supp] at s
    | cons y ys =>
      rcases y with ⟨b, j⟩
      rw [supp] at s
      have h := ih ys s.2
      have ab : a ≤ b := s.1.elim (fun m => Nat.le_of_lt m.1) (fun m => Nat.le_of_eq m.1)
      simp only [time]
      omega

theorem slice (g : α → α) (lo : (Nat × α) → (Nat × α) → Prop)
    (xs ys : List (Nat × α)) (eq : time xs = time ys) :
    supp g lo xs ys ↔ xs.map (step g) = ys := by
  induction xs generalizing ys with
  | nil => cases ys <;> simp [supp]
  | cons x xs ih =>
    rcases x with ⟨a, i⟩
    cases ys with
    | nil => simp [supp]
    | cons y ys =>
      rcases y with ⟨b, j⟩
      simp only [time] at eq
      simp only [supp, List.map_cons, List.cons.injEq, step, Prod.mk.injEq]
      constructor
      · rintro ⟨h, tail⟩
        have le := time_le g lo xs ys tail
        rcases h with ⟨lt, _⟩ | ⟨e, map⟩
        · omega
        · exact ⟨⟨e, map⟩, (ih ys (by omega)).mp tail⟩
      · rintro ⟨⟨e, map⟩, tail⟩
        exact ⟨Or.inr ⟨e, map⟩, (ih ys (by omega)).mpr tail⟩

structure Perm (α : Type) where
  f : α → α
  rev : α → α
  left : ∀ x, rev (f x) = x
  right : ∀ x, f (rev x) = x

def inv (g : Perm α) : Perm α := ⟨g.rev, g.f, g.right, g.left⟩

def mul (g h : Perm α) : Perm α :=
  ⟨fun x => g.f (h.f x), fun x => h.rev (g.rev x),
   fun x => by simp only [g.left, h.left], fun x => by simp only [h.right, g.right]⟩

def low (g h : Perm α) := (g, mul g h)
def high (u v : Perm α) := (inv (mul (inv v) u), v)
def last (h v : Perm α) := (h, inv (mul h (inv v)))

/-- No commutativity assumption. -/
theorem swap (g h : Perm α) :
    last (high g (mul g h)).1 (high g (mul g h)).2 = (h, g) := by
  have mid : high g (mul g h) = (h, mul g h) := by
    simp only [high, mul, inv, g.left]
  rw [mid]
  simp only [last, inv, mul, h.right]

theorem chain (g h : Perm α) (p q out : Perm α × Perm α) :
    (low g h = p ∧ high p.1 p.2 = q ∧ last q.1 q.2 = out) ↔
    (p = low g h ∧ q = high g (mul g h) ∧ out = (h, g)) := by
  constructor
  · rintro ⟨rfl, rfl, rfl⟩
    exact ⟨rfl, rfl, swap g h⟩
  · rintro ⟨rfl, rfl, rfl⟩
    exact ⟨rfl, rfl, swap g h⟩

#print axioms slice
#print axioms swap
#print axioms chain
end Controlled
