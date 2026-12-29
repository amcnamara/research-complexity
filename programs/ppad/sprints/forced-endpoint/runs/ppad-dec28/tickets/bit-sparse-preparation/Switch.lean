import Std

/- Use common integer denominators for a finite switching kernel. -/
namespace Sparse
variable {α β : Type}

def total (xs : List α) (f : α → Nat) : Nat :=
  (xs.map f).sum

theorem cons (x : α) (xs : List α) (f : α → Nat) :
    total (x :: xs) f = f x + total xs f := by simp [total]

theorem add (xs : List α) (f g : α → Nat) :
    total xs (fun x => f x + g x) = total xs f + total xs g := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => simp only [cons, ih]; omega

theorem le (xs : List α) (f g : α → Nat) (p : ∀ x ∈ xs, f x ≤ g x) :
    total xs f ≤ total xs g := by
  induction xs with
  | nil => exact Nat.le_refl _
  | cons x xs ih =>
    rw [cons, cons]
    exact Nat.add_le_add (p x List.mem_cons_self)
      (ih (fun i h => p i (List.mem_cons_of_mem _ h)))

theorem transpose (xs : List α) (ys : List β) (f : α → β → Nat) :
    total xs (fun i => total ys (f i)) =
    total ys (fun j => total xs (fun i => f i j)) := by
  induction xs with
  | nil =>
    simp only [total, List.map_nil, List.sum_nil]
    induction ys with
    | nil => rfl
    | cons y ys ih => simp only [List.map_cons, List.sum_cons, Nat.zero_add, ← ih]
  | cons x xs ih =>
    simp only [cons, ih]
    exact (add ys (f x) (fun j => total xs (fun i => f i j))).symm

/-- The probability arriving at any given state is constant under
    a symmetric kernel, including the holding probabilities. -/
theorem incoming (states : List α) (weight : α → α → Nat) (scale : Nat)
    (rows : ∀ x ∈ states, total states (weight x) = scale)
    (symm : ∀ x y, weight x y = weight y x) (y : α) (hy : y ∈ states) :
    total states (fun x => weight x y) = scale := by
  have h : (fun x => weight x y) = weight y := funext (fun x => symm x y)
  rw [h, rows y hy]

theorem scaleTotal (xs : List α) (f : α → Nat) (c : Nat) :
    total xs (fun i => f i * c) = total xs f * c := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih => rw [cons, cons, ih, Nat.add_mul]

theorem transport (states : List α) (weight : α → α → Nat) (scale : Nat)
    (rows : ∀ x ∈ states, total states (weight x) = scale)
    (symm : ∀ x y, weight x y = weight y x) (test : α → Nat) :
    total states (fun x => total states (fun y => weight x y * test y)) =
    total states (fun y => scale * test y) := by
  rw [transpose states states (fun x y => weight x y * test y)]
  apply Nat.le_antisymm <;> apply le <;> intro y hy <;>
    rw [scaleTotal, incoming states weight scale rows symm y hy] <;> exact Nat.le_refl _

/-- Compatible selectors give a gate weights p. Two disjoint
    bypass classes cannot each account for more than half. -/
theorem favourite (xs : List α) (p u v : α → Nat)
    (separate : ∀ i ∈ xs, u i + v i ≤ p i)
    (fav : total xs p < 2*total xs u) :
    2*total xs v < total xs p := by
  have h := le xs _ _ separate
  rw [add] at h
  omega

/-- For each first choice, the bad second choices have bounded
    weight. The good pair mass survives even for different lists. -/
theorem pairs (xs : List α) (ys : List β) (p : α → Nat) (q : β → Nat)
    (ok : α → β → Bool) (cost : Nat)
    (bad : ∀ i ∈ xs, total ys (fun j => if ok i j then 0 else q j) ≤ cost) :
    total xs p * (total ys q - cost) ≤
      total xs (fun i => p i * total ys (fun j => if ok i j then q j else 0)) := by
  induction xs with
  | nil => simp [total]
  | cons x xs ih =>
    have split : total ys (fun j => if ok x j then q j else 0) +
        total ys (fun j => if ok x j then 0 else q j) = total ys q := by
      rw [← add]
      congr 1
      funext j
      cases ok x j <;> simp
    have hx := bad x List.mem_cons_self
    rw [cons, cons, Nat.add_mul]
    apply Nat.add_le_add (Nat.mul_le_mul_left _ (by omega))
    exact ih (fun i h => bad i (List.mem_cons_of_mem _ h))

#print axioms transpose
#print axioms incoming
#print axioms transport
#print axioms favourite
#print axioms pairs
end Sparse
