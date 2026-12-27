import Std

namespace Packing

variable {I : Type}
abbrev Word (I : Type) := I → Bool
def sub (x y : Word I) := ∀ i, x i → y i
def separated (js : List I) (x y : Word I) := ∃ i ∈ js, x i ≠ y i

/-- Deleting a single coordinate is injective on an antichain. -/
theorem deletion (j : I) (js : List I) (complete : ∀ i, i = j ∨ i ∈ js)
    {x y : Word I} (xy : ¬ sub x y) (yx : ¬ sub y x) :
    separated js x y := by
  by_cases h : x j = true
  · apply Classical.byContradiction
    intro fail
    apply yx
    intro i yi
    rcases complete i with rfl | mem
    · exact h
    by_cases eq : x i = y i
    · exact eq.trans yi
    exact False.elim (fail ⟨i,mem,eq⟩)
  apply Classical.byContradiction
  intro fail
  apply xy
  intro i xi
  rcases complete i with rfl | mem
  · exact False.elim (h xi)
  by_cases eq : x i = y i
  · exact eq.symm.trans xi
  exact False.elim (fail ⟨i,mem,eq⟩)

variable (w : I → Bool → Nat)

def weight (js : List I) (x : Word I) : Nat :=
  (js.map (fun i => w i (x i))).foldr (· * ·) 1
def volume (js : List I) : Nat :=
  (js.map (fun i => w i false + w i true)).foldr (· * ·) 1
def mass (js : List I) (xs : List (Word I)) : Nat :=
  (xs.map (weight w js)).sum

theorem split (j : I) (js : List I) (xs : List (Word I)) :
    mass w (j::js) xs =
    w j false * mass w js (xs.filter fun x => !(x j)) +
    w j true * mass w js (xs.filter fun x => x j) := by
  induction xs with
  | nil => simp [mass]
  | cons x xs ih =>
    change weight w (j::js) x + mass w (j::js) xs = _
    rw [ih]
    cases h : x j <;> simp [List.filter_cons, h, mass, weight, Nat.mul_add] <;> omega

theorem tail (j : I) (js : List I) (xs : List (Word I))
    (s : xs.Pairwise (separated (j::js))) (b : Bool) :
    (xs.filter fun x => x j == b).Pairwise (separated js) := by
  induction xs with
  | nil => simp
  | cons x xs ih =>
    obtain ⟨h,t⟩ := List.pairwise_cons.mp s
    rw [List.filter_cons]
    split
    next yes =>
      refine List.pairwise_cons.mpr ⟨?_,ih t⟩
      intro y hy
      obtain ⟨mem,yb⟩ := List.mem_filter.mp hy
      obtain ⟨i,idx,ne⟩ := h y mem
      rcases List.mem_cons.mp idx with rfl | inTail
      · exact False.elim (ne ((eq_of_beq yes).trans (eq_of_beq yb).symm))
      exact ⟨i,inTail,ne⟩
    next => exact ih t

/-- Sum within the cube. Use nonnegative integer weights by clearing denominators. -/
theorem productBound (js : List I) (xs : List (Word I))
    (s : xs.Pairwise (separated js)) : mass w js xs ≤ volume w js := by
  induction js generalizing xs with
  | nil =>
    cases xs with
    | nil => simp [mass]
    | cons x xs =>
      cases xs with
      | nil => simp [mass,weight,volume]
      | cons y ys =>
        obtain ⟨i,mem,_⟩ := (List.pairwise_cons.mp s).1 y (by simp)
        simp at mem
  | cons j js ih =>
    rw [split]
    change _ ≤ (w j false + w j true) * volume w js
    rw [Nat.add_mul]
    have h₀ := tail j js xs s false
    have h₁ := tail j js xs s true
    simp at h₀ h₁
    exact Nat.add_le_add (Nat.mul_le_mul_left _ (ih _ h₀)) (Nat.mul_le_mul_left _ (ih _ h₁))

theorem projected (j : I) (js : List I) (complete : ∀ i, i = j ∨ i ∈ js)
    (xs : List (Word I)) (s : xs.Pairwise fun x y => ¬ sub x y ∧ ¬ sub y x) :
    mass w js xs ≤ volume w js :=
  productBound w js xs (s.imp (fun h => deletion j js complete h.1 h.2))

theorem omissions {a b : Nat} (cap : (32-a)+(32-b) ≤ 31) :
    16 ≤ a ∨ 16 ≤ b := by omega

#print axioms deletion
#print axioms projected
#print axioms omissions

end Packing
