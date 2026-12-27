import Std

/-!
Finite counting step for the guarded prefix.

A grid has one row per polynomial name. Each entry of that row lists
crossing times from the first advancing departure up to (excluding) the
last advancing departure of one physical copy. We use the conservative
test that this list is empty. Extra crossings during a hold can turn a
usable copy into a charged copy, but never the reverse.
-/
namespace GuardedCopies

abbrev Row := List (List Nat)
abbrev Rows := List Row

def representatives (rows : Rows) : Nat :=
  (rows.filter (fun r => r.contains [])).length

private theorem capacity (xs ys : List Nat) (nd : xs.Nodup) (sub : xs ⊆ ys) :
    xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons t ts ih =>
    obtain ⟨fresh, tail⟩ := List.nodup_cons.mp nd
    have mem : t ∈ ys := sub (by simp)
    have small : ts ⊆ ys.erase t := by
      intro s hs
      have ne : s ≠ t := by
        intro e
        exact fresh (e ▸ hs)
      exact (List.mem_erase_of_ne ne).mpr (sub (List.mem_cons_of_mem _ hs))
    have step := ih _ tail small
    rw [List.length_erase_of_mem mem] at step
    cases ys with
    | nil => simp at mem
    | cons => simp only [List.length_cons] at step ⊢; omega

private theorem noEmpty (r : Row) (h : [] ∉ r) : r.length ≤ r.flatten.length := by
  induction r with
  | nil => simp
  | cons xs rs ih =>
    have tail := ih (fun e => h (List.mem_cons_of_mem _ e))
    cases xs with
    | nil => simp at h
    | cons => simp only [List.length_cons, List.flatten_cons, List.length_append]; omega

private theorem rowsBound (rows : Rows) (J : Nat) (copies : ∀ r ∈ rows, r.length = J) :
    J * rows.length ≤ rows.flatten.flatten.length + J * representatives rows := by
  induction rows with
  | nil => simp
  | cons r rs ih =>
    have size := copies r (by simp)
    have tail := ih (fun t ht => copies t (List.mem_cons_of_mem _ ht))
    rw [List.length_cons, Nat.mul_succ, List.flatten_cons, List.flatten_append,
        List.length_append]
    by_cases e : [] ∈ r
    · have inc : representatives (r :: rs) = (representatives rs).succ := by
        simp [representatives, List.filter_cons, e]
      rw [inc, Nat.mul_succ]
      omega
    · have same : representatives (r :: rs) = representatives rs := by
        simp [representatives, List.filter_cons, e]
      rw [same]
      have enough := noEmpty r e
      omega

theorem charge (rows : Rows) (cross : List Nat) (J : Nat)
    (copies : ∀ r ∈ rows, r.length = J)
    (disjoint : rows.flatten.flatten.Nodup) (paid : rows.flatten.flatten ⊆ cross) :
    J * rows.length ≤ cross.length + J * representatives rows :=
  Nat.le_trans (rowsBound rows J copies)
    (Nat.add_le_add_right (capacity _ _ disjoint paid) _)

structure Grid where
  rows : Rows
  cross : List Nat
  later : Nat

/-- E is the path-independent overhead, A the constant in the record estimate. -/
structure Valid (M J q n A E : Nat) (s : Grid) : Prop where
  names : s.rows.length = M
  copies : ∀ r ∈ s.rows, r.length = J
  disjoint : s.rows.flatten.flatten.Nodup
  paid : s.rows.flatten.flatten ⊆ s.cross
  record : q * representatives s.rows ≤ A * (E + n * s.cross.length + s.later)

theorem perGrid {M J q n A E : Nat} (s : Grid) (v : Valid M J q n A E s)
    (scale : J * n ≤ q) :
    q * (J * M) ≤ (A + 1) * q * s.cross.length + J * A * (E + s.later) := by
  have loss := charge s.rows s.cross J v.copies v.disjoint v.paid
  rw [v.names] at loss
  calc
    _ ≤ q * (s.cross.length + J * representatives s.rows) := Nat.mul_le_mul_left q loss
    _ = q * s.cross.length + J * (q * representatives s.rows) := by
      rw [Nat.mul_add]; ac_rfl
    _ ≤ q * s.cross.length + J * (A * (E + n * s.cross.length + s.later)) :=
      Nat.add_le_add_left (Nat.mul_le_mul_left J v.record) _
    _ = q * s.cross.length + A * s.cross.length * (J * n) + J * A * (E + s.later) := by
      simp only [Nat.mul_add]; ac_rfl
    _ ≤ q * s.cross.length + A * s.cross.length * q + J * A * (E + s.later) :=
      Nat.add_le_add_right (Nat.add_le_add_left (Nat.mul_le_mul_left _ scale) _) _
    _ = _ := by rw [Nat.add_mul, Nat.one_mul, Nat.add_mul]; ac_rfl

def C (s : Grid) := s.cross.length

theorem sweep {M J q n A E : Nat} (grids : List Grid)
    (valid : ∀ s ∈ grids, Valid M J q n A E s) (scale : J * n ≤ q) :
    grids.length * (q * (J * M)) ≤
      (A + 1) * q * (grids.map C).sum +
      J * A * (grids.length * E + (grids.map Grid.later).sum) := by
  induction grids with
  | nil => simp
  | cons s ss ih =>
    have one := perGrid s (valid s (by simp)) scale
    have rest := ih (fun g hg => valid g (List.mem_cons_of_mem _ hg))
    rw [List.length_cons, Nat.succ_mul, Nat.add_comm]
    refine Nat.le_trans (Nat.add_le_add one rest) (Nat.le_of_eq ?_)
    simp only [List.map_cons, List.sum_cons, Nat.succ_mul, Nat.mul_add, C]
    ac_rfl

#print axioms charge
#print axioms perGrid
#print axioms sweep

end GuardedCopies
