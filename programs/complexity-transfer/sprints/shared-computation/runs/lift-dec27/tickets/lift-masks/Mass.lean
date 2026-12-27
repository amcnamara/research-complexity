import Costs
import Mathlib.Data.Fin.Tuple.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.Order.BigOperators.Ring.Finset

/-! Product measures and head sections. The first Bool in a table is true
exactly for a constant pair. The second is its value at address false. -/
namespace Masks
open Finset
open scoped Classical
noncomputable section

abbrev Word (X : Type) (n : ℕ) := Fin n → X
abbrev Row := Word Bool
abbrev Table := Bool × Bool
abbrev Col := Word Table

variable {X : Type} {n : ℕ}
def pre (x : X) (w : Word X n) : Word X (n+1) := Fin.cons x w
@[simp] lemma pre0 (x : X) (w : Word X n) : pre x w 0 = x := by simp [pre]
@[simp] lemma preS (x : X) (w : Word X n) (i : Fin n) :
    pre x w i.succ = w i := by simp [pre]

def sec (A : Set (Word X (n+1))) (i : X) : Set (Word X n) :=
  {x | pre i x ∈ A}

def mass [Fintype X] (w : X → ℚ) (A : Set (Word X n)) :=
  ∑ x : Word X n, if x ∈ A then ∏ i, w (x i) else 0

def fair (_ : Bool) : ℚ := 1/2
def tilted (q : ℚ) (i : Table) : ℚ := if i.1 then q*s q/2 else (1-q)/2

lemma fair0 (i : Bool) : 0 ≤ fair i := by norm_num [fair]
lemma tilted0 {q : ℚ} (lo : 0 < q) (hi : q < 1) (i : Table) :
    0 ≤ tilted q i := by
  unfold tilted
  split
  · exact div_nonneg (mul_nonneg lo.le (sPos lo hi).le) (by norm_num)
  · exact div_nonneg (sub_nonneg.mpr hi.le) (by norm_num)

variable [Fintype X] {w : X → ℚ}

lemma mass0 (h : ∀ i, 0 ≤ w i) (A : Set (Word X n)) : 0 ≤ mass w A := by
  apply sum_nonneg
  intro x _
  split
  · exact prod_nonneg fun i _ => h _
  · exact le_rfl

lemma unionInter (w : X → ℚ) (A B : Set (Word X n)) :
    mass w (A ∪ B) + mass w (A ∩ B) = mass w A + mass w B := by
  unfold mass
  rw [← sum_add_distrib, ← sum_add_distrib]
  exact sum_congr rfl fun x _ => by
    by_cases a : x ∈ A <;> by_cases b : x ∈ B <;> simp [a,b]

lemma mono (h : ∀ i, 0 ≤ w i) {A B : Set (Word X n)} (ab : A ⊆ B) :
    mass w A ≤ mass w B := by
  apply sum_le_sum
  intro x _
  by_cases a : x ∈ A
  · simp [a, ab a]
  · rw [if_neg a]
    split
    · exact prod_nonneg fun i _ => h _
    · exact le_rfl

lemma splitMass (w : X → ℚ) (A : Set (Word X (n+1))) :
    mass w A = ∑ i, w i * mass w (sec A i) := by
  unfold mass
  rw [← Equiv.sum_comp (Fin.consEquiv (fun _ : Fin (n+1) => X)), Fintype.sum_prod_type]
  apply sum_congr rfl
  intro i _
  rw [mul_sum]
  apply sum_congr rfl
  intro x _
  change (if pre i x ∈ A then ∏ j, w (pre i x j) else 0) =
    w i * (if pre i x ∈ A then ∏ j, w (x j) else 0)
  rw [Fin.prod_univ_succ]
  simp only [pre0,preS,mul_ite,mul_zero]

def avg (f : Bool → ℚ) := (f false + f true)/2

lemma avgPick (f : Bool → ℚ) : ∃ b, avg f ≤ f b := by
  unfold avg
  rcases le_total (f false) (f true) with h|h
  · exact ⟨true, by linarith⟩
  · exact ⟨false, by linarith⟩

lemma avg0 {f : Bool → ℚ} (h : ∀ b, 0 ≤ f b) : 0 ≤ avg f :=
  div_nonneg (add_nonneg (h _) (h _)) (by norm_num)

lemma rows (A : Set (Row (n+1))) :
    mass fair A = avg (fun i => mass fair (sec A i)) := by
  rw [splitMass,Fintype.sum_bool]
  unfold avg fair
  ring

def slice (q : ℚ) (B : Set (Col (n+1))) (c : Bool) :=
  avg (fun i => mass (tilted q) (sec B (c,i)))

lemma cols (q : ℚ) (B : Set (Col (n+1))) :
    mass (tilted q) B = (1-q)*slice q B false + q*s q*slice q B true := by
  rw [splitMass,Fintype.sum_prod_type]
  simp only [Fintype.sum_bool, tilted, if_false, if_true, Bool.false_eq_true, slice, avg]
  ring

end
end Masks
