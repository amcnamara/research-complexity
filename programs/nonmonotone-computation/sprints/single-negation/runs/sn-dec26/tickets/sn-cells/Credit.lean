import Std

/- Equations (5) and (6). Demand is the positive part of the largest
   prefix sum, computed from the right. True marks a bad block. -/
namespace CellCredit

def demand : List Bool → Nat
  | [] => 0
  | true :: t => demand t + 2
  | false :: t => demand t - 1

def copies (a : Nat) (t : List Bool) := 2 ^ ((demand t - a + 1) / 2)

theorem good (a : Nat) (t : List Bool) :
    copies a (false :: t) = copies (a+1) t := by
  unfold copies
  rw [demand]
  congr 1
  omega

theorem bad (a : Nat) (t : List Bool) :
    copies a (true :: t) = if a < 2 then 2 * copies a t else copies (a-2) t := by
  unfold copies
  rw [demand]
  split
  · rw [Nat.mul_comm 2, ← Nat.pow_succ]
    congr 1
    omega
  · congr 1
    omega

structure Block where
  w : Nat
  z : Nat

def mark (b : Block) : Bool := decide (b.w < 2*b.z)

def sorted : Nat → List Block → Prop
  | _, [] => True
  | cap, b :: t => b.w ≤ cap ∧ b.z ≤ 2*b.w ∧ sorted b.w t

def keep : Nat → List Block → List Block
  | _, [] => []
  | k, b :: t =>
      if mark b && k > 0 then keep (k-1) t else b :: keep k t

def mass (f : Block → Nat) (t : List Block) := (t.map f).sum

/-- 'a' credits from earlier good blocks, each worth at least half
    the current cap. The first k bad blocks are omitted. -/
theorem balance (t : List Block) (cap a k : Nat) (s : sorted cap t)
    (enough : demand (t.map mark) ≤ a + 2*k) :
    2 * mass Block.z (keep k t) ≤ 2 * mass Block.w (keep k t) + a * cap := by
  induction t generalizing cap a k with
  | nil => simp [mass,keep]
  | cons b t ih =>
    obtain ⟨le,zbound,rest⟩ := s
    have larger := Nat.mul_le_mul_left a le
    rw [List.map_cons] at enough
    rw [keep]
    cases m : mark b with
    | false =>
      rw [m,demand] at enough
      have h := ih b.w (a+1) k rest (by omega)
      have small : 2*b.z ≤ b.w := Nat.le_of_not_gt (by simpa [mark] using m)
      rw [Nat.add_mul,Nat.one_mul] at h
      simp only [Bool.false_and, Bool.false_eq_true, if_false, mass,
        List.map_cons, List.sum_cons] at h ⊢
      omega
    | true =>
      rw [m,demand] at enough
      cases k with
      | zero =>
        have h := ih b.w (a-2) 0 rest (by omega)
        have e : a * b.w = (a-2)*b.w + 2*b.w := by
          rw [← Nat.add_mul, Nat.sub_add_cancel (by omega : 2 ≤ a)]
        simp only [Nat.lt_irrefl,decide_false,Bool.and_false,Bool.false_eq_true,
          if_false,mass,List.map_cons,List.sum_cons] at h ⊢
        omega
      | succ k =>
        have h := ih b.w a k rest (by omega)
        simp only [Nat.zero_lt_succ,decide_true,Bool.and_true,if_true,Nat.add_sub_cancel]
        omega

theorem remaining (t : List Block) (cap : Nat) (s : sorted cap t) :
    let k := (demand (t.map mark)+1)/2
    mass Block.z (keep k t) ≤ mass Block.w (keep k t) := by
  intro k
  have h := balance t cap 0 k s (by unfold k; omega)
  omega

/-- A layer has 1024 equally likely row and column choices.
    'r' counts the choices marked bad. -/
def total : List Nat → Nat → Nat
  | [], _ => 1
  | r :: t, a => (1024-r)*total t (a+1) +
      r*(if a < 2 then 2*total t a else total t (a-2))

theorem mix (r x y target : Nat) (few : r ≤ 128) (goodOnly : x ≤ target)
    (worst : 7*x+y ≤ 8*target) :
    (1024-r)*x + r*y ≤ 1024*target := by
  have h := Nat.add_le_add (Nat.mul_le_mul_left (1024-8*r) goodOnly)
    (Nat.mul_le_mul_left r worst)
  rw [Nat.mul_add r, ← Nat.mul_assoc r, ← Nat.add_assoc, ← Nat.add_mul,
    ← Nat.mul_assoc r, ← Nat.add_mul] at h
  rw [show 1024 - 8*r + r*7 = 1024-r by omega,
      show 1024 - 8*r + r*8 = 1024 by omega] at h
  exact h

/-- A direct moment bound using the potential 1 + 2^(-a).
    This bypasses the stopped-walk argument in the hand proof. -/
