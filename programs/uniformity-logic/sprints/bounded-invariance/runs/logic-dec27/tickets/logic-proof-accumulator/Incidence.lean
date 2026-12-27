import Std

namespace Incidence

-- Mark changes along any list of adjacent pairs in the original order.
abbrev Mark := Nat → Bool

def cost (f : Mark) : List (Nat × Nat) → Nat
  | [] => 0
  | (x,y)::es => (if f x = f y then 0 else 1) + cost f es

theorem binary (op : Bool → Bool → Bool) (f g : Mark) (es : List (Nat × Nat)) :
    cost (fun x => op (f x) (g x)) es ≤ cost f es + cost g es := by
  induction es with
  | nil => simp [cost]
  | cons e es ih =>
    obtain ⟨x,y⟩ := e
    simp only [cost]
    by_cases p : f x = f y
    · by_cases q : g x = g y
      · simp [p, q, ih]
      simp only [if_neg q]
      split <;> omega
    simp only [if_neg p]
    split <;> omega

-- A subinterval of a monotone piece uses the difference of two prefixes.
theorem interval (f g : Mark) (es : List (Nat × Nat)) (c : Nat)
    (h : cost f es ≤ c) (k : cost g es ≤ c) :
    cost (fun x => f x && !g x) es ≤ 2*c := by
  exact Nat.le_trans (binary (fun x y => x && !y) f g es) (by omega)

def cover : List Mark → Mark
  | [] => fun _ => false
  | f :: fs => fun x => f x || cover fs x

theorem demand (es : List (Nat × Nat)) (fs : List Mark) (c : Nat)
    (h : ∀ f ∈ fs, cost f es ≤ 2*c) :
    cost (cover fs) es ≤ fs.length * (2*c) := by
  induction fs with
  | nil =>
    have zero : cost (fun _ => false) es = 0 := by
      induction es with
      | nil => rfl
      | cons e es ih =>
        obtain ⟨x,y⟩ := e
        simp [cost, ih]
    simp [cover, zero]
  | cons f fs ih =>
    have small := h f (.head _)
    have rest := ih (fun g hg => h g (List.mem_cons_of_mem f hg))
    rw [List.length_cons, Nat.succ_mul]
    exact Nat.le_trans (binary (· || ·) f (cover fs) es) (by omega)

def total (xs : List Nat) (f : Nat → Nat) := (xs.map f).sum

theorem add (xs : List Nat) (f g : Nat → Nat) :
    total xs (fun x => f x + g x) = total xs f + total xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [total, List.map_cons, List.sum_cons] at *
    omega

theorem transpose (rows cols : List Nat) (m : Nat → Nat → Nat) :
    total rows (fun i => total cols (m i)) =
    total cols (fun j => total rows (fun i => m i j)) := by
  induction rows with
  | nil =>
    induction cols with
    | nil => rfl
    | cons x xs ih => simpa [total] using ih
  | cons x xs ih =>
    change total cols (m x) + total xs (fun i => total cols (m i)) =
      total cols (fun j => m x j + total xs (fun i => m i j))
    rw [ih, add]

-- Rows are blocks, columns are pieces. No agreement on the choice of the
-- earlier generation cut between different rows is required.
theorem charge (rows cols : List Nat) (m : Nat → Nat → Nat) (d c : Nat)
    (many : ∀ i ∈ rows, d ≤ total cols (m i) * (2*c))
    (few : ∀ j ∈ cols, total rows (fun i => m i j) ≤ 2*c) :
    rows.length * d ≤ cols.length * (2*c) * (2*c) := by
  have upper : total cols (fun j => total rows (fun i => m i j)) ≤
      cols.length * (2*c) := by
    clear many
    induction cols with
    | nil => simp [total]
    | cons x xs ih =>
      have hx := few x (.head _)
      have rest := ih (fun j hj => few j (List.mem_cons_of_mem x hj))
      rw [List.length_cons, Nat.succ_mul]
      change total rows (fun i => m i x) +
        total xs (fun j => total rows (fun i => m i j)) ≤ _
      omega
  rw [← transpose] at upper
  apply Nat.le_trans _ (Nat.mul_le_mul_right (2*c) upper)
  clear upper few
  induction rows with
  | nil => simp [total]
  | cons x xs ih =>
    have hx := many x (.head _)
    have rest := ih (fun i hi => many i (List.mem_cons_of_mem x hi))
    rw [List.length_cons, Nat.succ_mul]
    change _ ≤ (total cols (m x) + total xs (fun i => total cols (m i))) * (2*c)
    rw [Nat.add_mul]
    omega

#print axioms interval
#print axioms demand
#print axioms charge

end Incidence
