import Std

/-! Count the ordered pairs of independent completions of the same partial
    word. All fibers have equal size in the application. In each fiber,
    e counts wrong seeds, r counts selections, u counts their intersection.
    Dividing transfer by the squared number of seeds gives the moment bound. -/
namespace ConditionalSelection

structure Counts where
  u : Nat
  e : Nat
  r : Nat
  wrong : u ≤ e
  chosen : u ≤ r

def joint (a : Counts) := a.e * a.r

def total (f : Counts → Nat) : List Counts → Nat
  | [] => 0
  | c :: rest => f c + total f rest

private theorem squareAux (a b : Nat) (le : a ≤ b) :
    a * b + a * b ≤ a * a + b * b := by
  obtain ⟨c, rfl⟩ := Nat.exists_eq_add_of_le le
  simp only [Nat.mul_add, Nat.add_mul, Nat.mul_comm, Nat.mul_assoc, Nat.mul_left_comm]
  omega

private theorem pair (a b : Counts) :
    a.u * b.u + a.u * b.u ≤ joint a + joint b := by
  have h : a.u * b.u + a.u * b.u ≤ a.u * a.u + b.u * b.u := by
    rcases Nat.le_total a.u b.u with l | l
    · exact squareAux _ _ l
    · rw [Nat.mul_comm a.u b.u, Nat.add_comm (a.u * a.u)]
      exact squareAux _ _ l
  exact Nat.le_trans h (Nat.add_le_add (Nat.mul_le_mul a.wrong a.chosen)
                                         (Nat.mul_le_mul b.wrong b.chosen))

private theorem oneRow (a : Counts) (s : List Counts) :
    a.u * total Counts.u s + a.u * total Counts.u s ≤
      s.length * joint a + total joint s := by
  induction s with
  | nil => simp [total]
  | cons b s ih =>
    have ab := pair a b
    simp only [total, List.length_cons, Nat.succ_mul, Nat.mul_add]
    omega

private theorem rectangle (s t : List Counts) :
    total Counts.u s * total Counts.u t + total Counts.u s * total Counts.u t ≤
      t.length * total joint s + s.length * total joint t := by
  induction s with
  | nil => simp [total]
  | cons a s ih =>
    have row := oneRow a t
    simp only [total, List.length_cons, Nat.succ_mul, Nat.mul_add, Nat.add_mul]
    omega

theorem transfer (s : List Counts) :
    total Counts.u s * total Counts.u s ≤ s.length * total joint s := by
  have h := rectangle s s
  omega

#print axioms transfer
end ConditionalSelection
