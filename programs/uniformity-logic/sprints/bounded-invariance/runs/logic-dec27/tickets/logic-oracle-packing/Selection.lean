import Std.Tactic

/- Finite selection arguments for obstruction.md and conditional.md.
   Bins in the lists below are the allowable interior bins. -/
namespace Select

variable {α β : Type}

def total (xs : List α) (f : α → Nat) := (xs.map f).sum

theorem constant (xs : List α) (n : Nat) :
    total xs (fun _ => n) = xs.length * n := by
  induction xs with
  | nil => simp [total]
  | cons a xs ih =>
    change n + total xs (fun _ => n) = (xs.length+1)*n
    rw [ih, Nat.add_mul, Nat.one_mul, Nat.add_comm]

theorem plus (xs : List α) (f g : α → Nat) :
    total xs (fun x => f x + g x) = total xs f + total xs g := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    change f a + g a + total xs (fun x => f x + g x) =
      (f a + total xs f) + (g a + total xs g)
    omega

theorem transpose (xs : List α) (ys : List β) (f : α → β → Nat) :
    total xs (fun x => total ys (f x)) =
      total ys (fun y => total xs (fun x => f x y)) := by
  induction xs with
  | nil => exact (show 0 = total ys (fun _ => 0) by rw [constant, Nat.mul_zero])
  | cons a xs ih =>
    change total ys (f a) + total xs (fun x => total ys (f x)) =
      total ys (fun y => f a y + total xs (fun x => f x y))
    rw [ih, plus]

theorem weighted (xs : List α) (f g : α → Nat) (u v : Nat)
    (h : ∀ x ∈ xs, u * f x ≤ v * g x) :
    u * total xs f ≤ v * total xs g := by
  induction xs with
  | nil => simp [total]
  | cons a xs ih =>
    change u * (f a + total xs f) ≤ v * (g a + total xs g)
    rw [Nat.mul_add, Nat.mul_add]
    exact Nat.add_le_add (h a (by simp)) (ih (fun x hx => h x (by simp [hx])))

theorem zeroEach (xs : List α) (f : α → Nat) (hz : total xs f = 0) :
    ∀ x ∈ xs, f x = 0 := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    change f a + total xs f = 0 at hz
    intro x hx
    rcases List.mem_cons.mp hx with eq | mem
    · subst x
      omega
    exact ih (by omega) x mem

/-- If every row excludes at most v/u bins there is a common survivor. -/
theorem common (rows : List α) (bins : List β) (flag : α → β → Nat) (u v : Nat)
    (row : ∀ i ∈ rows, u * total bins (flag i) ≤ v)
    (space : rows.length * v < bins.length * u) :
    ∃ j ∈ bins, ∀ i ∈ rows, flag i j = 0 := by
  apply Classical.byContradiction
  intro h
  have lower : ∀ j ∈ bins, 1 ≤ total rows (fun i => flag i j) := by
    intro j hj
    apply Classical.byContradiction
    intro hz
    exact h ⟨j, hj, zeroEach rows (fun i => flag i j) (by omega)⟩
  have low := weighted bins (fun _ => u) (fun j => total rows (fun i => flag i j))
    1 u (fun j hj => by
      rw [Nat.one_mul]
      exact Nat.le_mul_of_pos_right u (lower j hj))
  have high := weighted rows (fun i => total bins (flag i)) (fun _ => v) u 1
    (fun i hi => by rw [Nat.one_mul]; exact row i hi)
  rw [constant, Nat.one_mul] at low
  rw [constant, Nat.one_mul, transpose] at high
  exact (Nat.not_le_of_lt space) (Nat.le_trans low high)

/-- One row of the deterministic construction. Every reported time hits at
    most one bin, giving the input bound by the number of runs. -/
theorem loadRow (bins : List β) (load : β → Nat) (B u runs : Nat)
    (pos : 0 < runs) (bound : total bins load ≤ runs) :
    u * total bins (fun j => if u*runs < B*load j then 1 else 0) ≤ B := by
  apply Nat.le_of_mul_le_mul_right _ pos
  rw [Nat.mul_right_comm]
  apply Nat.le_trans _ (Nat.mul_le_mul_left B bound)
  apply weighted
  intro j _
  split
  · rw [Nat.mul_one]
    omega
  · simp

theorem chooseLow (rows : List α) (bins : List β)
    (load : α → β → Nat) (runs : α → Nat) (B u : Nat)
    (pos : ∀ i ∈ rows, 0 < runs i)
    (bound : ∀ i ∈ rows, total bins (load i) ≤ runs i)
    (space : rows.length * B < bins.length * u) :
    ∃ j ∈ bins, ∀ i ∈ rows, B * load i j ≤ u * runs i := by
  obtain ⟨j, hj, h⟩ := common rows bins
    (fun i j => if u * runs i < B * load i j then 1 else 0) u B
    (fun i hi => loadRow bins _ _ _ _ (pos i hi) (bound i hi)) space
  refine ⟨j, hj, ?_⟩
  intro i hi
  have := h i hi
  split at this <;> omega

