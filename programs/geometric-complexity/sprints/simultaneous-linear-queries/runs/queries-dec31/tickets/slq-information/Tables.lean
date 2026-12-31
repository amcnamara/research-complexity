import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Group.Subgroup.Basic
import Mathlib.Algebra.Module.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Matrix.Notation
import Mathlib.Tactic.Abel

/- One block of digit queries. V can itself be a group of linear forms.
   Read one V-valued entry at each leaf, with the same addresses for
   every output coordinate and digit. -/
namespace DigitTables

variable {I S H V : Type} [Fintype I] [Fintype H] [AddCommGroup V]

abbrev Block (I H V : Type) := I → I → H → V

def mul (x : Block I H V) (y : Block I H ℤ) (i j : I) : V :=
  ∑ k, ∑ h, y k j h • x i k h

def Bounded (y : Block I H ℤ) (b : ℤ) : Prop :=
  ∀ i j h, -b ≤ y i j h ∧ y i j h ≤ b

def Scheme (I S H V : Type) [Fintype I] [Fintype H] [AddCommGroup V] (d : ℤ) : Prop :=
  ∀ x : Block I H V, ∃ table : S → (H → ℤ) → V,
    ∀ (y : Block I H ℤ) (b : ℤ), 0 ≤ b → Bounded y b →
      ∃ a : S → H → ℤ, (∀ s h, -(d*b) ≤ a s h ∧ a s h ≤ d*b) ∧
        ∀ P : AddSubgroup V, (∀ s, table s (a s) ∈ P) →
          ∀ i j, mul x y i j ∈ P

theorem leaf : Scheme Unit Unit H V 1 := by
  intro x
  refine ⟨fun _ a => ∑ h, a h • x () () h, ?_⟩
  intro y b _ hy
  refine ⟨fun _ => y () (), fun _ h => by simpa using hy () () h, ?_⟩
  intro P hp i j
  cases i
  cases j
  simpa [mul] using hp ()

def quad {A : Type} (x : Block (Bool × I) H A) (p q : Bool) : Block I H A :=
  fun i j => x (p,i) (q,j)

def left (x : Block (Bool × I) H V) : Fin 7 → Block I H V :=
  let A := quad x false false
  let B := quad x false true
  let C := quad x true false
  let D := quad x true true
  ![A+D, C+D, A, D, A+B, C-A, B-D]

def right (y : Block (Bool × I) H ℤ) : Fin 7 → Block I H ℤ :=
  let E := quad y false false
  let F := quad y false true
  let G := quad y true false
  let J := quad y true true
  ![E+J, E, F-J, G-E, J, E+F, G+J]

omit [Fintype I] [Fintype H] in
theorem grow (y : Block (Bool × I) H ℤ) {b : ℤ}
    (hy : Bounded y b) (r : Fin 7) : Bounded (right y r) (2*b) := by
  intro i j h
  have e := hy (false,i) (false,j) h
  have f := hy (false,i) (true,j) h
  have g := hy (true,i) (false,j) h
  have t := hy (true,i) (true,j) h
  match r with
  | 0 | 1 | 2 | 3 | 4 | 5 | 6 =>
    simp [right, quad]; omega

set_option maxHeartbeats 1000000 in
theorem combine (x : Block (Bool × I) H V) (y : Block (Bool × I) H ℤ)
    (P : AddSubgroup V) (hm : ∀ r i j, mul (left x r) (right y r) i j ∈ P)
    (i j : Bool × I) : mul x y i j ∈ P := by
  rcases i with ⟨p,i⟩
  rcases j with ⟨q,j⟩
  have step := fun r => hm r i j
  cases p <;> cases q
  · convert P.add_mem (P.sub_mem (P.add_mem (step 0) (step 3)) (step 4)) (step 6) using 1
    simp [mul, Fintype.sum_prod_type, Fintype.sum_bool, left, right, quad,
      add_smul, sub_smul, smul_add, smul_sub, Finset.sum_add_distrib, Finset.sum_sub_distrib]
    abel
  · convert P.add_mem (step 2) (step 4) using 1
    simp [mul, Fintype.sum_prod_type, Fintype.sum_bool, left, right, quad,
      add_smul, sub_smul, smul_add, smul_sub, Finset.sum_add_distrib, Finset.sum_sub_distrib]
    abel
  · convert P.add_mem (step 1) (step 3) using 1
    simp [mul, Fintype.sum_prod_type, Fintype.sum_bool, left, right, quad,
      add_smul, sub_smul, smul_add, smul_sub, Finset.sum_add_distrib, Finset.sum_sub_distrib]
    abel
  · convert P.add_mem (P.add_mem (P.sub_mem (step 0) (step 1)) (step 2)) (step 5) using 1
    simp [mul, Fintype.sum_prod_type, Fintype.sum_bool, left, right, quad,
      add_smul, sub_smul, smul_add, smul_sub, Finset.sum_add_distrib, Finset.sum_sub_distrib]
    abel

theorem branch {d : ℤ} (ih : Scheme I S H V d) :
    Scheme (Bool × I) (Fin 7 × S) H V (d*2) := by
  intro x
  choose table ht using fun r => ih (left x r)
  refine ⟨fun s => table s.1 s.2, ?_⟩
  intro y b hb hy
  choose addr ha using fun r => ht r (right y r) (2*b) (by omega) (grow y hy r)
  refine ⟨fun s => addr s.1 s.2, ?_, ?_⟩
  · intro s h
    rw [mul_assoc]
    exact (ha s.1).1 s.2 h
  · intro P hp
    exact combine x y P (fun r => (ha r).2 P (fun s => hp (r,s)))

theorem many (H V : Type) [Fintype H] [AddCommGroup V] (m : ℕ) :
    ∃ (I S : Type) (_ : Fintype I) (_ : Fintype S),
      Fintype.card I = 2^m ∧ Fintype.card S = 7^m ∧ Scheme I S H V (2^m) := by
  induction m with
  | zero => exact ⟨Unit, Unit, inferInstance, inferInstance, by simp, by simp, by simpa using
      (leaf : Scheme Unit Unit H V 1)⟩
  | succ m ih =>
    obtain ⟨I,S,fI,fS,hi,hs,sch⟩ := ih
    refine ⟨Bool × I, Fin 7 × S, inferInstance, inferInstance, ?_, ?_, ?_⟩
    · simp [hi, pow_succ, Nat.mul_comm]
    · simp [hs, pow_succ, Nat.mul_comm]
    · rw [pow_succ]
      exact branch sch

#print axioms grow
#print axioms combine
#print axioms many
end DigitTables
