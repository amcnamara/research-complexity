import Std

/- A second, binomial-free lower bound on the number of paid scans.
   All sums below use counting measure on the Boolean cube. -/
namespace Ballot

abbrev Word := List Bool

def total : Nat → (Word → Nat) → Nat
  | 0, f => f []
  | n+1, f => total n (fun w => f (false :: w)) + total n (fun w => f (true :: w))

theorem monotone (n : Nat) {f g : Word → Nat} (h : ∀ w, f w ≤ g w) :
    total n f ≤ total n g := by
  induction n generalizing f g with
  | zero => exact h []
  | succ n ih =>
    rw [total, total]
    exact Nat.add_le_add (ih (fun w => h (false :: w))) (ih (fun w => h (true :: w)))

theorem linear (n : Nat) (a : Nat) (f : Word → Nat) :
    total n (fun w => a * f w) = a * total n f := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih =>
    rw [total, total, Nat.mul_add]
    rw [ih (fun w => f (false :: w)), ih (fun w => f (true :: w))]

theorem sum (n : Nat) (f g : Word → Nat) :
    total n (fun w => f w + g w) = total n f + total n g := by
  induction n generalizing f g with
  | zero => rfl
  | succ n ih =>
    rw [total, total, total, ih (fun w => f (false :: w)) (fun w => g (false :: w)),
      ih (fun w => f (true :: w)) (fun w => g (true :: w))]
    omega

theorem lastBit (n : Nat) (f : Word → Nat) :
    total (n+1) f = total n (fun w => f (w ++ [false])) +
                     total n (fun w => f (w ++ [true])) := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih =>
    rw [total, ih (fun w => f (false :: w)), ih (fun w => f (true :: w)),
      total, total]
    simp only [List.cons_append]
    omega

theorem reverse (n : Nat) (f : Word → Nat) :
    total n (fun w => f w.reverse) = total n f := by
  induction n generalizing f with
  | zero => rfl
  | succ n ih =>
    rw [total, lastBit n f]
    simp only [List.reverse_cons]
    rw [ih (fun w => f (w ++ [false])), ih (fun w => f (w ++ [true]))]

def Increasing (f : Word → Nat) : Prop :=
  ∀ u v : Word, f (u ++ false :: v) ≤ f (u ++ true :: v)

theorem fixBit {f : Word → Nat} (h : Increasing f) (b : Bool) :
    Increasing (fun w => f (b :: w)) := by
  exact fun u v => h (b :: u) v

theorem rear {f : Word → Nat} (h : Increasing f) :
    Increasing (fun w => f w.reverse) := by
  intro u v
  simpa using h v.reverse u.reverse

theorem twoValues {a b c d : Nat} (ab : a ≤ b) (cd : c ≤ d) :
    (a+b)*(c+d) ≤ 2*(a*c + b*d) := by
  obtain ⟨x, rfl⟩ := Nat.exists_eq_add_of_le ab
  obtain ⟨y, rfl⟩ := Nat.exists_eq_add_of_le cd
  simp only [Nat.add_mul, Nat.mul_add]
  omega

theorem harris (n : Nat) {f g : Word → Nat} (u : Increasing f) (v : Increasing g) :
    total n f * total n g ≤ 2^n * total n (fun w => f w * g w) := by
  induction n generalizing f g with
  | zero => simp [total]
  | succ n ih =>
    have l := ih (fixBit u false) (fixBit v false)
    have r := ih (fixBit u true) (fixBit v true)
    have a : total n (fun w => f (false :: w)) ≤ total n (fun w => f (true :: w)) :=
      monotone n (fun w => u [] w)
    have b : total n (fun w => g (false :: w)) ≤ total n (fun w => g (true :: w)) :=
      monotone n (fun w => v [] w)
    rw [total, total, total, Nat.pow_succ, Nat.mul_comm (2^n), Nat.mul_assoc,
      Nat.mul_add (2^n)]
    exact Nat.le_trans (twoValues a b) (Nat.mul_le_mul_left 2 (Nat.add_le_add l r))


/- Distance above the absorbing barrier. Start at 1 for the event that
   all prefix sums of the middle word are nonnegative. -/
def advance : Nat → Bool → Nat
  | 0, _ => 0
  | k+1, false => k
  | k+1, true => k+2

def walk (k : Nat) (w : Word) := w.foldl advance k

def live (w : Word) := if walk 1 w = 0 then 0 else 1

def both (w : Word) := live w * live w.reverse

