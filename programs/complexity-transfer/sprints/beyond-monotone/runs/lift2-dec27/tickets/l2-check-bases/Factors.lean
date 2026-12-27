import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Logic.Equiv.Defs

namespace FixedBases
abbrev Bit := ZMod 2

/-- A nonzero row relation supported on the selected columns witnesses
    that a unit vector at its distinguished row cannot be synthesized.
    No assumptions on rows added to the matrix are needed. -/
theorem missing {R C : Type} [DecidableEq R] (A : R → C → Bit)
    (j : R) (earlier : Finset R) (S : Finset C)
    (away : j ∉ earlier)
    (dep : ∀ k ∈ S, A j k = ∑ i ∈ earlier, A i k) :
    ¬ ∃ b : C → Bit, ∀ i, ∑ k ∈ S, b k * A i k = if i = j then 1 else 0 := by
  rintro ⟨b, hb⟩
  have bad : (1 : Bit) = 0 := by
    calc
      1 = ∑ k ∈ S, b k * A j k := by simpa using (hb j).symm
      _ = ∑ k ∈ S, ∑ i ∈ earlier, b k * A i k := by
        apply Finset.sum_congr rfl
        intro k hk
        rw [dep k hk, Finset.mul_sum]
      _ = ∑ i ∈ earlier, ∑ k ∈ S, b k * A i k := Finset.sum_comm
      _ = 0 := by
        apply Finset.sum_eq_zero
        intro i hi
        have h : i ≠ j := by rintro rfl; exact away hi
        simpa [h] using hb i
  exact one_ne_zero bad

/-- Gates express the internal column equations in topological order.
    At a disabled leaf the equation is constant zero. At a retained
    vertex its value is the sum of predecessor values. -/
abbrev Tape (k : ℕ) := Fin k → Bit
abbrev Rules (k : ℕ) := (i : Fin k) → Tape i.val → Bit

variable {k : ℕ}
def earlier (y : Tape k) (i : Fin k) : Tape i.val :=
  fun j => y ⟨j.val, Nat.lt_trans j.isLt i.isLt⟩

def run (step : Rules k) (i : Fin k) : Bit :=
  step i (fun j => run step ⟨j.val, Nat.lt_trans j.isLt i.isLt⟩)
termination_by i.val
decreasing_by exact j.isLt

def Fits (step : Rules k) (y : Tape k) : Prop :=
  ∀ i, y i = step i (earlier y i)

theorem extension (step : Rules k) (y : Tape k) :
    Fits step y ↔ y = run step := by
  constructor
  · intro ok
    have byLength : ∀ t, ∀ i : Fin k, i.val < t → y i = run step i := by
      intro t
      induction t with
      | zero => intro i hi; omega
      | succ t ih =>
        intro i hi
        rw [ok i, run]
        apply congrArg (step i)
        funext j
        apply ih
        exact Nat.lt_of_lt_of_le j.isLt (Nat.le_of_lt_succ hi)
    funext i
    exact byLength k i i.isLt
  · rintro rfl i
    conv => lhs; rw [run]
    rfl

/-- x stores the coefficients at the outgoing roots. Other fixed roots
    are suppressed. test includes the enabled identity and sink constraints.
    The equivalence keeps x, so it also keeps any fixed-target test on x. -/
def restrictEquiv {X : Type} (step : X → Rules k) (test : X → Tape k → Prop)
    (target : X → Prop) :
    {p : X × Tape k // Fits (step p.1) p.2 ∧ test p.1 p.2 ∧ target p.1} ≃
    {x : X // test x (run (step x)) ∧ target x} where
  toFun p := ⟨p.val.1, by
    have e := (extension _ _).mp p.property.1
    exact ⟨e ▸ p.property.2.1, p.property.2.2⟩⟩
  invFun x := ⟨(x.val, run (step x.val)), (extension _ _).mpr rfl, x.property⟩
  left_inv p := by
    apply Subtype.ext
    exact Prod.ext rfl ((extension _ _).mp p.property.1).symm
  right_inv _ := rfl

/-- Exact width and number of unprogrammed roots after inserting
    the permanently disabled unit at the front of the chosen basis. -/
theorem space (n g h : ℕ) (hg : g < n) (hpos : 1 ≤ h) (fit : h + g ≤ n) :
    h ≤ 2*n ∧ n+g+1-h ≤ 2*n ∧ n+g+1 ≤ 2*n := by omega

#print axioms missing
#print axioms extension
#print axioms restrictEquiv
#print axioms space
end FixedBases
