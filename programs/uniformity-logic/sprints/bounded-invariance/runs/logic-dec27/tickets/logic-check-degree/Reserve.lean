import Std

namespace DegreeReserve

variable {V : Type}

/-- Sum of the walk bounds from length zero through i. -/
def bound (D : Nat) : Nat → Nat
  | 0 => 1
  | i+1 => 1 + D * bound D i

/-- Prepend the length-zero walk. Extending the previous list gives
    every positive-length walk, possibly with repeated endpoints. -/
def ends (adj : V → List V) (r : V) : Nat → List V
  | 0 => [r]
  | i+1 => r :: (ends adj r i).flatMap adj

theorem stay (adj : V → List V) (r : V) (i : Nat) (x : V)
    (h : x ∈ ends adj r i) : x ∈ ends adj r (i+1) := by
  induction i generalizing x with
  | zero =>
    simp [ends] at h
    exact List.mem_cons.mpr (Or.inl h)
  | succ i ih =>
    rcases List.mem_cons.mp h with same|prev
    · exact List.mem_cons.mpr (Or.inl same)
    obtain ⟨y,hy,e⟩ := List.mem_flatMap.mp prev
    exact List.mem_cons.mpr (Or.inr (List.mem_flatMap.mpr ⟨y,ih y hy,e⟩))

theorem layer (adj : V → List V) (r : V) (i : Nat) (x : V) :
    x ∈ ends adj r (i+1) ↔
      x ∈ ends adj r i ∨ ∃ y, y ∈ ends adj r i ∧ x ∈ adj y := by
  constructor
  · intro h
    rcases List.mem_cons.mp h with same|prev
    · left
      cases i <;> exact List.mem_cons.mpr (Or.inl same)
    · exact Or.inr (List.mem_flatMap.mp prev)
  · rintro (old | via)
    · exact stay adj r i x old
    · exact List.mem_cons.mpr (Or.inr (List.mem_flatMap.mpr via))

theorem size (adj : V → List V) (D : Nat) (degree : ∀ x, (adj x).length ≤ D)
    (r : V) (i : Nat) : (ends adj r i).length ≤ bound D i := by
  have step (xs : List V) : (xs.flatMap adj).length ≤ D * xs.length := by
    induction xs with
    | nil => simp
    | cons x xs ih =>
      rw [List.flatMap_cons, List.length_append, List.length_cons, Nat.mul_succ]
      have := degree x
      omega
  induction i with
  | zero => exact Nat.le_refl _
  | succ i ih =>
    have h := Nat.le_trans (step (ends adj r i)) (Nat.mul_le_mul_left D ih)
    rw [ends, List.length_cons, bound]
    omega

theorem included (xs ys : List V) (nd : xs.Nodup) (sub : ∀ x ∈ xs, x ∈ ys) :
    xs.length ≤ ys.length := by
  classical
  induction xs generalizing ys with
  | nil => exact Nat.zero_le _
  | cons x xs ih =>
    have hit := sub x (by simp)
    obtain ⟨fresh,tail⟩ := List.nodup_cons.mp nd
    have count : xs.length ≤ (ys.erase x).length := by
      apply ih _ tail
      intro y hy
      have ne : y ≠ x := by
        intro eq
        exact fresh (eq ▸ hy)
      exact (List.mem_erase_of_ne ne).mpr (sub y (by simp [hy]))
    rw [List.length_erase_of_mem hit] at count
    obtain ⟨a,b,rfl⟩ := List.mem_iff_append.mp hit
    simp only [List.length_cons,List.length_append] at count ⊢
    omega

/-- A large list of distinct nonisolated vertices cannot be covered
    by the marked ball together with a retained closed neighborhood. -/
theorem outside (adj : V → List V) (D : Nat) (degree : ∀ x, (adj x).length ≤ D)
    (r : V) (q : Nat) (points : List V) (nd : points.Nodup)
    (live : ∀ x ∈ points, ∃ y, y ∈ adj x)
    (many : bound D (q+1) + D + 2 ≤ points.length) (x : V) :
    ∃ y, (∃ z, z ∈ adj y) ∧ y ∉ ends adj r q ∧ x ≠ y ∧ y ∉ adj x := by
  classical
  apply Classical.byContradiction
  intro fail
  have allUsed (y : V) (hy : y ∈ points) :
      y ∈ ends adj r (q+1) ++ (x :: adj x) := by
    by_cases inside : y ∈ ends adj r q
    · exact List.mem_append.mpr (Or.inl (stay _ _ _ _ inside))
    by_cases eq : x = y
    · exact List.mem_append.mpr (Or.inr (List.mem_cons.mpr (Or.inl eq.symm)))
    by_cases e : y ∈ adj x
    · exact List.mem_append.mpr (Or.inr (List.mem_cons.mpr (Or.inr e)))
    exact False.elim (fail ⟨y,live y hy,inside,eq,e⟩)
  have count := included points _ nd allUsed
  rw [List.length_append,List.length_cons] at count
  have := size adj D degree r (q+1)
  have := degree x
  omega

#print axioms layer
#print axioms size
#print axioms outside
end DegreeReserve
