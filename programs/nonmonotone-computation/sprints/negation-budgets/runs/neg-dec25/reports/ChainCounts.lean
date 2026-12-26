import Std

/- The spill from rounding a finite tape can be paid by the number
   of witnessed prefixes, regardless of their discovery cost. -/
namespace ChainCounts

variable {X : Type}

def tally (f : X → Nat) : List X → Nat
  | [] => 0
  | a :: l => f a + tally f l

theorem term (l : List X) (f : X → Nat) (x : X) (hx : x ∈ l) :
    f x ≤ tally f l := by
  induction l with
  | nil => simp at hx
  | cons a l ih =>
    rw [tally]
    rcases List.mem_cons.mp hx with h | h
    · subst a; omega
    · have := ih h; omega

theorem hit (l : List X) (f : X → Nat) (h : 0 < tally f l) :
    ∃ y, 0 < f y := by
  induction l with
  | nil => simp [tally] at h
  | cons a l ih =>
    rw [tally] at h
    by_cases ha : 0 < f a
    · exact ⟨a, ha⟩
    · exact ih (by omega)

variable (xs : List X) (le : X → X → Bool) (T : X → Nat)

/-- xs enumerates the finite domain. A level i witness is an initial
    segment of length i, below x, with successive T values 1 through i. -/
def paths : Nat → X → Nat
  | 0, _ => 1
  | i + 1, x => tally (fun y =>
      if le y x && (T y == i + 1) then paths i y else 0) xs

/-- Append the actual input, including at the last transition. -/
theorem append (i : Nat) (x : X) (mem : x ∈ xs)
    (hself : le x x = true) (row : T x = i + 1) :
    paths xs le T i x ≤ paths xs le T (i+1) x := by
  rw [paths]
  have h := term xs (fun y =>
    if le y x && (T y == i + 1) then paths xs le T i y else 0) x mem
  simpa only [hself, row, beq_self_eq_true, Bool.and_self, if_true] using h

/-- U can be arbitrarily expensive. Only its order, range and parity
    matter. This induction is independent of how U was obtained. -/
theorem forcing (U : X → Nat) (mono : ∀ y x, le y x = true → U y ≤ U x)
    (par : ∀ x, U x % 2 = T x % 2) (i : Nat) (x : X)
    (live : 0 < paths xs le T i x) : i ≤ U x := by
  induction i generalizing x with
  | zero => omega
  | succ i ih =>
    rw [paths] at live
    obtain ⟨y, hy⟩ := hit xs _ live
    split at hy
    next h =>
      obtain ⟨hle, ht⟩ := Bool.and_eq_true _ _ |>.mp h
      have heq : T y = i + 1 := eq_of_beq ht
      have hi := ih y hy
      have hp := par y
      have hm := mono y x hle
      omega
    next => omega

theorem terminal (U : X → Nat) (mono : ∀ y x, le y x = true → U y ≤ U x)
    (par : ∀ x, U x % 2 = T x % 2) (B : Nat) (cap : ∀ x, U x < B)
    (x : X) : paths xs le T B x = 0 := by
  by_cases h : 0 < paths xs le T B x
  · have := forcing xs le T U mono par B x h
    have := cap x
    omega
  · omega

/-- The floors use the same denominator. The signed increment
    of the corrected totals strictly exceeds its ideal value. -/
theorem margin (i : Nat) (x : X) (mem : x ∈ xs)
    (hself : le x x = true) (row : T x = i + 1)
    (B A C a c : Int) (pos : 0 < B)
    (upper : A < B * a + B) (lower : B * c ≤ C) :
    let total : Nat → Int → Int :=
      fun j floor => floor + j + B * ((paths xs le T j x : Int) - 1)
    A - C < B * (total (i+1) a - total i c) := by
  dsimp only
  have h := append xs le T i x mem hself row
  have hcast : (paths xs le T i x : Int) - 1 ≤
      (paths xs le T (i+1) x : Int) - 1 := by omega
  have h' := Int.mul_le_mul_of_nonneg_left hcast (Int.le_of_lt pos)
  have step : a - c + 1 ≤
      a + ((i+1 : Nat) : Int) + B * ((paths xs le T (i+1) x : Int) - 1) -
      (c + (i : Int) + B * ((paths xs le T i x : Int) - 1)) := by omega
  have hstep := Int.mul_le_mul_of_nonneg_left step (Int.le_of_lt pos)
  rw [Int.mul_add, Int.mul_sub, Int.mul_one] at hstep
  omega

#print axioms append
#print axioms forcing
#print axioms terminal
#print axioms margin
end ChainCounts