theorem ordered {a b : Nat} (h : a ≤ b) (w : Word) :
    walk a w ≤ walk b w := by
  induction w generalizing a b with
  | nil => exact h
  | cons bit w ih =>
    apply ih (a := advance a bit) (b := advance b bit)
    cases a <;> cases b <;> cases bit <;> simp only [advance] <;> omega

theorem liveIncreasing : Increasing live := by
  intro u v
  have better : advance (walk 1 u) false ≤ advance (walk 1 u) true := by
    cases walk 1 u <;> simp [advance]
  have h := ordered better v
  simp only [live, walk, List.foldl_append, List.foldl_cons] at *
  split <;> split <;> omega

theorem pairCount (n : Nat) :
    total n live * total n live ≤ 2^n * total n both := by
  have r := harris n liveIncreasing (rear liveIncreasing)
  rwa [reverse] at r

theorem first (n k : Nat) :
    total n (walk k) = 2^n * k := by
  induction n generalizing k with
  | zero => simp [total, walk]
  | succ n ih =>
    change total n (walk (advance k false)) + total n (walk (advance k true)) = _
    rw [ih, ih, ← Nat.mul_add, Nat.pow_succ, Nat.mul_assoc]
    congr 1
    cases k <;> simp only [advance] <;> omega

theorem thirdStep (k : Nat) :
    advance k false ^ 3 + advance k true ^ 3 = k^3+k^3 + 6*k := by
  cases k with
  | zero => rfl
  | succ k =>
    simp only [advance]
    simp only [Nat.pow_succ, Nat.pow_zero, show (6:Nat) = 3+3 from rfl,
      show (3:Nat) = 2+1 from rfl, show (2:Nat) = 1+1 from rfl, Nat.add_mul,
      Nat.mul_add, Nat.mul_one, Nat.one_mul, Nat.mul_assoc, Nat.mul_left_comm,
      Nat.mul_comm] <;> omega

theorem third (n k : Nat) :
    total n (fun w => walk k w ^ 3) = 2^n * (k^3 + 3*n*k) := by
  induction n generalizing k with
  | zero => simp [total, walk]
  | succ n ih =>
    change total n (fun w => walk (advance k false) w ^ 3) +
      total n (fun w => walk (advance k true) w ^ 3) = _
    have linearStep : advance k false + advance k true = 2*k := by
      cases k <;> simp only [advance] <;> omega
    rw [ih, ih, ← Nat.mul_add, Nat.pow_succ 2 n, Nat.mul_assoc (2^n)]
    congr 1
    rw [Nat.add_add_add_comm, thirdStep, ← Nat.mul_add (3*n), linearStep]
    simp only [Nat.pow_succ, Nat.pow_zero, show (6:Nat) = 3+3 from rfl,
      show (3:Nat) = 2+1 from rfl, show (2:Nat) = 1+1 from rfl, Nat.add_mul,
      Nat.mul_add, Nat.mul_one, Nat.one_mul, Nat.mul_assoc, Nat.mul_left_comm,
      Nat.mul_comm] <;> omega


theorem cubic (x y : Nat) : (3*y*y)*x ≤ x^3 + 2*y^3 := by
  rcases Nat.le_total x y with h | h
  · obtain ⟨z, rfl⟩ := Nat.exists_eq_add_of_le h
    simp only [Nat.pow_succ, Nat.pow_zero, show (6:Nat) = 3+3 from rfl,
      show (3:Nat) = 2+1 from rfl, show (2:Nat) = 1+1 from rfl, Nat.add_mul,
      Nat.mul_add, Nat.mul_one, Nat.one_mul, Nat.mul_assoc, Nat.mul_left_comm,
      Nat.mul_comm] <;> omega
  · obtain ⟨z, rfl⟩ := Nat.exists_eq_add_of_le h
    simp only [Nat.pow_succ, Nat.pow_zero, show (6:Nat) = 3+3 from rfl,
      show (3:Nat) = 2+1 from rfl, show (2:Nat) = 1+1 from rfl, Nat.add_mul,
      Nat.mul_add, Nat.mul_one, Nat.one_mul, Nat.mul_assoc, Nat.mul_left_comm,
      Nat.mul_comm] <;> omega

theorem point (a m : Nat) (w : Word) :
    (3*m*m*a)*walk 1 w ≤ a^3*(walk 1 w)^3 + (2*m^3)*live w := by
  unfold live
  split
  · rename_i h
    simp [h]
  · rw [Nat.mul_assoc (3*m*m), ← Nat.mul_pow, Nat.mul_one]
    exact cubic _ _

