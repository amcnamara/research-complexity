import Std

namespace Region.Flags

/-- A clause violation separates into two bits even if there are many
    atoms on each side of the cut. -/
theorem productFlag {I : Type} (inside : I → Prop) (atom : I → Prop) :
    (¬∃ i, atom i) ↔ (¬∃ i, inside i ∧ atom i) ∧ (¬∃ i, ¬inside i ∧ atom i) := by
  constructor
  · exact fun h => ⟨fun ⟨i,_,hi⟩ => h ⟨i,hi⟩,fun ⟨i,_,hi⟩ => h ⟨i,hi⟩⟩
  · rintro ⟨a,b⟩ ⟨i,h⟩
    by_cases pick : inside i
    · exact a ⟨i,pick,h⟩
    · exact b ⟨i,pick,h⟩

variable {I O : Type}

def total (f : I → Nat) : List I → Nat
  | [] => 0
  | i::is => f i + total f is

theorem add (f g : I → Nat) (is : List I) :
    total (fun i => f i + g i) is = total f is + total g is := by
  induction is with
  | nil => rfl
  | cons i is ih => simp only [total, ih]; omega

theorem flip (m : I → O → Nat) (is : List I) (os : List O) :
    total (fun i => total (m i) os) is =
    total (fun o => total (fun i => m i o) is) os := by
  induction is with
  | nil =>
    simp only [total]
    induction os with
    | nil => rfl
    | cons _ _ ih => rw [total, Nat.zero_add]; exact ih
  | cons i is ih =>
    simp only [total, ih]
    exact (add (m i) (fun o => total (fun j => m j o) is) os).symm

theorem upper (f : I → Nat) (is : List I) (b : Nat) (h : ∀ i ∈ is, f i ≤ b) :
    total f is ≤ is.length*b := by
  induction is with
  | nil => simp [total]
  | cons i is ih =>
    obtain ⟨a,c⟩ := List.forall_mem_cons.mp h
    rw [total, List.length_cons, Nat.succ_mul, Nat.add_comm _ b]
    exact Nat.add_le_add a (ih c)

/-- Double count first positions over every order. The row bound is the
    symmetry estimate from the size of the chosen support. -/
theorem earliest (m : I → O → Nat) (is : List I) (os : List O)
    (d cap : Nat) (nonempty : 0 < os.length)
    (frequent : ∀ i ∈ is, os.length ≤ d * total (m i) os)
    (few : ∀ o ∈ os, total (fun i => m i o) is ≤ cap) :
    is.length ≤ d * cap := by
  have lo : is.length * os.length ≤ d * total (fun i => total (m i) os) is := by
    clear few
    induction is with
    | nil => simp
    | cons i is ih =>
      obtain ⟨a,c⟩ := List.forall_mem_cons.mp frequent
      rw [total, List.length_cons, Nat.succ_mul, Nat.add_comm _ os.length, Nat.mul_add]
      exact Nat.add_le_add a (ih c)
  rw [flip] at lo
  have step := Nat.le_trans lo (Nat.mul_le_mul_left d (upper _ os cap few))
  rw [Nat.mul_comm os.length cap, ← Nat.mul_assoc] at step
  exact Nat.le_of_mul_le_mul_right step nonempty

#print axioms productFlag
#print axioms earliest
end Region.Flags
