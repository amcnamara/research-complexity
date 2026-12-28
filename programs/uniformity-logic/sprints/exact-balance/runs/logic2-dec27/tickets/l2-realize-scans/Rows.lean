import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.Floor.Ring
import Mathlib.Data.Real.Archimedean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Lemmas

/-!
The sizes argument supplies a pair of real slopes whose detuning has
one sign along the row. The same shift is used at every column boundary.
-/

namespace ScanRows

noncomputable def column (p q shift : ℤ) (x y : ℝ) : ℤ := p * ⌊x⌋ - q * ⌊y⌋ + shift

def good (z : ℤ) : Prop := -1 ≤ z ∧ z ≤ 2

def small (neg : Bool) (e : ℝ) : Prop :=
  if neg then -1 < e ∧ e ≤ 0 else 0 ≤ e ∧ e < 1

def correction (neg : Bool) (p : ℤ) : ℤ :=
  if neg then (if p = 2 then 1 else 0) else (if p = 2 then 0 else -1)

private theorem floors (x y : ℝ) (p q shift : ℤ)
    (lo : (-2:ℝ) < (p:ℝ) * ⌊x⌋ - (q:ℝ) * ⌊y⌋ + shift)
    (hi : (p:ℝ) * ⌊x⌋ - (q:ℝ) * ⌊y⌋ + shift < 3) :
    good (column p q shift x y) := by
  have a : -2 < column p q shift x y := by unfold column; exact_mod_cast lo
  have b : column p q shift x y < 3 := by unfold column; exact_mod_cast hi
  unfold good
  omega

/-- All four correction cases, including a possible zero error. -/
theorem carry (p q : ℤ) (neg : Bool) (x y : ℝ)
    (pair : p = 2 ∧ q = 1 ∨ p = 1 ∧ q = 3)
    (err : small neg (p*x - q*y)) :
    good (column p q (correction neg p) x y) := by
  have xl := Int.floor_le x
  have xu := Int.lt_floor_add_one x
  have yl := Int.floor_le y
  have yu := Int.lt_floor_add_one y
  rcases pair with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩ <;> cases neg <;>
    apply floors <;> norm_num [small, correction] at err ⊢ <;> linarith

/-- A slope between one and six gives a legal digit. -/
theorem digit (x a : ℝ) (lo : 1 ≤ a) (hi : a < 6) :
    1 ≤ ⌊x+a⌋ - ⌊x⌋ ∧ ⌊x+a⌋ - ⌊x⌋ ≤ 6 := by
  have h : (⌊x⌋:ℝ) < ⌊x+a⌋ := by
    linarith [Int.floor_le x, Int.lt_floor_add_one (x+a)]
  have k : (⌊x+a⌋:ℝ) < (⌊x⌋:ℝ) + 7 := by
    linarith [Int.floor_le (x+a), Int.lt_floor_add_one x]
  have u : ⌊x⌋ < ⌊x+a⌋ := by exact_mod_cast h
  have v : ⌊x+a⌋ < ⌊x⌋ + 7 := by exact_mod_cast k
  omega

/-- Taking differences cancels the translation exactly. -/
theorem rule (p q shift : ℤ) (x y x' y' : ℝ) :
    p * (⌊x'⌋ - ⌊x⌋) - q * (⌊y'⌋ - ⌊y⌋) =
      column p q shift x' y' - column p q shift x y := by
  unfold column
  ring

/-- The extra number of tags is an exact multiple of the short repeated
subwalk, independently of which length at most the state count occurs. -/
theorem padding {p B H l : ℕ} (h₁ : p ∣ B) (h₂ : B ∣ H) (h₃ : B ∣ l) (le : l ≤ H) :
    ∃ r : ℕ, l + p*r = H := by
  have e : p ∣ H-l := dvd_trans h₁ (Nat.dvd_sub h₂ h₃)
  obtain ⟨r,eq⟩ := e
  exact ⟨r,by omega⟩

/-- For one fixed type and one conditioning event, each column uses its
own finite conditional law. Observed names remain in the sum. -/
theorem inventory {I : Type} [Fintype I] {N U : I → Type}
    [∀ i, Fintype (N i)] [∀ i, Fintype (U i)]
    (w : ∀ i, U i → ℝ) (value : ∀ i, N i → U i → ℝ)
    (prob : ∀ i, N i → ℝ) (count : I → ℝ)
    (norm : ∀ i, ∑ u, w i u = 1)
    (marginals : ∀ i v, prob i v = ∑ u, w i u * value i v u)
    (fixed : ∀ i u, ∑ v, value i v u = count i) :
    ∑ i, ∑ v, prob i v = ∑ i, count i := by
  apply Finset.sum_congr rfl
  intro i _
  simp only [marginals]
  rw [Finset.sum_comm]
  simp only [← Finset.mul_sum, fixed]
  rw [← Finset.sum_mul, norm, one_mul]

#print axioms carry
#print axioms digit
#print axioms rule
#print axioms padding
#print axioms inventory

end ScanRows
