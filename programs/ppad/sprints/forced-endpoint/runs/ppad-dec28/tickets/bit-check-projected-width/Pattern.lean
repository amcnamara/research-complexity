import Mathlib.Data.Rat.Floor
import Mathlib.Tactic.Linarith

/- Count one specified switch pattern among the replicas carrying one
   specified term of a walk. A later partition can depend on all earlier
   choices. Only containment of the current event as a union of cells is
   required. The list below contains just those cell sizes. -/
namespace Pattern

def prob (p : ℚ) (plus : Bool) : ℚ := if plus then p else 1 - p

def takeCount (p : ℚ) (plus : Bool) (n : ℤ) : ℤ :=
  if plus then ⌊p * n⌋ else n - ⌊p * n⌋

theorem legal {p : ℚ} (hp : 0 ≤ p) (up : p ≤ 1) {n : ℤ} (hn : 0 ≤ n) :
    0 ≤ takeCount p true n ∧ 0 ≤ takeCount p false n ∧
    takeCount p true n + takeCount p false n = n := by
  have hq : (0:ℚ) ≤ n := Int.cast_nonneg.mpr hn
  have hlo := Int.floor_nonneg.mpr (mul_nonneg hp hq)
  have hhi := Int.floor_le_floor (mul_le_mul_of_nonneg_right up hq)
  rw [one_mul, Int.floor_intCast] at hhi
  simp only [takeCount, if_true, Bool.false_eq_true, if_false]
  omega

theorem cell (p : ℚ) (b : Bool) (n : ℤ) :
    |(takeCount p b n : ℚ) - prob p b * n| ≤ 1 := by
  have lo := Int.floor_le (p * n)
  have hi := Int.lt_floor_add_one (p * n)
  cases b <;> simp only [takeCount, prob, Bool.false_eq_true, if_false,
    if_true, Int.cast_sub, abs_le] <;> constructor <;> linarith

def mass : List ℤ → ℚ
  | [] => 0
  | n :: ns => n + mass ns

theorem pieces (p : ℚ) (b : Bool) (ns : List ℤ) :
    |mass (ns.map (takeCount p b)) - prob p b * mass ns| ≤ ns.length := by
  induction ns with
  | nil => simp [mass]
  | cons n ns ih =>
    have h := cell p b n
    rw [abs_le] at h ih
    simp only [List.map_cons, mass, List.length_cons, Nat.cast_add, Nat.cast_one, abs_le]
    constructor <;> linarith

/-- observed count, product probability, accumulated cell budget -/
inductive History (start : ℚ) : ℚ → ℚ → ℚ → Prop
  | initial : History start start 1 0
  | extend {old weight cost : ℚ} (hist : History start old weight cost)
      (cells : List ℤ) (cover : mass cells = old)
      (p : ℚ) (hp : 0 ≤ p) (up : p ≤ 1) (b : Bool) :
      History start (mass (cells.map (takeCount p b))) (prob p b * weight)
        (cost + cells.length)

theorem discrepancy {start actual weight budget : ℚ}
    (hist : History start actual weight budget) :
    |actual - weight * start| ≤ budget := by
  induction hist with
  | initial => simp
  | @extend old weight cost hist cells cover p hp up b ih =>
    have a := pieces p b cells
    rw [cover, abs_le] at a
    have h : 0 ≤ prob p b ∧ prob p b ≤ 1 := by
      cases b <;> simp only [prob, Bool.false_eq_true, if_true, if_false] <;>
        constructor <;> linarith
    have ctl : |prob p b * (old - weight * start)| ≤ cost := by
      rw [abs_mul, abs_of_nonneg h.1]
      exact (mul_le_of_le_one_left (abs_nonneg _) h.2).trans ih
    rw [abs_le] at ctl ⊢
    constructor <;> linarith

#print axioms legal
#print axioms pieces
#print axioms discrepancy
end Pattern