theorem moment (t : List Nat) (a : Nat) (small : ∀ r ∈ t, r ≤ 128) :
    2^a * total t a ≤ (2^a + 1) * 1024^t.length := by
  induction t generalizing a with
  | nil => simp [total]
  | cons r t ih =>
    have few := small r (by simp)
    have ok : ∀ j ∈ t, j ≤ 128 := fun j mem => small j (by simp [mem])
    have nonneg := Nat.zero_le (1024^t.length)
    have g := ih (a+1) ok
    rw [Nat.pow_succ, Nat.mul_comm (2^a) 2, Nat.add_mul, Nat.one_mul] at g
    simp only [Nat.mul_assoc 2 (2^a)] at g
    rw [total,List.length_cons,Nat.pow_succ, Nat.mul_comm _ 1024,
      Nat.mul_left_comm (2^a+1) 1024, Nat.mul_add (2^a),
      Nat.mul_left_comm (2^a) (1024-r), Nat.mul_left_comm (2^a) r]
    apply mix _ _ _ _ few
    · rw [Nat.add_mul,Nat.one_mul]
      omega
    rw [Nat.add_mul,Nat.one_mul]
    split
    · have b := ih a ok
      rw [Nat.add_mul,Nat.one_mul] at b
      rw [Nat.mul_left_comm (2^a) 2]
      have ub : 2^a * 1024^t.length ≤ 2 * 1024^t.length := by
        apply Nat.mul_le_mul_right
        exact Nat.pow_le_pow_right (by decide) (by omega : a ≤ 1)
      omega
    · have b := ih (a-2) ok
      rw [Nat.add_mul,Nat.one_mul] at b
      have e : 2^a = 4 * 2^(a-2) := by
        rw [show 4 = (2:Nat)^2 by decide, ← Nat.pow_add, Nat.add_sub_of_le (by omega : 2 ≤ a)]
      simp only [e, Nat.mul_assoc 4 (2^(a-2))] at g ⊢
      omega

theorem average (t : List Nat) (small : ∀ r ∈ t, r ≤ 128) :
    total t 0 ≤ 2 * 1024^t.length := by
  simpa using moment t 0 small

/-- Sum a function over independent single-block outcomes. At each
    step, r choices out of 1024 are bad. -/
def sumChoices : List Nat → (List Bool → Nat) → Nat
  | [], f => f []
  | r :: t, f => (1024-r)*sumChoices t (fun l => f (false :: l)) +
      r*sumChoices t (fun l => f (true :: l))

theorem double (t : List Nat) (f : List Bool → Nat) :
    sumChoices t (fun l => 2*f l) = 2*sumChoices t f := by
  induction t generalizing f with
  | nil => rfl
  | cons r t ih =>
    rw [sumChoices, sumChoices, ih (fun l => f (false :: l)), ih (fun l => f (true :: l))]
    rw [Nat.mul_add 2, Nat.mul_left_comm (1024-r) 2, Nat.mul_left_comm r 2]

theorem interpretation (t : List Nat) (a : Nat) :
    sumChoices t (copies a) = total t a := by
  induction t generalizing a with
  | nil => simp [sumChoices,total,copies,demand]
  | cons r t ih =>
    rw [sumChoices,total]
    by_cases h : a < 2
    · simp only [good,bad,if_pos h,double,ih]
    · simp only [good,bad,if_neg h,ih]

theorem choiceBound (t : List Nat) (small : ∀ r ∈ t, r ≤ 128) :
    sumChoices t (copies 0) ≤ 2 * 1024^t.length := by
  rw [interpretation]
  exact average t small

theorem badCount (w : Nat) (samples : List Nat)
    (sum : samples.sum = 64*w) :
    (samples.filter (fun z => decide (w < 2*z))).length ≤ 128 := by
  let bads (t : List Nat) := (t.filter (fun z => decide (w < 2*z))).length
  have cost (t : List Nat) : bads t * (w+1) ≤ 2*t.sum := by
    induction t with
    | nil => simp [bads]
    | cons z t ih =>
      by_cases h : w < 2*z
      · have e : bads (z :: t) = bads t + 1 := by simp [bads,h]
        rw [e,Nat.add_mul,Nat.one_mul,List.sum_cons]
        omega
      · have e : bads (z :: t) = bads t := by simp [bads,h]
        rw [e,List.sum_cons]
        omega
  have h := cost samples
  change bads samples ≤ 128
  rw [sum,Nat.mul_add,Nat.mul_one] at h
  apply Nat.le_of_not_gt
  intro gt
  have := Nat.mul_le_mul_right w (Nat.le_of_lt gt)
  omega

#print axioms choiceBound
#print axioms badCount
#print axioms good
#print axioms bad
#print axioms remaining
#print axioms average
end CellCredit
