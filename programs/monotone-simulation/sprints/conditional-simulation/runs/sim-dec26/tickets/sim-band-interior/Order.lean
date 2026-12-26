import Std

namespace Recount

def count (cuts : List Nat) (t : Nat) : Nat :=
  (cuts.filter (fun a => decide (a ≤ t))).length

theorem step (cuts : List Nat) (i : Nat) (strict : cuts.Pairwise (· < ·)) :
    count cuts (i+1) ≤ count cuts i + 1 := by
  induction cuts with
  | nil => simp [count]
  | cons x xs ih =>
    obtain ⟨h, s⟩ := List.pairwise_cons.mp strict
    have k := ih s
    by_cases hx : x ≤ i
    · simp only [count, List.filter_cons, hx, show x ≤ i+1 by omega, decide_true,
        if_true, List.length_cons]
      unfold count at k
      omega
    have van : ∀ z ∈ xs, ¬(decide (z ≤ i+1)) = true := by
      intro z hz
      have hz' := h z hz
      simp
      omega
    have eq := List.filter_eq_nil_iff.mpr van
    simp only [count, List.filter_cons, eq]
    split <;> simp

theorem lipschitz (cs : List Nat) (s : cs.Pairwise (· < ·)) (a d : Nat) :
    count cs (a+d) ≤ count cs a + d := by
  induction d with
  | zero => simp
  | succ i ih =>
    have p := step cs (a+i) s
    rw [Nat.add_succ]
    exact Nat.le_trans p (Nat.add_le_add_right ih 1)

def loss (r : Nat → Nat) (d : Nat) (xs : List Nat) : Nat :=
  (xs.map (fun x => r (x+d) - r x)).sum

theorem oneStep (r : Nat → Nat) (inc : ∀ i j, i ≤ j → r i ≤ r j)
    (m : Nat) (cap : ∀ j, r j ≤ m) (xs : List Nat)
    (sorted : xs.Pairwise (· < ·)) (lo : Nat) (start : ∀ x ∈ xs, lo ≤ x) :
    loss r 1 xs + r lo ≤ m := by
  induction xs generalizing lo with
  | nil => simpa [loss] using cap lo
  | cons x xs ih =>
    obtain ⟨h,t⟩ := List.pairwise_cons.mp sorted
    have v := ih t (x+1) (by intro y hy; exact h y hy)
    have left := inc lo x (start x (by simp))
    have right := inc x (x+1) (by omega)
    simp only [loss, List.map_cons, List.sum_cons] at *
    omega

theorem addLoss (r : Nat → Nat) (inc : ∀ i j, i ≤ j → r i ≤ r j)
    (xs : List Nat) (d : Nat) :
    loss r (d+1) xs = loss r d xs + loss (fun i => r (i+d)) 1 xs := by
  induction xs with
  | nil => simp [loss]
  | cons x xs ih =>
    have a := inc x (x+d) (by omega)
    have b := inc (x+d) (x+(d+1)) (by omega)
    have h : x+1+d = x+(d+1) := by omega
    simp only [loss, List.map_cons, List.sum_cons, h] at *
    omega

theorem staggered (r : Nat → Nat) (inc : ∀ i j, i ≤ j → r i ≤ r j)
    (m : Nat) (cap : ∀ j, r j ≤ m) (xs : List Nat)
    (sorted : xs.Pairwise (· < ·)) (d : Nat) :
    loss r d xs ≤ d*m := by
  induction d with
  | zero => simp [loss, List.map_const']
  | succ d ih =>
    rw [addLoss r inc, Nat.succ_mul]
    have stepBound := oneStep (fun i => r (i+d))
      (fun i j h => inc _ _ (Nat.add_le_add_right h _))
      m (fun j => cap _) xs sorted 0 (by intros; omega)
    omega

theorem binOdd (B E O A t r : Nat)
    (low : r*B ≤ E) (high : E < (r+1)*B)
    (y : Bool) (no : y = false → O ≤ E+A)
    (yes : y = true → E+A+B ≤ O) :
    (2*t+1 ≤ 2*r+y.toNat) ↔
    ((t+1)*B ≤ E ∨ (t*B ≤ E ∧ (t+1)*B+A ≤ O)) := by
  have test (i : Nat) : i*B ≤ E ↔ i ≤ r := by
    constructor
    · intro le
      by_cases hi : r+1 ≤ i
      · have z := Nat.mul_le_mul_right B hi; omega
      omega
    · intro le; exact Nat.le_trans (Nat.mul_le_mul_right B le) low
  rw [test, test]
  by_cases h : r = t
  · subst t
    rw [Nat.succ_mul] at high
    have mul := Nat.succ_mul r B
    rw [mul]
    cases y
    · have v := no rfl
      simp only [Bool.toNat_false]
      omega
    · have v := yes rfl
      simp only [Bool.toNat_true]
      omega
  cases y <;> simp only [Bool.toNat_false, Bool.toNat_true] <;> omega

#print axioms step
#print axioms lipschitz
#print axioms oneStep
#print axioms addLoss
#print axioms staggered
#print axioms binOdd

end Recount
