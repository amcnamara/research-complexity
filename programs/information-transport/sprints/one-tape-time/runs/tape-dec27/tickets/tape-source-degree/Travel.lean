import Initials
import Mathlib.Tactic.Ring

/-!
Upper bound for the distance-weighted count of visits.
del is the Delannoy array. The recurrence below is finite.
-/
namespace DegreeRows
open Finset

def del : ℕ → ℕ → ℕ
  | 0,_ => 1
  | _+1,0 => 1
  | i+1,j+1 => del i (j+1) + del (i+1) j + del i j

theorem positive (i j : ℕ) : 0 < del i j := by
  induction i generalizing j with
  | zero => simp [del]
  | succ i ih =>
    cases j with
    | zero => simp [del]
    | succ j => rw [del]; have := ih j; omega

theorem monomialZero (k : ℕ) : dim 0 k = 1 := by simp [dim,sum_range_succ']
theorem onlyStart (m : ℕ) : dim m 0 = 1 := by simp [dim]

def work (d i j : ℕ) := ∑ m ∈ range (d+1), 2^(d-m) * dim m i * dim m j

theorem shift (d i j : ℕ) : work (d+1) i j = 2^(d+1) +
    ∑ m ∈ range (d+1), 2^(d-m)*dim (m+1) i*dim (m+1) j := by
  rw [work, sum_range_succ',add_comm]
  simp only [monomialZero,mul_one,Nat.sub_zero,Nat.add_sub_add_right]

theorem wStep (d i j : ℕ) : work (d+1) (i+1) (j+1) =
    2^(d+1) + (work d (i+1) (j+1) + work d i (j+1) + work d (i+1) j + work d i j) := by
  rw [shift]
  unfold work
  simp only [pascal,← sum_add_distrib]
  congr 1
  apply sum_congr rfl
  intro m _
  ring

theorem wLeft (d j : ℕ) : work (d+1) 0 (j+1) =
    2^(d+1) + (work d 0 (j+1) + work d 0 j) := by
  rw [shift]
  unfold work
  simp only [onlyStart,pascal,← sum_add_distrib,mul_add]

theorem wRight (d i : ℕ) : work (d+1) (i+1) 0 =
    2^(d+1) + (work d (i+1) 0 + work d i 0) := by
  rw [shift]
  unfold work
  simp only [onlyStart,pascal,← sum_add_distrib,mul_add,mul_one]

theorem billBound (d i j : ℕ) :
    work d i j + 2^d ≤ 2^d * del (i+1) (j+1) := by
  induction d generalizing i j with
  | zero =>
    simp [work,monomialZero]
    rw [del]
    have := positive i j
    have := positive i (j+1)
    omega
  | succ d ih =>
    cases i <;> cases j
    · have eq : work (d+1) 0 0 = 2^(d+1) + work d 0 0 := by
        rw [shift]; simp only [work,onlyStart]
      rw [eq,pow_succ]
      specialize ih 0 0
      simp only [del] at ih ⊢
      linarith
    · rename_i j
      rw [wLeft,del,pow_succ]
      have h := ih 0 (j+1)
      have g := ih 0 j
      simp only [del] at h g ⊢
      linarith only [h,g]
    · rename_i i
      rw [wRight,del,pow_succ]
      have h := ih (i+1) 0
      have g := ih i 0
      simp only [del] at h g ⊢
      linarith only [h,g]
    · rename_i i j
      rw [wStep,del,pow_succ]
      have hi := ih (i+1) (j+1)
      rw [del] at hi
      linarith only [hi,ih i (j+1),ih (i+1) j,ih i j]

theorem travel {V : ℕ → ℕ} (d k : ℕ)
    (distance : ∀ m ≤ d, V m ≤ 2^(d-m) * dim m k * dim m k) :
    ∑ m ∈ range (d+1), V m ≤ 2^d * del (k+1) (k+1) := by
  apply le_trans _ ((Nat.le_add_right _ _).trans (billBound d k k))
  exact sum_le_sum fun m hm => distance m (Nat.le_of_lt_succ (mem_range.mp hm))

end DegreeRows
#print axioms DegreeRows.billBound
#print axioms DegreeRows.travel
