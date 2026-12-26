import Std

namespace NativeReuse

-- The tightness argument in (35), with rational weights scaled to integers.
theorem saturated (weights : List Nat) (unit : Nat)
    (bound : ∀ x ∈ weights, x ≤ unit)
    (hit : unit * weights.length ≤ weights.sum) :
    ∀ x ∈ weights, x = unit := by
  have cap : ∀ ys : List Nat, (∀ x ∈ ys, x ≤ unit) → ys.sum ≤ unit * ys.length := by
    intro ys
    induction ys with
    | nil => simp
    | cons y rest ih =>
      intro h
      have a := h y (by simp)
      have b := ih (fun x hx => h x (List.mem_cons_of_mem _ hx))
      simp only [List.sum_cons, List.length_cons, Nat.mul_succ]
      omega
  induction weights with
  | nil => simp
  | cons x xs ih =>
    have a := bound x (by simp)
    have b : ∀ y ∈ xs, y ≤ unit := fun y hy => bound y (List.mem_cons_of_mem _ hy)
    have c := cap xs b
    simp only [List.sum_cons, List.length_cons, Nat.mul_succ] at hit
    intro z hz
    rcases List.mem_cons.mp hz with e | e
    · omega
    · exact ih b (by omega) z e

-- A real row option has positive weight, the two dedicated pairs sum
-- to the common denominator, and the selector is the unique survivor.
theorem demand (unit row unused address idle demanding : Nat)
    (positive : 0 < row) (bucket : unused + address = unit)
    (pair : idle + demanding = unit)
    (first : row + unused ≤ unit) (second : address + idle ≤ unit)
    (edge : Prop) (last : ¬edge → demanding + unit ≤ unit) :
    edge := by
  apply Classical.byContradiction
  intro h
  have impossible := last h
  omega

-- A selected section has row lower bound and column upper bound given
-- by the very same positive mass. These two counts imply Hall's inequality.
theorem fractionalHall (mass rows cols flow : Nat) (pos : 0 < mass)
    (send : rows * mass ≤ flow) (receive : flow ≤ cols * mass) : rows ≤ cols :=
  Nat.le_of_mul_le_mul_right (Nat.le_trans send receive) pos

-- The rank construction (37). The disjunction uses only positive cuts.
def lifted (r H : Nat) (mark : Bool) := r + if mark then H else 0

theorem liftedCut (r t H : Nat) (mark : Bool) :
    t ≤ lifted r H mark ↔ (t ≤ r ∨ (mark = true ∧ t-H ≤ r)) := by
  cases mark <;> simp [lifted] <;> omega

theorem recoverLevel (r s H : Nat) (x y : Bool) (a : r < H) (b : s < H)
    (eq : lifted r H x = lifted s H y) : r = s := by
  cases x <;> cases y <;> simp [lifted] at eq <;> omega

theorem gap (r s H L : Nat) (b : s < L) :
    H + 1 + lifted s H false ≤ lifted r H true + L := by
  simp [lifted]
  omega

#print axioms saturated
#print axioms demand
#print axioms fractionalHall
#print axioms liftedCut
#print axioms recoverLevel
#print axioms gap
end NativeReuse
