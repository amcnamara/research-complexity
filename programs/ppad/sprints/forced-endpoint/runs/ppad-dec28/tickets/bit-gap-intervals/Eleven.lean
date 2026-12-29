import Mathlib.Data.Nat.Choose.Lucas
import Mathlib.Data.ZMod.Basic

/- Fixed certificate for the finer table. All powers of two use
   the same 63 binomial products. -/
namespace Finer

abbrev Triple := ℕ × ℕ × ℕ

def terms : List Triple :=
  [(0,0,12), (0,3,0), (0,3,1), (0,3,6), (0,3,8), (0,3,9),
   (0,4,2), (0,4,4), (0,4,8), (0,5,5), (0,8,0), (0,8,2),
   (1,0,11), (1,2,1), (1,2,3), (1,2,6), (1,2,7), (1,3,5),
   (1,4,5), (1,5,4), (1,6,1), (1,6,3), (1,8,3), (2,1,5),
   (2,1,7), (2,2,1), (2,2,3), (2,3,0), (2,3,1), (2,3,2),
   (2,3,3), (2,3,4), (2,4,4), (2,4,5), (2,6,1), (2,6,3),
   (2,7,0), (2,7,1), (2,7,2), (3,0,4), (3,0,5), (3,0,6),
   (3,0,7), (3,1,4), (3,1,5), (3,2,4), (3,2,5), (4,0,2),
   (4,0,5), (4,2,3), (4,3,0), (4,3,1), (4,4,2), (5,0,3),
   (5,0,4), (5,1,4), (5,2,1), (6,2,1), (7,2,0), (7,2,1),
   (7,2,2), (8,0,2), (9,0,3)]

def entry (x i : ℕ) : Bool := (x &&& i) == i

def value (x y w : ℕ) : List Triple → Bool
  | [] => false
  | (i,j,k) :: tail => xor (entry x i && entry y j && entry w k) (value x y w tail)

def order (t : Triple) := t.1 + t.2.1 + t.2.2

set_option maxRecDepth 6000
set_option maxHeartbeats 4000000

theorem costs : (∀ t ∈ terms, order t ≤ 12) ∧ terms.length = 63 := by decide

theorem table : ∀ x y r : Fin 11, x.val + y.val < 11 → r.val ≤ x.val →
    x.val + y.val ≤ 3*r.val+2 → y.val ≤ 2*x.val+1 →
    value x.val (8+y.val) (14+r.val) terms = true ∧
    value y.val (8+x.val) (13-r.val) terms = false := by
  decide

/-- At scale one the sharper exact margin is available. -/
def atSix : List Triple :=
  [(0,0,0), (0,0,3), (0,0,6), (0,1,5), (0,2,4), (0,4,0),
   (0,4,1), (0,5,1), (2,0,3), (2,2,1), (4,0,1), (4,1,1)]

def atTwelve : List Triple :=
  [(0,0,10), (0,0,12), (0,3,9), (0,4,1), (0,4,2), (0,4,3),
   (0,4,8), (0,7,3), (0,8,0), (0,8,1), (0,8,3), (0,11,1),
   (2,2,4), (2,2,5), (2,2,6), (2,2,7), (2,3,3), (2,3,5),
   (2,4,3), (2,4,5), (4,0,1), (4,0,3), (4,0,5), (4,0,7),
   (4,2,4), (4,2,5), (4,3,1), (4,3,3), (4,4,1), (4,4,2),
   (8,0,1), (8,0,3), (8,3,1)]

theorem exactCosts :
    (∀ t ∈ atSix, order t ≤ 6) ∧ (∀ t ∈ atTwelve, order t ≤ 12) := by decide

theorem six : ∀ x y r : Fin 6, x.val + y.val < 6 → r.val ≤ x.val →
    x.val + y.val ≤ 3*r.val+1 →
    value (6+x.val) y.val (7+r.val) atSix = true ∧
    value (6+y.val) x.val (6-r.val) atSix = false := by
  decide

theorem twelve : ∀ x y r : Fin 12, x.val + y.val < 12 → r.val ≤ x.val →
    x.val + y.val ≤ 3*r.val+1 →
    value x.val (8+y.val) (13+r.val) atTwelve = true ∧
    value y.val (8+x.val) (12-r.val) atTwelve = false := by
  decide

lemma digit (x i : ℕ) : (x.choose i % 2 = 1) ↔ i%2 ≤ x%2 ∧ (x/2).choose (i/2) % 2 = 1 := by
  have h := Choose.choose_modEq_choose_mod_mul_choose_div_nat (n := x) (k := i) (p := 2)
  unfold Nat.ModEq at h
  rw [h]
  have a : x % 2 = 0 ∨ x % 2 = 1 := by omega
  have b : i % 2 = 0 ∨ i % 2 = 1 := by omega
  rcases a with a|a <;> rcases b with b|b <;> rw [a,b] <;> simp

theorem entry_ok (x i : ℕ) : entry x i = true ↔ x.choose i % 2 = 1 := by
  by_cases h : i = 0
  · simp [h,entry]
  have ih := entry_ok (x/2) (i/2)
  simp only [entry, beq_iff_eq] at ih ⊢
  rw [digit, ← ih, ← Nat.and_div_two]
  have hmod : (x &&& i) % 2 = 1 ↔ x%2 = 1 ∧ i%2 = 1 := Nat.and_mod_two_eq_one
  omega
termination_by i
decreasing_by omega

#print axioms entry_ok
#print axioms exactCosts
#print axioms six
#print axioms twelve
#print axioms costs
#print axioms table
end Finer
