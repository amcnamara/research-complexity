import Std

namespace Windows

def inside (w m z : Int) : Prop := w ≤ z ∧ z < w + m

/-- Index of the unique width-m translate entered by a step. -/
def start (m x y : Int) : Int := if x < y then y else y + 1 - m

theorem entered (w m x y : Int) (width : 0 < m)
    (unit : (x-y).natAbs ≤ 1) :
    (¬ inside w m x ∧ inside w m y) ↔ x ≠ y ∧ w = start m x y := by
  unfold inside start
  split <;> omega

/-- Consecutive windows ending in the gap recover the endpoint. -/
theorem lastDifference (D : Int → Prop) (w x m : Int)
    (yes : D x) (gap : ∀ y, x < y → y < x + m → ¬ D y)
    (mem : inside w m x) :
    D x ∧ inside w m x ∧ ∀ y, inside w m y → D y → y ≤ x := by
  refine ⟨yes, mem, ?_⟩
  intro y hy dy
  unfold inside at mem hy
  by_cases a : y ≤ x
  · exact a
  · exact (gap y (by omega) (by omega) dy).elim

def paid (visits windows : List Int) :=
  (windows.map (fun w => visits.count w)).sum

private theorem newMove (x : Int) (v w : List Int) :
    paid (x :: v) w = paid v w + w.count x := by
  induction w with
  | nil => simp [paid]
  | cons a w ih =>
    unfold paid at ih ⊢
    rw [List.map_cons, List.sum_cons, List.map_cons, List.sum_cons, ih,
      List.count_cons, List.count_cons]
    by_cases h : x = a
    · subst a
      omega
    · simp [h, Ne.symm h]; omega

private theorem one (x : Int) (w : List Int) (distinct : w.Nodup) :
    w.count x ≤ 1 := by
  induction w with
  | nil => simp
  | cons a w ih =>
    obtain ⟨miss, tail⟩ := List.nodup_cons.mp distinct
    rw [List.count_cons]
    by_cases h : a = x
    · subst x
      simp [List.count_eq_zero_of_not_mem miss]
    · simpa [h] using ih tail

theorem charge (v w : List Int) (distinct : w.Nodup) :
    paid v w ≤ v.length := by
  induction v with
  | nil =>
    suffices h : paid [] w = 0 by omega
    clear distinct
    induction w with
    | nil => rfl
    | cons a w ih => simpa [paid] using ih
  | cons x v ih =>
    rw [newMove, List.length_cons]
    exact Nat.add_le_add ih (one x w distinct)

-- Coding uses arbitrary natural names for the finitely many short records.
def low (code : Int → Nat) (bound : Nat) (w : List Int) :=
  w.countP (fun x => decide (code x < bound))

private theorem next (f : Int → Nat) (w : List Int) (j : Nat) :
    low f (j+1) w = low f j w + (w.map f).count j := by
  unfold low
  induction w with
  | nil => simp
  | cons x w ih =>
    simp only [List.countP_cons, List.map_cons, List.count_cons, ih,
      decide_eq_true_eq, beq_iff_eq]
    split <;> split <;> split <;> omega

theorem few (f : Int → Nat) (w : List Int) (r slots : Nat)
    (fibers : ∀ i, i < slots → (w.map f).count i ≤ r) :
    low f slots w ≤ slots*r := by
  induction slots with
  | zero => simp [low]
  | succ j ih =>
    rw [next, Nat.succ_mul]
    exact Nat.add_le_add (ih (fun i hi => fibers i (by omega))) (fibers j (by omega))

private theorem scale (v w : List Int) (f : Int → Nat) (b s : Nat)
    (short : ∀ x ∈ w, v.count x < b → f x < s) :
    b * w.length ≤ paid v w + b * low f s w := by
  induction w with
  | nil => simp [paid]
  | cons x w ih =>
    have rest := ih (fun y hy => short y (by simp [hy]))
    have head := short x (by simp)
    unfold paid low at rest ⊢
    rw [List.length_cons, Nat.mul_succ, List.map_cons, List.sum_cons,
      List.countP_cons, Nat.mul_add]
    by_cases h : f x < s
    · simp only [h, decide_true, ↓reduceIte, Nat.mul_one]
      omega
    · have hc : b ≤ v.count x := Nat.le_of_not_gt (fun l => h (head l))
      simp only [h, decide_false, Bool.false_eq_true, ↓reduceIte, Nat.mul_zero]
      omega

/-- v indexes every move by its entered window. w is the list surviving
    the three head exclusions. s names the short-record capacity. -/
theorem lower (v w : List Int) (f : Int → Nat) (b s r m : Nat)
    (distinct : w.Nodup) (enough : r*m ≤ w.length + 3*m)
    (short : ∀ x ∈ w, v.count x < b → f x < s)
    (fibers : ∀ i, i < s → (w.map f).count i ≤ r) :
    b * (r*m - 3*m - s*r) ≤ v.length := by
  have p := charge v w distinct
  have q := scale v w f b s short
  have t := Nat.mul_le_mul_left b (few f w r s fibers)
  have e := Nat.mul_le_mul_left b enough
  rw [Nat.mul_add] at e
  rw [Nat.mul_sub, Nat.mul_sub]
  omega

#print axioms entered
#print axioms lastDifference
#print axioms charge
#print axioms lower
end Windows
