import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Group.Hom.Defs
import Mathlib.Tactic.Linarith

namespace CliqueCut
variable {A : Type*} [AddCommMonoid A]

def change (u : A) (f : A → ℝ) (x : A) : ℝ := f (x + u) - f x

def mixed : List A → (A → ℝ) → A → ℝ
  | [], f => f
  | a :: l, f => change a (mixed l f)

theorem commutes (l : List A) (a : A) (f : A → ℝ) (x : A) :
    mixed l (change a f) x = change a (mixed l f) x := by
  induction l generalizing x with
  | nil => rfl
  | cons b l ih =>
    simp only [mixed, change, ih]
    rw [add_right_comm x b a]
    linarith

def price (c : A →+ ℕ) : List A → ℕ
  | [] => 0
  | u :: l => c u + price c l

def small (l : List (A × ℕ)) := l.map Prod.fst
def big (l : List (A × ℕ)) := l.map (fun p => p.2 • p.1)

/-- A mixed difference zero at all fine cells remains zero on stretched
    cells. The additive cost restricts both hypotheses and conclusion to
    a finite simplex. -/
theorem stretch (c : A →+ ℕ) (l : List (A × ℕ)) (f : A → ℝ) (budget : ℕ)
    (zero : ∀ x, c x + price c (small l) ≤ budget → mixed (small l) f x = 0)
    (x : A) (fits : c x + price c (big l) ≤ budget) :
    mixed (big l) f x = 0 := by
  induction l generalizing f budget x with
  | nil => exact zero x fits
  | cons p l ih =>
    rcases p with ⟨a,n⟩
    change c x + (c (n • a) + price c (big l)) ≤ budget at fits
    change ∀ y, c y + (c a + price c (small l)) ≤ budget →
      change a (mixed (small l) f) y = 0 at zero
    change mixed (big l) f (x + n • a) - mixed (big l) f x = 0
    induction n with
    | zero => simp
    | succ n hn =>
      rw [succ_nsmul, map_add] at fits
      have first := hn (by omega)
      have last := ih (change a f) (budget - c a) (by
          intro y h
          rw [commutes]
          apply zero
          rw [map_nsmul] at fits
          omega) (x + n • a) (by rw [map_add]; omega)
      rw [commutes] at last
      unfold change at last
      rw [succ_nsmul, ← add_assoc]
      linarith

#print axioms commutes
#print axioms stretch
end CliqueCut