/-- For each tuple, the events are disjoint subsets of a cube. Exclusion
    by q translates implies cube size ≤ q times the event size. -/
theorem chooseUncovered (rows : List α) (bins : List β) (cube : α → Nat)
    (mass exclude : α → β → Nat) (q : Nat)
    (pos : ∀ i ∈ rows, 0 < cube i)
    (disjoint : ∀ i ∈ rows, total bins (mass i) ≤ cube i)
    (count : ∀ i ∈ rows, ∀ j ∈ bins, cube i * exclude i j ≤ q * mass i j)
    (space : rows.length * q < bins.length) :
    ∃ j ∈ bins, ∀ i ∈ rows, exclude i j = 0 := by
  apply common rows bins exclude 1 q _ (by simpa using space)
  intro i hi
  rw [Nat.one_mul]
  apply Nat.le_of_mul_le_mul_left _ (pos i hi)
  exact Nat.le_trans (weighted bins (exclude i) (mass i) (cube i) q (count i hi))
    (by rw [Nat.mul_comm (cube i) q]; exact Nat.mul_le_mul_left q (disjoint i hi))

#print axioms chooseLow
#print axioms chooseUncovered
end Select

/- Integer version of the translation-cover estimate. Define U(i) to be
   the count of points still uncovered after i greedy translations. -/
namespace Cover

theorem someLarge {β : Type} (shifts : List β) (hits : β → Nat)
    (U p : Nat) (nonempty : 0 < shifts.length)
    (incidence : shifts.length * U ≤ p * Select.total shifts hits) :
    ∃ s ∈ shifts, U ≤ p * hits s := by
  apply Classical.byContradiction
  intro h
  have small : ∀ s ∈ shifts, p * hits s + 1 ≤ U := by
    intro s hs
    by_cases e : U ≤ p * hits s
    · exact False.elim (h ⟨s, hs, e⟩)
    omega
  have bound := Select.weighted shifts (fun s => p * hits s + 1) (fun _ => U) 1 1
    (fun s hs => by simpa using small s hs)
  have scale := Select.weighted shifts hits (fun s => p * hits s) p 1
    (fun _ _ => by simp)
  rw [Nat.one_mul, Nat.one_mul, Select.plus, Select.constant, Select.constant,
      Nat.mul_one] at bound
  rw [Nat.one_mul] at scale
  omega

variable (U : Nat → Nat) (p : Nat)
    (step : ∀ i, U i + p * U (i+1) ≤ p * U i)

include step in
theorem batch (start j : Nat) (pos : 0 < p) :
    U (start+j) ≤ U start ∧ j * U (start+j) + p * U (start+j) ≤ p * U start := by
  induction j with
  | zero => simp
  | succ j ih =>
    have h := step (start+j)
    have mono : U (start+j+1) ≤ U (start+j) := Nat.le_of_mul_le_mul_left (by omega) pos
    have smaller := Nat.mul_le_mul_left j mono
    rw [Nat.succ_mul, show start + j.succ = start+j+1 from rfl]
    exact ⟨Nat.le_trans mono ih.1, by omega⟩

include step in
theorem halve (start : Nat) (pos : 0 < p) : 2 * U (start+p) ≤ U start := by
  apply Nat.le_of_mul_le_mul_left _ pos
  rw [Nat.mul_left_comm, Nat.two_mul]
  exact (batch U p step start p pos).2

include step in
theorem batches (b : Nat) (pos : 0 < p) : 2^b * U (b*p) ≤ U 0 := by
  induction b with
  | zero => simp
  | succ b ih =>
    rw [Nat.succ_mul, Nat.pow_succ, Nat.mul_assoc]
    exact Nat.le_trans (Nat.mul_le_mul_left _ (halve U p step _ pos)) ih

include step in
theorem covered (b : Nat) (pos : 0 < p) (size : U 0 ≤ 2^b) :
    U ((b+1)*p) = 0 := by
  have h := batches U p step (b+1) pos
  by_cases hz : U ((b+1)*p) = 0
  · exact hz
  have lb := Nat.le_mul_of_pos_right (2^(b+1)) (Nat.pos_of_ne_zero hz)
  have big := Nat.le_trans lb (Nat.le_trans h size)
  rw [Nat.pow_succ] at big
  have : 0 < 2^b := Nat.pow_pos (by omega)
  omega

#print axioms someLarge
#print axioms covered
end Cover
