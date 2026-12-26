import Std

namespace Residue.Movement
variable {G : Type} [DecidableEq G]
abbrev Row (G : Type) := G × Nat

/-- Weighted multiplicity of a specified sum. -/
def mass (z : G) : List (Row G) → Nat
  | [] => 0
  | (y,w) :: xs => (if y = z then w else 0) + mass z xs

def weight : List (Row G) → Nat
  | [] => 0
  | x :: xs => x.2 + weight xs

def budget (xs : List (Row G)) : List G → Nat
  | [] => 0
  | z :: zs => mass z xs + budget xs zs

theorem count_all (xs : List (Row G)) (zs : List G)
    (covered : ∀ x ∈ xs, x.1 ∈ zs) : weight xs ≤ budget xs zs := by
  induction xs with
  | nil => simp [weight]
  | cons x xs ih =>
    obtain ⟨y,w⟩ := x
    have hs := ih (fun a ha => covered a (by simp [ha]))
    have mem : y ∈ zs := covered (y,w) (by simp)
    have aux : ∀ vs : List G,
        (if y ∈ vs then w else 0) + budget xs vs ≤ budget ((y,w)::xs) vs := by
      intro vs
      induction vs with
      | nil => simp [budget]
      | cons z vs hyp =>
        simp only [budget, mass, List.mem_cons]
        by_cases e : y = z
        · subst y
          simp only [if_true, true_or]
          split at hyp <;> omega
        · simp only [e, if_false, false_or]
          omega
    have bound := aux zs
    rw [if_pos mem] at bound
    exact Nat.le_trans (Nat.add_le_add_left hs w) bound

theorem merge (z : G) (xs ys : List (Row G)) :
    mass z (xs ++ ys) = mass z xs + mass z ys := by
  induction xs with
  | nil => simp [mass]
  | cons x xs ih =>
    obtain ⟨y,w⟩ := x
    simp [mass, ih, Nat.add_assoc]

variable (add sub : G → G → G)

/-- Generate both extensions, doubling the weight of the one-extension
    exactly when no zero-extension has its value. -/
def takeOne (xs : List (Row G)) (a : G) (x : Row G) : Row G :=
  (add x.1 a, (if mass (add x.1 a) xs = 0 then 2 else 1) * x.2)

def rows (zero : G) : List G → List (Row G)
  | [] => [(zero,1)]
  | a :: as =>
    let xs := rows zero as
    xs ++ xs.map (takeOne add xs a)

theorem positive (zero : G) (as : List G) : ∀ x ∈ rows add zero as, 0 < x.2 := by
  induction as with
  | nil => simp [rows]
  | cons a as ih =>
    intro x hx
    rw [rows, List.mem_append] at hx
    rcases hx with old | new
    · exact ih x old
    · obtain ⟨y, hy, rfl⟩ := List.mem_map.mp new
      have pos := ih y hy
      simp only [takeOne]
      split <;> omega

theorem no_value (xs : List (Row G)) (z : G) (pos : ∀ x ∈ xs, 0 < x.2) :
    mass z xs = 0 ↔ ∀ x ∈ xs, x.1 ≠ z := by
  induction xs with
  | nil => simp [mass]
  | cons x xs ih =>
    obtain ⟨y,w⟩ := x
    have hw : 0 < w := pos (y,w) (by simp)
    have tail := ih (fun t ht => pos t (by simp [ht]))
    by_cases e : y = z
    · subst y
      simp [mass, Nat.ne_of_gt hw]
    · simp [mass, e, tail]

variable (cancel : ∀ y a z, add y a = z ↔ y = sub z a)
include cancel

theorem shift (base xs : List (Row G)) (a z : G) :
    mass z (xs.map (takeOne add base a)) =
    (if mass z base = 0 then 2 else 1) * mass (sub z a) xs := by
  induction xs with
  | nil => simp [mass]
  | cons x xs ih =>
    obtain ⟨y,w⟩ := x
    rw [List.map_cons, mass, ih, mass, Nat.mul_add]
    simp only [takeOne]
    by_cases e : add y a = z
    · rw [if_pos e, if_pos ((cancel y a z).mp e), e]
    · simp [e, mt (cancel y a z).mpr e]

theorem cap (zero : G) (as : List G) (z : G) :
    mass z (rows add zero as) ≤ 2 ^ as.length := by
  induction as generalizing z with
  | nil => simp [rows, mass]; split <;> decide
  | cons a as ih =>
    rw [rows, merge, shift add sub cancel, List.length_cons, Nat.pow_succ]
    have left := ih z
    have right := ih (sub z a)
    split <;> omega

/-- Reverse exponential moment bound, with all 2^r choices counted.
    The supplied list of attainable values may also have repetitions. -/
theorem reverse_bound (zero : G) (as zs : List G)
    (cover : ∀ x ∈ rows add zero as, x.1 ∈ zs) :
    weight (rows add zero as) ≤ zs.length * 2 ^ as.length := by
  apply Nat.le_trans (count_all _ _ cover)
  clear cover
  induction zs with
  | nil => simp [budget]
  | cons z zs ih =>
    rw [budget, List.length_cons, Nat.succ_mul]
    have term := cap add sub cancel zero as z
    omega

#print axioms count_all
#print axioms positive
#print axioms no_value
#print axioms shift
#print axioms cap
#print axioms reverse_bound
end Residue.Movement
