import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith

/-!
Vector change records. The zeroth record in a group is its initial
increment. A later record is zero precisely at a repeated increment.
-/
namespace CarryRows
open Finset
open scoped Classical
noncomputable section

variable {V : Type} [AddCommGroup V]
def jump (z : ℕ → V) (k : ℕ) := if k = 0 then z 0 else z k - z (k-1)

theorem initialSum (z : ℕ → V) (q : ℕ) :
    ∑ k ∈ range (q+1), jump z k = z q := by
  induction q with
  | zero => simp [jump]
  | succ q ih =>
    rw [sum_range_succ,ih]
    simp [jump,add_sub_cancel]

theorem repeatIff (z : ℕ → V) (k : ℕ) :
    jump z (k+1) = 0 ↔ z (k+1) = z k := by simp [jump,sub_eq_zero]

def part (z : ℕ → V) (q k : ℕ) := if (q-k)%2 = 1 then jump z k else 0

theorem alternating (two : ∀ x : V, x+x = 0) (z : ℕ → V) (q : ℕ) :
    ∑ k ∈ range q, z k = ∑ k ∈ range q, part z q k := by
  induction q with
  | zero => simp
  | succ q ih =>
    let old := ∑ k ∈ range q, part z q k
    have step : old + ∑ k ∈ range (q+1), part z (q+1) k = z q := by
      rw [← initialSum z q,sum_range_succ,sum_range_succ (jump z),← add_assoc]
      congr 1
      · unfold old
        rw [← sum_add_distrib]
        apply sum_congr rfl
        intro k hk
        have := mem_range.mp hk
        unfold part
        split_ifs <;> first | omega | simp
      · simp [part]
    rw [sum_range_succ,ih]
    change old + z q = _
    rw [← step,← add_assoc,two,zero_add]

def occ (D k : ℕ) := (2*k+1)*D
def count (D i : ℕ) := (i/D+1)/2
def gray (D i : ℕ) := (i/D%2 + i/D/2%2)%2

theorem phase {D : ℕ} (hD : 0 < D) (i k : ℕ) :
    (count D i-k)%2 = 1 ↔ occ D k ≤ i ∧ (gray D i + k%2)%2 = 1 := by
  have eq : gray D i = count D i % 2 := by
    unfold gray count
    generalize i/D = j
    have lo : j%4 < 4 := Nat.mod_lt _ (by decide)
    omega
  have eq' : occ D k ≤ i ↔ k < count D i := by
    unfold occ count
    rw [← Nat.le_div_iff_mul_le hD]
    omega
  rw [eq,eq']
  generalize count D i = q
  by_cases h : k < q
  · have h' := Nat.sub_add_cancel h.le
    have modEq := Nat.add_mod (q-k) k 2
    rw [h'] at modEq
    omega
  · have e : q-k = 0 := Nat.sub_eq_zero_of_le (le_of_not_gt h)
    simp [e,h]

theorem rowTerms (two : ∀ x : V, x+x = 0) (z : ℕ → V)
    {D : ℕ} (hD : 0 < D) {i M : ℕ} (hi : i ≤ M) :
    ∑ k ∈ range (count D i), z k =
      ∑ k ∈ range (count D M), if occ D k ≤ i ∧ (gray D i + k%2)%2 = 1 then jump z k else 0 := by
  rw [alternating two]
  have sub : range (count D i) ⊆ range (count D M) := by
    apply range_mono
    exact Nat.div_le_div_right (Nat.add_le_add_right (Nat.div_le_div_right hi) _)
  have extend : ∑ k ∈ range (count D i), part z (count D i) k =
      ∑ k ∈ range (count D M), part z (count D i) k := by
    apply sum_subset sub
    intro k _ hk
    simp only [mem_range,not_lt] at hk
    simp [part,Nat.sub_eq_zero_of_le hk]
  rw [extend]
  apply sum_congr rfl
  intro k _
  simp only [part,phase hD]

end
end CarryRows
#print axioms CarryRows.initialSum
#print axioms CarryRows.repeatIff
#print axioms CarryRows.alternating
#print axioms CarryRows.phase
#print axioms CarryRows.rowTerms
