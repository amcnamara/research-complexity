import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace MovingCarry

/-- The second digit of an integer count is the parity of its pairs. -/
theorem secondBit (x : ℕ) : x.choose 2 % 2 = x / 2 % 2 := by
  induction x with
  | zero => decide
  | succ x ih =>
    rw [Nat.choose_succ_succ, Nat.choose_one_right]
    change (x + x.choose 2) % 2 = (x+1) / 2 % 2
    rw [Nat.add_mod, ih]
    have h : x % 2 = 0 ∨ x % 2 = 1 := by omega
    rcases h with e | e <;> omega

theorem pairsAdd (x y : ℕ) :
    (x+y).choose 2 = x.choose 2 + y.choose 2 + x*y := by
  induction y with
  | zero => simp
  | succ y ih =>
    rw [← Nat.add_assoc, Nat.choose_succ_succ, ih, Nat.choose_succ_succ,
        Nat.choose_one_right, Nat.choose_one_right]
    ring

def weight : List (ℕ × ℕ) → ℕ
  | [] => 0
  | (x,y) :: t => x + y + weight t

def same : List (ℕ × ℕ) → ℕ
  | [] => 0
  | (x,y) :: t => x * y + same t

def mixed : List (ℕ × ℕ) → ℕ
  | [] => 0
  | (x,y) :: t => (x+y) * weight t + mixed t

/-- A single count loses exactly the cross terms between different slots. -/
theorem split (l : List (ℕ × ℕ))
    (bits : ∀ e ∈ l, e.1 ≤ 1 ∧ e.2 ≤ 1) :
    (weight l).choose 2 = same l + mixed l := by
  induction l with
  | nil => rfl
  | cons e t ih =>
    obtain ⟨x,y⟩ := e
    have h := bits (x,y) List.mem_cons_self
    have hx : x < 2 := Nat.lt_succ_of_le h.1
    have hy : y < 2 := Nat.lt_succ_of_le h.2
    have ht : ∀ e ∈ t, e.1 ≤ 1 ∧ e.2 ≤ 1 := fun e he => bits e (List.mem_cons_of_mem _ he)
    rw [weight, pairsAdd, pairsAdd, Nat.choose_eq_zero_of_lt hx,
        Nat.choose_eq_zero_of_lt hy, ih ht, same, mixed]
    ring

/-- The corrections may include any fixed offset, removed by the decoder. -/
theorem corrected (l : List (ℕ × ℕ))
    (bits : ∀ e ∈ l, e.1 ≤ 1 ∧ e.2 ≤ 1)
    (c s : ℕ) (right : c % 2 = mixed l % 2) :
    ((weight l + 2*(s+c)) / 2) % 2 = (s + same l) % 2 := by
  have h := secondBit (weight l)
  rw [split l bits] at h
  omega

/-- A threshold list contributes local weight plus a single signed value.
    Filling the complementary marks and unused slots fixes the background. -/
theorem padded (inside outside used n g : ℕ)
    (total : inside + outside = used) (cap : used ≤ n) :
    inside + g + outside + (n - used) = n + g := by omega

#print axioms secondBit
#print axioms pairsAdd
#print axioms split
#print axioms corrected
#print axioms padded

end MovingCarry
