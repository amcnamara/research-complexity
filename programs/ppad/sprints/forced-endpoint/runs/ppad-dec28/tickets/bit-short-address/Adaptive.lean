import Std

/- Two steps of the adaptive transcript bound. A retained direction must be
   queried on the actual branch. The cost of selecting one of many trees
   is additive in the chosen code length, given exponential moment bounds
   on the individual depths. A list of samples allows repetitions. -/
namespace Adaptive

variable {ι α β : Type}
abbrev Cube (ι : Type) := ι → Bool

inductive Tree (ι : Type) where
  | leaf (b : Bool)
  | ask (i : ι) (onTrue onFalse : Tree ι)

def run (z : Cube ι) : Tree ι → Bool
  | .leaf b => b
  | .ask i u v => if z i then run z u else run z v

def depth : Tree ι → Nat
  | .leaf _ => 0
  | .ask _ u v => max (depth u) (depth v) + 1

variable [DecidableEq ι]
def flip (z : Cube ι) (i : ι) : Cube ι := fun j => if j = i then !(z j) else z j

private theorem count (T : Tree ι) (z : Cube ι) (dirs : List ι)
    (nd : dirs.Nodup) (h : ∀ i ∈ dirs, run z T ≠ run (flip z i) T) :
    dirs.length ≤ depth T := by
  induction T generalizing dirs with
  | leaf b =>
    cases dirs with
    | nil => simp
    | cons i l => exact (h i (by simp) rfl).elim
  | ask j u v hu hv =>
    have size : dirs.length ≤ (dirs.erase j).length + 1 := by
      by_cases a : j ∈ dirs
      · rw [List.length_erase_of_mem a]; omega
      · simp [List.erase_of_not_mem a]
    have atRoot : ∀ i ∈ dirs.erase j, flip z i j = z j := by
      intro i hi
      have ne : j ≠ i := by rintro rfl; exact nd.not_mem_erase hi
      simp [flip, ne]
    simp only [depth]
    refine Nat.le_trans size (Nat.succ_le_succ ?_)
    cases b : z j
    · refine Nat.le_trans (hv _ (nd.erase _) ?_) (Nat.le_max_right _ _)
      intro i hi
      simpa [run, atRoot i hi, b] using h i (List.erase_subset hi)
    · refine Nat.le_trans (hu _ (nd.erase _) ?_) (Nat.le_max_left _ _)
      intro i hi
      simpa [run, atRoot i hi, b] using h i (List.erase_subset hi)

/-- Fix the control at the original point. Check the *entire* selected
transcript with one Boolean predicate on the remaining subcube. -/
theorem retained (record : Cube ι → α) (z : Cube ι) (free : ι → Prop)
    (T : Tree ι) (ok : ∀ y, (∀ i, ¬free i → y i = z i) →
      (run y T = true ↔ record y = record z))
    (dirs : List ι) (nd : dirs.Nodup)
    (changed : ∀ i ∈ dirs, free i ∧ record (flip z i) ≠ record z) :
    dirs.length ≤ depth T := by
  apply count T z dirs nd
  intro i hi he
  have same : ∀ j, ¬free j → flip z i j = z j := by
    intro j fixed
    have ne : j ≠ i := by rintro rfl; exact fixed (changed _ hi).1
    simp [flip, ne]
  exact (changed _ hi).2 ((ok _ same).mp (he.symm.trans
    ((ok z (fun _ _ => rfl)).mpr rfl)))

def total (xs : List α) (f : α → Nat) := (xs.map f).sum

private theorem mono (xs : List α) (f g : α → Nat)
    (h : ∀ x ∈ xs, f x ≤ g x) : total xs f ≤ total xs g := by
  induction xs with
  | nil => simp [total]
  | cons a xs ih =>
    exact Nat.add_le_add (h a (by simp)) (ih (fun x hx => h x (by simp [hx])))

private theorem member (xs : List α) (f : α → Nat) (a : α)
    (h : a ∈ xs) : f a ≤ total xs f := by
  induction xs with
  | nil => contradiction
  | cons b xs ih =>
    rcases List.mem_cons.mp h with rfl | m
    · exact Nat.le_add_right _ _
    · exact Nat.le_trans (ih m) (Nat.le_add_left _ _)

