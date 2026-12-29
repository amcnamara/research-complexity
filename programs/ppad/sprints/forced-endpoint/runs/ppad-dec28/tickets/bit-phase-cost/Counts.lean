import Std

/-! Permutation count for the common intersection in cost.md (1).
List the constrained rows first, in any fixed order. Each row has its own
allowed image list. The lists need not be disjoint or be chosen jointly. -/

namespace PhaseCost

def fact : Nat → Nat
  | 0 => 1
  | n+1 => (n+1) * fact n

def volume : List (List Nat) → Nat
  | [] => 1
  | a :: rest => a.length * volume rest

def fits : List (List Nat) → List Nat → Prop
  | [], _ => True
  | _ :: _, [] => False
  | a :: rest, x :: xs => x ∈ a ∧ fits rest xs

private def options (left : List Nat) : List (List Nat) → List Nat
  | [] => left
  | a :: _ => a.filter (fun x => decide (x ∈ left))

private def enumRows : Nat → List Nat → List (List Nat) → List (List Nat)
  | 0, _, _ => [[]]
  | n+1, left, caps =>
    (options left caps).flatMap (fun x =>
      (enumRows n (left.erase x) caps.tail).map (List.cons x))

private theorem sizeByInclusion {α : Type} [DecidableEq α] (xs ys : List α)
    (h : xs.Nodup) (sub : xs ⊆ ys) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨hne, nodup⟩ := List.nodup_cons.mp h
    have mem : x ∈ ys := sub (by simp)
    have sm : xs ⊆ ys.erase x := by
      intro z hz
      have diff : z ≠ x := by rintro rfl; exact hne hz
      exact (List.mem_erase_of_ne diff).mpr (sub (List.mem_cons_of_mem _ hz))
    have sz := ih (ys.erase x) nodup sm
    rw [List.length_erase_of_mem mem] at sz
    have := List.length_pos_of_mem mem
    simp only [List.length_cons]
    omega

private theorem cover (xs left : List Nat) (caps : List (List Nat))
    (h : xs.Nodup) (sub : xs ⊆ left) (ok : fits caps xs) :
    xs ∈ enumRows xs.length left caps := by
  induction xs generalizing left caps with
  | nil => simp [enumRows]
  | cons x xs ih =>
    have hx : x ∈ left := sub (by simp)
    have opts : x ∈ options left caps ∧ fits caps.tail xs := by
      cases caps with
      | nil => exact ⟨hx, trivial⟩
      | cons a more =>
        obtain ⟨ha, ht⟩ := ok
        exact ⟨List.mem_filter.mpr ⟨ha, decide_eq_true hx⟩, ht⟩
    obtain ⟨hne, nodup⟩ := List.nodup_cons.mp h
    have sm : xs ⊆ left.erase x := by
      intro z hz
      have diff : z ≠ x := by rintro rfl; exact hne hz
      exact (List.mem_erase_of_ne diff).mpr (sub (List.mem_cons_of_mem _ hz))
    rw [List.length_cons, enumRows]
    exact List.mem_flatMap.mpr ⟨x, opts.1, List.mem_map.mpr
      ⟨xs, ih (left.erase x) caps.tail nodup sm opts.2, rfl⟩⟩

private theorem batch (l : List Nat) (f : Nat → List (List Nat)) (t : Nat)
    (bound : ∀ x ∈ l, (f x).length ≤ t) :
    (l.flatMap f).length ≤ l.length * t := by
  induction l with
  | nil => simp
  | cons x xs ih =>
    rw [List.flatMap_cons, List.length_append, List.length_cons, Nat.succ_mul,
      Nat.add_comm _ t]
    exact Nat.add_le_add (bound x (by simp))
      (ih fun z hz => bound z (List.mem_cons_of_mem _ hz))

private theorem count (n : Nat) (left : List Nat) (caps : List (List Nat))
    (len : left.length = n) (le : caps.length ≤ n) :
    (enumRows n left caps).length ≤ volume caps * fact (n - caps.length) := by
  induction n generalizing left caps with
  | zero =>
    have : caps = [] := List.length_eq_zero_iff.mp (by omega)
    simp [this, enumRows, volume, fact]
  | succ n ih =>
    rw [enumRows]
    refine Nat.le_trans (batch _ _ (volume caps.tail * fact (n - caps.tail.length)) ?_) ?_
    · intro x hx
      have mem : x ∈ left := by
        cases caps with
        | nil => exact hx
        | cons a more => exact of_decide_eq_true (List.mem_filter.mp hx).2
      rw [List.length_map]
      apply ih
      · rw [List.length_erase_of_mem mem, len, Nat.add_sub_cancel]
      · rw [List.length_tail]
        omega
    · cases caps with
      | nil => simp [options, volume, len, fact]
      | cons a more =>
        simp only [options, List.tail_cons, List.length_cons, Nat.succ_sub_succ_eq_sub,
          volume, Nat.mul_assoc]
        exact Nat.mul_le_mul_right _ (List.length_filter_le _ _)

/-- Count a common list of distinct permutations, with row projections
bounded even by supersets coming from different witnesses for each row. -/
theorem projectionCount (k : Nat) (B caps : List (List Nat))
    (distinct : B.Nodup) (rows : caps.length ≤ k)
    (perm : ∀ p ∈ B, p.length = k ∧ p.Nodup ∧ p ⊆ List.range k)
    (images : ∀ p ∈ B, fits caps p) :
    B.length ≤ volume caps * fact (k - caps.length) := by
  apply Nat.le_trans _ (count k (List.range k) caps List.length_range rows)
  apply sizeByInclusion B _ distinct
  intro p hp
  obtain ⟨len, nd, sub⟩ := perm p hp
  have h := cover p (List.range k) caps nd sub (images p hp)
  rw [len] at h
  exact h

#print axioms projectionCount
end PhaseCost
