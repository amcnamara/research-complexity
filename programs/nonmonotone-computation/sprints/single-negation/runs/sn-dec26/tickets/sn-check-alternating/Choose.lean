import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card

/- Choosing a family of row tests OR a family of column tests.
   Costs and the construction of the test relations are separate. -/
namespace AlternatingCheck
open Finset
open scoped Classical
variable {A B : Type} (R C : A → B → Prop)

noncomputable def leftMiss (Y : Finset B) (x : A) := Y.filter (fun y => ¬ R x y)
noncomputable def rightMiss (X : Finset A) (y : B) := X.filter (fun x => ¬ C x y)

theorem half (X : Finset A) (Y : Finset B) (xx : X.Nonempty) (yy : Y.Nonempty)
    (pair : ∀ x ∈ X, ∀ y ∈ Y, R x y ∨ C x y) :
    (∃ x ∈ X, 2 * (leftMiss R Y x).card ≤ Y.card) ∨
    (∃ y ∈ Y, 2 * (rightMiss C X y).card ≤ X.card) := by
  have total :
      (∑ x ∈ X, (leftMiss R Y x).card) + (∑ y ∈ Y, (rightMiss C X y).card)
        ≤ X.card * Y.card := by
    calc
      _ = (∑ x ∈ X, ∑ y ∈ Y, if ¬ R x y then 1 else 0) +
          (∑ y ∈ Y, ∑ x ∈ X, if ¬ C x y then 1 else 0) := by
            simp only [sum_boole, Nat.cast_id, leftMiss, rightMiss]
      _ = ∑ x ∈ X, ∑ y ∈ Y,
          ((if ¬ R x y then 1 else 0) + (if ¬ C x y then 1 else 0)) := by
            simp only [sum_add_distrib]
            rw [sum_comm (s := Y)]
      _ ≤ ∑ _x ∈ X, ∑ _y ∈ Y, 1 := by
            apply sum_le_sum
            intro x hx
            apply sum_le_sum
            intro y hy
            rcases pair x hx y hy with r | c
            · simp only [not_true_eq_false, r, if_false, zero_add]
              split <;> omega
            · simp only [not_true_eq_false, c, if_false, add_zero]
              split <;> omega
      _ = _ := by simp
  by_contra! h
  have l := sum_lt_sum_of_nonempty xx h.1
  have r := sum_lt_sum_of_nonempty yy h.2
  rw [sum_const, nsmul_eq_mul, Nat.cast_id, ← mul_sum] at l
  rw [sum_const, nsmul_eq_mul, Nat.cast_id, ← mul_sum, Nat.mul_comm Y.card X.card] at r
  omega

-- Only one direction of tests is needed in the circuit at the end.
def choice (X : Finset A) (Y : Finset B) (p : ℕ) : Prop :=
    (∃ S ⊆ X, S.card ≤ p ∧ ∀ y ∈ Y, ∃ x ∈ S, R x y) ∨
    (∃ T ⊆ Y, T.card ≤ p ∧ ∀ x ∈ X, ∃ y ∈ T, C x y)

theorem select (p : ℕ) (X : Finset A) (Y : Finset B)
    (pair : ∀ x ∈ X, ∀ y ∈ Y, R x y ∨ C x y)
    (bound : X.card * Y.card < 2^p) : choice R C X Y p := by
  induction p generalizing X Y with
  | zero =>
    have empty : X.card * Y.card = 0 := by simpa using bound
    rcases Nat.mul_eq_zero.mp empty with hx | hy
    · exact Or.inr ⟨∅, empty_subset _, by simp, by simp [card_eq_zero.mp hx]⟩
    · exact Or.inl ⟨∅, empty_subset _, by simp, by simp [card_eq_zero.mp hy]⟩
  | succ p ih =>
    rcases X.eq_empty_or_nonempty with ex | xx
    · exact Or.inr ⟨∅, empty_subset _, by simp, by simp [ex]⟩
    rcases Y.eq_empty_or_nonempty with ey | yy
    · exact Or.inl ⟨∅, empty_subset _, by simp, by simp [ey]⟩
    rw [Nat.pow_succ] at bound
    rcases half R C X Y xx yy pair with ⟨x,hx,small⟩ | ⟨y,hy,small⟩
    · have sub : leftMiss R Y x ⊆ Y := filter_subset _ _
      have drop := Nat.mul_le_mul_left X.card small
      rw [← Nat.mul_assoc, Nat.mul_comm X.card 2, Nat.mul_assoc] at drop
      have lt : X.card * (leftMiss R Y x).card < 2^p := by omega
      rcases ih X (leftMiss R Y x) (fun a ha b hb => pair a ha b (sub hb)) lt with
        ⟨S,hs,budget,covers⟩ | ⟨T,ht,budget,covers⟩
      · left
        refine ⟨insert x S, insert_subset hx hs, (card_insert_le _ _).trans
          (Nat.succ_le_succ budget), ?_⟩
        intro b hb
        by_cases good : R x b
        · exact ⟨x, mem_insert_self _ _, good⟩
        obtain ⟨a,ha,rel⟩ := covers b (mem_filter.mpr ⟨hb,good⟩)
        exact ⟨a,mem_insert_of_mem ha,rel⟩
      · exact Or.inr ⟨T, Subset.trans ht sub, Nat.le_succ_of_le budget, covers⟩
    · have sub : rightMiss C X y ⊆ X := filter_subset _ _
      have drop := Nat.mul_le_mul_right Y.card small
      rw [Nat.mul_assoc] at drop
      have lt : (rightMiss C X y).card * Y.card < 2^p := by omega
      rcases ih (rightMiss C X y) Y (fun a ha b hb => pair a (sub ha) b hb) lt with
        ⟨S,hs,budget,covers⟩ | ⟨T,ht,budget,covers⟩
      · exact Or.inl ⟨S, Subset.trans hs sub, Nat.le_succ_of_le budget, covers⟩
      · right
        refine ⟨insert y T, insert_subset hy ht, (card_insert_le _ _).trans
          (Nat.succ_le_succ budget), ?_⟩
        intro a ha
        by_cases good : C a y
        · exact ⟨y, mem_insert_self _ _, good⟩
        obtain ⟨b,hb,rel⟩ := covers a (mem_filter.mpr ⟨ha,good⟩)
        exact ⟨b,mem_insert_of_mem hb,rel⟩

theorem cube (n : ℕ) (X : Finset A) (Y : Finset B)
    (sx : X.card ≤ 2^n) (sy : Y.card ≤ 2^n)
    (pair : ∀ x ∈ X, ∀ y ∈ Y, R x y ∨ C x y) :
    choice R C X Y (2*n+1) := by
  apply select _ _ _ _ _ pair
  have h := Nat.mul_le_mul sx sy
  rw [Nat.pow_succ, two_mul n, Nat.pow_add]
  have pos : 0 < 2^n * 2^n := Nat.mul_pos (Nat.pow_pos (by decide)) (Nat.pow_pos (by decide))
  omega

#print axioms half
#print axioms select
#print axioms cube
end AlternatingCheck