private theorem add (xs : List α) (f g : α → Nat) :
    total xs (fun x => f x + g x) = total xs f + total xs g := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    simp only [total, List.map_cons, List.sum_cons] at *
    omega

private theorem mul (xs : List α) (c : Nat) (f : α → Nat) :
    total xs (fun x => c * f x) = c * total xs f := by
  induction xs with
  | nil => simp [total]
  | cons a xs ih => simp [total, Nat.mul_add] at *; exact ih

private theorem exchange (xs : List α) (ys : List β) (f : α → β → Nat) :
    total xs (fun x => total ys (f x)) = total ys (fun y => total xs (fun x => f x y)) := by
  induction xs with
  | nil =>
    have h := mul ys 0 (fun _ => 0)
    simpa [total] using h.symm
  | cons a xs ih =>
    change total ys (f a) + total xs (fun x => total ys (f x)) =
      total ys (fun y => f a y + total xs (fun x => f x y))
    rw [add, ih]

private theorem bits (k d : Nat) : 2^k*d ≤ 2^k*k + 2^d := by
  by_cases h : d ≤ k
  · exact Nat.le_trans (Nat.mul_le_mul_left _ h) (Nat.le_add_right _ _)
  obtain ⟨r, rfl⟩ := Nat.exists_eq_add_of_le (Nat.le_of_not_ge h)
  rw [Nat.mul_add, Nat.pow_add]
  exact Nat.add_le_add_left (Nat.le_of_lt Nat.lt_two_pow_self |>
    Nat.mul_le_mul_left _) _

private theorem charge (cap k d : Nat) (h : k ≤ cap) :
    2^cap*d ≤ 2^cap*k + 2^(cap-k)*2^d := by
  have t := Nat.mul_le_mul_left (2^(cap-k)) (bits k d)
  rwa [Nat.mul_add, ← Nat.mul_assoc, ← Nat.mul_assoc,
       ← Nat.pow_add, Nat.sub_add_cancel h] at t

theorem selected (xs : List α) (labels : List β) (pick : α → β) (cost : β → Nat)
    (D : α → β → Nat) (kept : α → Nat) (cap : Nat)
    (valid : ∀ x ∈ xs, pick x ∈ labels ∧ kept x ≤ D x (pick x))
    (short : ∀ b ∈ labels, cost b ≤ cap)
    (kraft : total labels (fun b => 2^(cap-cost b)) ≤ 2^cap)
    (moment : ∀ b ∈ labels, total xs (fun x => 2^D x b) ≤ 3*xs.length) :
    total xs kept ≤ total xs (fun x => cost (pick x)) + 3*xs.length := by
  let w := fun b => 2^(cap-cost b)
  let g := fun x b => w b * 2^D x b
  have point : ∀ x ∈ xs,
      2^cap*kept x ≤ 2^cap*cost (pick x) + total labels (g x) := by
    intro x hx
    obtain ⟨m, h⟩ := valid x hx
    exact Nat.le_trans (Nat.mul_le_mul_left _ h) (Nat.le_trans
      (charge cap _ _ (short _ m)) (Nat.add_le_add_left (member labels (g x) _ m) _))
  have pooled : total xs (fun x => total labels (g x)) ≤ 2^cap*(3*xs.length) := by
    rw [exchange xs labels g]
    refine Nat.le_trans (mono labels _ (fun b => (3*xs.length)*w b) ?_) ?_
    · intro b hb
      unfold g
      dsimp only
      rw [mul, Nat.mul_comm (3*xs.length)]
      exact Nat.mul_le_mul_left _ (moment b hb)
    · rw [mul, Nat.mul_comm (2^cap)]
      exact Nat.mul_le_mul_left _ kraft
  have sum := mono xs _ _ point
  rw [mul, add, mul] at sum
  apply Nat.le_of_mul_le_mul_left _ (Nat.pow_pos (by decide : 2 > 0) (n := cap))
  rw [Nat.mul_add]
  exact Nat.le_trans sum (Nat.add_le_add_left pooled _)

#print axioms retained
#print axioms selected
end Adaptive
