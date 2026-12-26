import Std

/- Weighted incidences in the proof of (21). Give all weights integral
   multiplicities. A column fixes a certificate coordinate, a matching
   row/column choice and an assignment of the next original bit. -/
namespace CellContacts

def tally (s : List Nat) (f : Nat → Nat) := (s.map f).sum

theorem swap (s t : List Nat) (g : Nat → Nat → Nat) :
    tally s (fun i => tally t (g i)) =
      tally t (fun j => tally s (fun i => g i j)) := by
  induction s with
  | nil =>
    induction t with
    | nil => simp [tally]
    | cons j t ht => simpa [tally] using ht
  | cons i s ih =>
    simp only [tally,List.map_cons,List.sum_cons] at ih ⊢
    rw [ih]
    clear ih
    induction t with
    | nil => simp
    | cons j t ht =>
      simp only [List.map_cons,List.sum_cons] at ht ⊢
      omega

theorem below (s : List Nat) (f : Nat → Nat) (w : Nat)
    (row : ∀ i ∈ s, w ≤ f i) : s.length * w ≤ tally s f := by
  induction s with
  | nil => simp [tally]
  | cons i s ih =>
    have a := row i (by simp)
    have b := ih (fun j h => row j (by simp [h]))
    simp only [tally, List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul] at b ⊢
    omega

theorem above (s : List Nat) (f : Nat → Nat) (w m : Nat)
    (col : ∀ j ∈ s, f j * m ≤ w) : tally s f * m ≤ s.length * w := by
  induction s with
  | nil => simp [tally]
  | cons i s ih =>
    have a := col i (by simp)
    have b := ih (fun j h => col j (by simp [h]))
    simp only [tally, List.map_cons, List.sum_cons, List.length_cons, Nat.succ_mul,
      Nat.add_mul] at b ⊢
    omega

/-- The last three indices are height, number of possible configurations,
    and number of adverse configurations, or any subset of the latter.
    "l" is the number of choices in one block, and "r" the column
    allowance per unit of total weight. -/
inductive Rare (l r : Nat) : Nat → Nat → Nat → Prop
  | zero {n b : Nat} (sub : b ≤ n) : Rare l r 0 n b
  | empty {h n : Nat} : Rare l r h n 0
  | step {h n w : Nat} (s t : List Nat) (g : Nat → Nat → Nat) (pos : 0 < w)
      (rows : ∀ i ∈ s, w ≤ tally t (g i))
      (price : t.length ≤ r*w)
      (sub : ∀ j ∈ t, Rare l r h n (tally s (fun i => g i j))) :
      Rare l r (h+1) (l*n) s.length

theorem tail {l r h n b : Nat} (a : Rare l r h n b) :
    b*l^h ≤ n*r^h := by
  induction a with
  | zero sub => simpa using sub
  | empty => simp
  | @step h n w s t g pos rows price _ ih =>
    have lb := below s (fun i => tally t (g i)) w rows
    rw [swap] at lb
    have ub := above t (fun j => tally s (fun i => g i j)) (n*r^h) (l^h) ih
    apply Nat.le_of_mul_le_mul_right _ pos
    rw [Nat.pow_succ,Nat.pow_succ]
    calc
      s.length * (l^h*l) * w = s.length*w*l^h*l := by ac_rfl
      _ ≤ t.length*(n*r^h)*l :=
        Nat.mul_le_mul_right l (Nat.le_trans (Nat.mul_le_mul_right (l^h) lb) ub)
      _ ≤ r*w*(n*r^h)*l :=
        Nat.mul_le_mul_right l (Nat.mul_le_mul_right _ price)
      _ = l*n*(r^h*r)*w := by ac_rfl

/-- b h counts configurations requiring depth at least h.
    The surcharge beyond one leaf per configuration is the sum
    of 2^(h-1) b h over h = 1,...,k. -/
def bill (b : Nat → Nat) : Nat → Nat
  | 0 => 0
  | k+1 => b 1 + 2 * bill (fun j => b (j+1)) k

theorem small (k n : Nat) (b : Nat → Nat) (tails : ∀ h, b h * 4^h ≤ n) :
    2 * bill b k ≤ n := by
  induction k generalizing n b with
  | zero => simp [bill]
  | succ k ih =>
    have ht (h : Nat) : b (h+1) * 4^h ≤ n/4 := by
      apply (Nat.le_div_iff_mul_le (by decide : 0 < 4)).mpr
      rw [Nat.mul_assoc, ← Nat.pow_succ]
      exact tails (h+1)
    have recbound := ih (n/4) (fun j => b (j+1)) ht
    have first := ht 0
    simp only [Nat.zero_add, Nat.pow_zero, Nat.mul_one] at first
    rw [bill]
    omega

theorem charge {l r n : Nat} (k : Nat) (b : Nat → Nat) (pos : 0 < r)
    (ratio : 4*r ≤ l) (rare : ∀ h, Rare l r h n (b h)) :
    2*(n + bill b k) ≤ 3*n := by
  have t (h : Nat) : b h * 4^h ≤ n := by
    apply Nat.le_of_mul_le_mul_right _ (Nat.pow_pos (n := h) pos)
    rw [Nat.mul_assoc, ← Nat.mul_pow]
    exact Nat.le_trans (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left ratio h)) (tail (rare h))
  have bound := small k n b t
  omega

#print axioms tail
#print axioms charge
end CellContacts
