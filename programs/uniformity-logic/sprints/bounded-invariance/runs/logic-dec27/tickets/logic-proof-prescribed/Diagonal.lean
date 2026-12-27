import Std

namespace Diagonal

/-- One trial can run all inputs in order, with a common summary and advice
    already fixed. A leaf carries the entire output vector. -/
inductive Trial (Q R : Type) where
  | done (out : R)
  | ask (q : Q) (next : Bool → Trial Q R)

variable {Q R : Type}

def run (answers : Q → Bool) : Trial Q R → R
  | .done out => out
  | .ask q next => run answers (next (answers q))

def trace (answers : Q → Bool) : Trial Q R → List Q
  | .done _ => []
  | .ask q next => q :: trace answers (next (answers q))

theorem stable (old new : Q → Bool) (t : Trial Q R)
    (same : ∀ q ∈ trace old t, old q = new q) :
    run new t = run old t := by
  induction t with
  | done => rfl
  | ask q next ih =>
    have atq := same q (by simp [trace])
    simp only [run, ← atq]
    apply ih
    intro y hy
    exact same y (by simp [trace, hy])

theorem size {X : Type} (xs ys : List X) (nd : xs.Nodup)
    (incl : ∀ x ∈ xs, x ∈ ys) : xs.length ≤ ys.length := by
  classical
  induction xs generalizing ys with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨absent, tail⟩ := List.nodup_cons.mp nd
    have here := incl x (by simp)
    have smaller : xs.length ≤ (ys.erase x).length := by
      apply ih _ tail
      intro z hz
      have ne : z ≠ x := by
        intro h
        exact absent (h ▸ hz)
      exact (List.mem_erase_of_ne ne).mpr (incl z (by simp [hz]))
    rw [List.length_erase_of_mem here] at smaller
    have := List.length_pos_of_mem here
    rw [List.length_cons]
    omega

theorem miss {X : Type} (xs ys : List X) (nd : xs.Nodup)
    (large : ys.length < xs.length) : ∃ x ∈ xs, x ∉ ys := by
  apply Classical.byContradiction
  intro covered
  apply Nat.not_le.mpr large
  apply size _ _ nd
  intro x hx
  exact Classical.byContradiction fun h => covered ⟨x, hx, h⟩

theorem cost (ts : List (Trial Q R)) (old : Q → Bool) (p : Nat)
    (clock : ∀ t ∈ ts, (trace old t).length ≤ p) :
    (ts.flatMap (trace old)).length ≤ ts.length * p := by
  induction ts with
  | nil => simp
  | cons t ts ih =>
    have h := clock t (by simp)
    have tail := ih fun y hy => clock y (by simp [hy])
    rw [List.flatMap_cons, List.length_append, List.length_cons, Nat.succ_mul]
    omega

/-- Distinct result candidates and the possible raw addresses per index
    outnumber trials and their total queries respectively. Altering any
    subset of the selected raw addresses leaves every trial wrong. -/
theorem stage {I : Type} (ts : List (Trial Q R)) (old : Q → Bool)
    (vectors : List R) (raw : I → List Q) (p : Nat)
    (clock : ∀ t ∈ ts, (trace old t).length ≤ p)
    (distinct : vectors.Nodup) (many : ts.length < vectors.length)
    (unique : ∀ i, (raw i).Nodup)
    (enough : ∀ i, ts.length * p < (raw i).length) :
    ∃ v ∈ vectors, ∃ choice : I → Q, (∀ i, choice i ∈ raw i) ∧
      ∀ new : Q → Bool, (∀ q, old q ≠ new q → ∃ i, choice i = q) →
        ∀ t ∈ ts, run new t ≠ v := by
  classical
  obtain ⟨v, hv, ne⟩ := miss vectors (ts.map (run old)) distinct (by simpa)
  let unseen := fun i => miss (raw i) (ts.flatMap (trace old)) (unique i)
    (Nat.lt_of_le_of_lt (cost ts old p clock) (enough i))
  refine ⟨v, hv, fun i => (unseen i).choose, fun i => (unseen i).choose_spec.1, ?_⟩
  intro new changes t ht
  have fix : run new t = run old t := by
    apply stable
    intro q hq
    apply Classical.byContradiction
    intro differ
    obtain ⟨i, same⟩ := changes q differ
    have bad := (unseen i).choose_spec.2
    apply bad
    change (unseen i).choose = q at same
    rw [same]
    exact List.mem_flatMap.mpr ⟨t, ht, hq⟩
  rw [fix]
  intro eq
  exact ne (List.mem_map.mpr ⟨t, ht, eq⟩)

#print axioms stable
#print axioms stage
end Diagonal
