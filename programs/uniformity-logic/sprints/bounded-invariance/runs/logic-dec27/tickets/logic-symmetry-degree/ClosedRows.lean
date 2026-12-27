import Std

namespace ClosedRows

-- Row columns in order, each digit paired with its vertical successor.
abbrev Columns := List (Nat × Nat)

def total (select : Nat × Nat → Nat) : Columns → Nat
  | [] => 0
  | d :: ds => select d + total select ds

-- mode = true means double, false means divide by three.
def checks (mode : Bool) : Columns → Int → Int → Prop
  | [], a, z => a = z
  | (x,y) :: ds, a, z =>
    ∃ b : Int, (if mode then 2*(x:Int) - y else (x:Int) - 3*y) = b - a ∧
      checks mode ds b z

theorem telescope (mode : Bool) (ds : Columns) (a z : Int)
    (ok : checks mode ds a z) :
    (if mode then 2*(total Prod.fst ds : Int) - total Prod.snd ds
     else (total Prod.fst ds : Int) - 3*total Prod.snd ds) = z - a := by
  induction ds generalizing a with
  | nil =>
    simp only [checks] at ok
    simp [total, ok]
  | cons d ds ih =>
    obtain ⟨x,y⟩ := d
    obtain ⟨b, step, rest⟩ := ok
    have h := ih b rest
    cases mode <;> simp only [total, Bool.false_eq_true, if_false, if_true] at * <;> omega

def Step (x y : Nat) : Prop := y = 2*x ∨ x = 3*y

theorem row (mode : Bool) (ds : Columns) (a : Int) (ok : checks mode ds a a) :
    Step (total Prod.fst ds) (total Prod.snd ds) := by
  have h := telescope mode ds a a ok
  cases mode <;> simp only [Bool.false_eq_true, if_false, if_true] at h
  · exact Or.inr (by omega)
  · exact Or.inl (by omega)

inductive Run : Nat → Nat → Nat → Prop where
  | start (x) : Run 0 x x
  | advance {r x y z} (past : Run r x y) (step : Step y z) : Run (r+1) x z

theorem scaled {r x y : Nat} (h : Run r x y) :
    ∃ i j : Nat, r = i + j ∧ 3^j * y = 2^i * x := by
  induction h with
  | start x => exact ⟨0,0,rfl,rfl⟩
  | @advance r x y z _ step ih =>
    obtain ⟨i,j,sz,eq⟩ := ih
    rcases step with h|h
    · refine ⟨i+1,j,by omega,?_⟩
      rw [h, Nat.mul_left_comm, eq, Nat.pow_succ, Nat.mul_comm (2^i) 2, Nat.mul_assoc]
    · refine ⟨i,j+1,by omega,?_⟩
      rw [Nat.pow_succ, Nat.mul_assoc, ← h, eq]

private theorem oddThree (j : Nat) : 3^j % 2 = 1 := by
  induction j with
  | zero => rfl
  | succ j ih => rw [Nat.pow_succ]; omega

theorem noCycle {r x : Nat} (hr : 0 < r) (hx : 0 < x) (run : Run r x x) : False := by
  obtain ⟨i,j,sz,eq⟩ := scaled run
  have h : 3^j = 2^i := Nat.eq_of_mul_eq_mul_right hx eq
  cases i with
  | zero =>
    cases j with
    | zero => omega
    | succ j => rw [Nat.pow_succ, Nat.pow_zero] at h; omega
  | succ i =>
    have odd := oddThree j
    rw [Nat.pow_succ] at h
    omega

#print axioms telescope
#print axioms row
#print axioms noCycle

end ClosedRows
