import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-! Read the triangle backwards from the single tip (0,0). Each cell
    (r,j) has parents (r+1,j) and (r+1,j+1). Inactive coordinates are
    absent from this abstraction. -/
namespace RandomClock

def reached (seen : Nat → Nat → Bool) : Nat → Nat → Nat → Bool
  | 0, r, j => seen r j
  | h+1, r, j => reached seen h r j ||
    reached seen h (r+1) j || reached seen h (r+1) (j+1)

theorem propagation (seen : Nat → Nat → Bool) (h r j : Nat) :
    reached seen h r j = false ↔
      ∀ a ≤ h, ∀ b ≤ a, seen (r+a) (j+b) = false := by
  induction h generalizing r j with
  | zero => simp [reached]
  | succ h ih =>
    simp only [reached,Bool.or_eq_false_iff,ih]
    constructor
    · rintro ⟨⟨same,left⟩,right⟩ a ha b hb
      cases a with
      | zero => exact same 0 (by omega) b hb
      | succ a =>
        cases b with
        | zero =>
          simpa [Nat.add_assoc,Nat.add_comm,Nat.add_left_comm] using
            left a (by omega) 0 (by omega)
        | succ b =>
          simpa [Nat.add_assoc,Nat.add_comm,Nat.add_left_comm] using
            right a (by omega) b (by omega)
    intro all
    refine ⟨⟨fun a ha => all a (by omega),?_⟩,?_⟩
    · intro a ha b hb
      simpa [Nat.add_assoc,Nat.add_comm,Nat.add_left_comm] using
        all (a+1) (by omega) b (by omega)
    · intro a ha b hb
      simpa [Nat.add_assoc,Nat.add_comm,Nat.add_left_comm] using
        all (a+1) (by omega) (b+1) (by omega)

def cells : Nat → Nat
  | 0 => 0
  | t+1 => cells t + t+1

theorem tapsInCone (t : Nat) : 2*cells t = t*(t+1) := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [cells]
    nlinarith

theorem exponentUpper (t : Nat) : t^3 ≤ t*(2*cells t) := by
  rw [tapsInCone]
  nlinarith

/-- For any values of the parents, there is exactly one setting of all
    their private spare bits that hides every tap in all trials. -/
theorem spareUnique {I : Type} (parent : I → Bool) :
    ∃! spare : I → Bool, ∀ i, (parent i ^^ spare i) = false := by
  refine ⟨parent,by simp,?_⟩
  intro spare agrees
  funext i
  have h := agrees i
  cases hp : parent i <;> cases hs : spare i <;> simp_all

/-- The count of length T fair success sequences with fewer than
    r successes. -/
def fail : Nat → Nat → Nat
  | 0, r => if r = 0 then 0 else 1
  | t+1, r => fail t r + fail t (r-1)

theorem emptyGoal (t : Nat) : fail t 0 = 0 := by
  induction t <;> simp_all [fail]

theorem trialTail (t r : Nat) : 2^t * fail t r ≤ 2^r*3^t := by
  induction t generalizing r with
  | zero =>
    cases r with
    | zero => decide
    | succ r =>
      simp only [pow_zero,fail,Nat.succ_ne_zero,if_false,one_mul,mul_one]
      exact Nat.one_le_pow _ _ (by decide)
  | succ t ih =>
    cases r with
    | zero => simp [emptyGoal]
    | succ r =>
      have a := ih (r+1)
      have b := ih r
      rw [fail,Nat.succ_sub_one,pow_succ,pow_succ (2:Nat) r,pow_succ]
      rw [pow_succ] at a
      nlinarith

#print axioms propagation
#print axioms tapsInCone
#print axioms exponentUpper
#print axioms spareUnique
#print axioms trialTail
end RandomClock