theorem nonempty (n : Nat) (f : Word → Nat)
    (ok : 0 < f (List.replicate n true)) : 0 < total n f := by
  induction n generalizing f with
  | zero => exact ok
  | succ n ih =>
    rw [List.replicate_succ] at ok
    have := ih (fun w => f (true :: w)) ok
    rw [total]
    omega

theorem alive (n : Nat) : 0 < total n live := by
  have pos (k : Nat) : 0 < walk (k+1) (List.replicate n true) := by
    induction n generalizing k with
    | zero => exact Nat.succ_pos _
    | succ n ih =>
      rw [List.replicate_succ]
      exact ih (k+1)
  apply nonempty
  simp [live, Nat.ne_of_gt (pos 0)]

theorem cancel {a m r : Nat} (ha : 0 < a) (hm : 0 < m)
    (bound : (3*m*m*a)*m ≤ a^3*(m*r) + 2*m^3*a) : m*m ≤ r*(a*a) := by
  apply Nat.le_of_mul_le_mul_left _ (Nat.mul_pos ha hm)
  simp only [Nat.pow_succ, Nat.pow_zero, show (3:Nat) = 2+1 from rfl,
    show (2:Nat) = 1+1 from rfl, Nat.add_mul, Nat.mul_add, Nat.mul_one,
    Nat.one_mul, Nat.mul_assoc, Nat.mul_left_comm, Nat.mul_comm] at bound ⊢
  omega

theorem survival (n : Nat) :
    2^n * 2^n ≤ (1+3*n) * (total n live * total n live) := by
  apply cancel (alive n) (Nat.pow_pos (by decide : 0 < 2))
  have h := monotone n (point (total n live) (2^n))
  rw [sum, linear, linear, linear, first, third] at h
  simpa only [Nat.one_pow, Nat.mul_one] using h

theorem twoSided (n : Nat) : 2^n ≤ (1+3*n) * total n both := by
  apply Nat.le_of_mul_le_mul_left _ (Nat.pow_pos (n := n) (by decide : 0 < 2))
  rw [Nat.mul_left_comm (2^n) (1+3*n)]
  exact Nat.le_trans (survival n) (Nat.mul_le_mul_left _ (pairCount n))

/- One guard-passing node and its distinct third-position child. -/
theorem delay (n : Nat) :
    2^(n+6) ≤ 64 * (2*(n+6)) * (2 * total n both) := by
  rw [Nat.pow_add, Nat.mul_comm (2^n)]
  have h := Nat.le_trans (twoSided n)
    (Nat.mul_le_mul_right (total n both) (by omega : 1+3*n ≤ 4*(n+6)))
  have price : 64 * (2*(n+6)) * (2 * total n both) =
      2^6 * (4*(n+6) * total n both) := by
    rw [Nat.mul_left_comm _ 2 (total n both)]
    simp only [← Nat.mul_assoc]
  rw [price]
  exact Nat.mul_le_mul_left _ h

def value : Word → Int
  | [] => 0
  | b :: w => (if b then 1 else -1) + value w

theorem absorbed (w : Word) : walk 0 w = 0 := by
  induction w with
  | nil => rfl
  | cons b w ih => exact ih

theorem characterization (w : Word) (k : Nat) :
    0 < walk k w ↔ ∀ u v : Word, w = u ++ v → 0 < (k : Int) + value u := by
  induction w generalizing k with
  | nil =>
    simp [walk, value]
  | cons b w ih =>
    cases k with
    | zero =>
      rw [absorbed]
      constructor
      · intro h
        omega
      · intro all
        have bad := all [] (b :: w) rfl
        simp [value] at bad
    | succ k =>
      change 0 < walk (advance (k+1) b) w ↔ _
      rw [ih]
      have shift (u : Word) :
          ((advance (k+1) b : Nat) : Int) + value u =
          ((k+1 : Nat) : Int) + value (b :: u) := by
        cases b <;> simp [advance, value] <;> omega
      constructor
      · intro all u v eq
        cases u with
        | nil => simp [value]
        | cons a tail =>
          simp only [List.cons_append, List.cons.injEq] at eq
          rw [← eq.1, ← shift]
          exact all tail v eq.2
      · intro all u v eq
        rw [shift]
        exact all (b :: u) v (by simp [eq])

theorem liveIff (w : Word) :
    live w = 1 ↔ ∀ u v : Word, w = u ++ v → 0 ≤ value u := by
  have cmp : live w = 1 ↔ 0 < walk 1 w := by
    unfold live
    split <;> omega
  rw [cmp, characterization]
  constructor <;> intro h u v eq <;> have := h u v eq <;> omega

#print axioms liveIff
#print axioms harris
#print axioms survival
#print axioms twoSided
#print axioms delay

end Ballot
