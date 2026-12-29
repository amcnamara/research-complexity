import Mathlib.Data.Nat.Basic

namespace SharedAmplification.Stages

variable {F : Type*}
abbrev Data (F : Type*) := ℕ → F

/-- At output i, a stage may inspect only positive coordinates
    within inclusive distance d of i. -/
def Within (d : ℕ) (P : Data F → Data F) : Prop :=
  ∀ i, 0 < i → ∀ x y, (∀ j, 0 < j → j ≤ i+d → i ≤ j+d → x j = y j) →
    P x i = P y i

variable {r s w : ℕ} {A B P : Data F → Data F} {x y : Data F}

/-- A rank increment checks row r+1 in the shifted window. -/
theorem twoStages (size : 0 < s)
    (first : Within (4*s-1) A) (second : Within (4*s-1) B)
    (shifted : ∀ j, r+1-8*s < j → j ≤ r+1+8*s → x j = y j) :
    B (A x) (r+1) = B (A y) (r+1) := by
  apply second _ (by omega)
  intro k pos high low
  apply first k pos
  intro j posj highj lowj
  exact shifted j (by omega) (by omega)

/-- With an inclusive bound, check before dropping the outgoing value. -/
theorem keepThroughTest (locality : Within w P)
    (old : ∀ j, r-w < j → j ≤ r+w → x j = y j)
    (fresh : x (r+w+1) = y (r+w+1)) : P x (r+1) = P y (r+1) := by
  apply locality _ (by omega)
  intro j pos high low
  by_cases last : j = r+w+1
  · rw [last, fresh]
  · exact old j (by omega) (by omega)

/-- Two inputs agree throughout the shifted window at r = w = 2,
    yet the cycle (2,3,1) distinguishes them at row three. -/
def rotate (x : Data Bool) (i : ℕ) : Bool :=
  if i = 3 then x 1 else if i < 3 then x (i+1) else x i

theorem tight : Within 2 rotate ∧
    ∃ x y : Data Bool, (∀ j, 3-2 < j → j ≤ 3+2 → x j = y j) ∧
      rotate x 3 ≠ rotate y 3 := by
  constructor
  · intro i hi x y eq
    unfold rotate
    split
    · apply eq <;> omega
    · split <;> apply eq <;> omega
  · refine ⟨(fun j => decide (j = 1)), (fun _ => false), ?_, by decide⟩
    intro j lower _
    simp [show j ≠ 1 by omega]

#print axioms twoStages
#print axioms keepThroughTest
#print axioms tight
end SharedAmplification.Stages
