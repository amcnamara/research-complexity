import Mathlib.Data.Matrix.Rank
import Mathlib.Data.Fintype.Powerset
import Mathlib.Data.Fintype.BigOperators

/-! Column extraction for the full Index lift. Normalize the alternating
coefficient using the number of ones, which changes h by a global sign. -/

namespace IndexRank
open Finset

variable {I A K : Type*} [Fintype I] [DecidableEq I] [DecidableEq A] [Field K]

def toggle (i : I) (s : Finset I) := if i ∈ s then s.erase i else insert i s

theorem offDiag (h : Finset I → K) (x u : I → A) (hx : x ≠ u) :
    ∑ s : Finset I, h (s.filter fun i => x i = u i) * (-1 : K)^s.card = 0 := by
  obtain ⟨i, hi⟩ := Function.ne_iff.mp hx
  have same (s : Finset I) : (toggle i s).filter (fun j => x j = u j) =
      s.filter (fun j => x j = u j) := by
    ext j
    by_cases he : j = i
    · subst j
      simp [hi]
    · by_cases hm : i ∈ s <;> simp [toggle, hm, he]
  refine sum_ninvolution (toggle i) ?_ ?_ (fun _ => mem_univ _) ?_
  · intro s
    rw [same]
    by_cases hm : i ∈ s
    · have hh : s.card = (s.erase i).card + 1 := (card_erase_add_one hm).symm
      rw [toggle, if_pos hm, hh, pow_succ]
      simp
    · rw [toggle, if_neg hm, card_insert_of_not_mem hm, pow_succ]
      simp
  · intro s _ he
    have hh := congrArg (fun t : Finset I => i ∈ t) he
    by_cases hm : i ∈ s <;> simp [toggle, hm] at hh
  · intro s
    by_cases hm : i ∈ s <;> simp [toggle, hm]

variable [Fintype A]

def liftMatrix (h : Finset I → K) (A : Type*) : Matrix (I → A) (I → A → Bool) K :=
  Matrix.of fun x b => h (univ.filter fun i => b i (x i) = true)

def table (u : I → A) (s : Finset I) (i : I) (j : A) : Bool := decide (i ∈ s ∧ j = u i)

def differences (I A K : Type*) [Fintype I] [DecidableEq I] [Fintype A] [DecidableEq A]
    [Field K] : Matrix (I → A → Bool) (I → A) K :=
  Matrix.of fun b u => ∑ s : Finset I, if table u s = b then (-1 : K)^s.card else 0

theorem extract (h : Finset I → K) (ht : ∑ s : Finset I, h s * (-1 : K)^s.card = 1) :
    liftMatrix h A * differences I A K = 1 := by
  ext x u
  rw [Matrix.mul_apply, Matrix.one_apply]
  simp only [differences, Matrix.of_apply, mul_sum, mul_ite, mul_zero]
  rw [sum_comm]
  simp only [sum_ite_eq, mem_univ, if_true, liftMatrix, Matrix.of_apply]
  have ht' (s : Finset I) : (univ.filter fun i => table u s i (x i) = true) =
      s.filter (fun i => x i = u i) := by
    ext i
    simp [table]
  simp_rw [ht']
  by_cases hx : x = u
  · subst x
    simpa using ht
  · rw [if_neg hx]
    exact offDiag h x u hx

theorem fullRank (h : Finset I → K) (ht : ∑ s : Finset I, h s * (-1 : K)^s.card = 1) :
    (liftMatrix h A).rank = Fintype.card A ^ Fintype.card I := by
  have hh := Matrix.rank_mul_le_left (liftMatrix h A) (differences I A K)
  rw [extract h ht, Matrix.rank_one] at hh
  rw [← Fintype.card_fun]
  exact le_antisymm (Matrix.rank_le_card_height _) hh

/-- The local factor counts of any partition must sum to at least the row count.
No equality of the local factorization outside the named support is needed. -/
theorem partitionBound {T : Type*} [Fintype T] (B : T → Type*) [∀ t, Fintype (B t)]
    (h : Finset I → K) (ht : ∑ s : Finset I, h s * (-1 : K)^s.card = 1)
    (u : T → (I → A) → K) (v : T → (I → A → Bool) → K)
    (f : (t : T) → B t → (I → A) → K)
    (g : (t : T) → B t → (I → A → Bool) → K)
    (partition : ∀ a b, ∑ t, u t a * v t b = 1)
    (support : ∀ t a b, u t a * v t b ≠ 0 →
      ∑ i, f t i a * g t i b = liftMatrix h A a b) :
    Fintype.card A ^ Fintype.card I ≤ ∑ t, Fintype.card (B t) := by
  let L : Matrix (I → A) (Sigma B) K :=
    Matrix.of fun a s => u s.1 a * f s.1 s.2 a
  let R : Matrix (Sigma B) (I → A → Bool) K :=
    Matrix.of fun s b => v s.1 b * g s.1 s.2 b
  have he : L * R = liftMatrix h A := by
    ext a b
    rw [Matrix.mul_apply, Fintype.sum_sigma]
    calc
      _ = ∑ t, (u t a * v t b) * liftMatrix h A a b := by
        apply sum_congr rfl
        intro t _
        calc
          _ = (u t a * v t b) * ∑ i, f t i a * g t i b := by
            rw [mul_sum]
            apply sum_congr rfl
            intro i _
            exact mul_mul_mul_comm _ _ _ _
          _ = _ := by
            by_cases hv : u t a * v t b = 0
            · simp [hv]
            · rw [support t a b hv]
      _ = _ := by rw [← sum_mul, partition, one_mul]
  have hb := (Matrix.rank_mul_le_left L R).trans (Matrix.rank_le_card_width L)
  rw [he, fullRank h ht, Fintype.card_sigma] at hb
  exact hb

#print axioms IndexRank.extract
#print axioms IndexRank.fullRank
#print axioms IndexRank.partitionBound
end IndexRank
