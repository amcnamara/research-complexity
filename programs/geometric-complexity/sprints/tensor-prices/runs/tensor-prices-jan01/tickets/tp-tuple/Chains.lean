import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Finset.Max
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Counts in chains.md. A node of height s+1 records its interval by
a finite type F with an injection into the lists of at most b atoms
(pad using the extra symbol). The v children have separate subtrees. -/
namespace PriceChains
open Finset
open scoped Classical
noncomputable section

inductive Branch (b : ℕ) : ℕ → ℕ → Prop
  | tip : Branch b 0 1
  | split {s v : ℕ} (hv : 0 < v) (F : Type) [Fintype F]
      (size : 2^(s+1) ≤ Fintype.card F) (code : F → Fin b → Fin (v+1))
      (separate : Function.Injective code) (g : Fin v → ℕ)
      (cont : ∀ i, Branch b s (g i)) : Branch b (s+1) (∑ i, g i)

def triangle : ℕ → ℕ
  | 0 => 0
  | s+1 => triangle s + (s+1)

variable {b s G N p : ℕ}

theorem grow (h : Branch b s G) : 2^(triangle s) ≤ (2^s * G)^b := by
  induction h with
  | tip => simp [triangle]
  | @split s v hv F inst size code sep g _ ih =>
    have bound : 2^(s+1) ≤ (2*v)^b := by
      have count := size.trans (Fintype.card_le_of_injective code sep)
      simp only [Fintype.card_fun, Fintype.card_fin] at count
      exact count.trans (Nat.pow_le_pow_left (by omega) _)
    obtain ⟨i, _, low⟩ := exists_min_image univ g ⟨⟨0, hv⟩, mem_univ _⟩
    have sum : v * g i ≤ ∑ j, g j := by
      convert (sum_le_sum low : ∑ _ : Fin v, g i ≤ ∑ j, g j) using 1
      simp
    rw [triangle, pow_add]
    refine (Nat.mul_le_mul (ih i) bound).trans ?_
    rw [← mul_pow, pow_succ]
    apply Nat.pow_le_pow_left
    calc
      _ = 2^s * 2 * (v * g i) := by ring
      _ ≤ _ := Nat.mul_le_mul_left _ sum

/-- Equal sizes of two initial segments give the same segment. -/
lemma initial {a b : Finset (Fin N)}
    (ma : ∀ i k, i ≤ k → k ∈ a → i ∈ a) (mb : ∀ i k, i ≤ k → k ∈ b → i ∈ b)
    (eq : a.card = b.card) : a = b := by
  by_cases h : a ⊆ b
  · exact eq_of_subset_of_card_le h eq.ge
  · obtain ⟨k, ha, hb⟩ := not_subset.mp h
    refine (eq_of_subset_of_card_le (s := b) (t := a) ?_ eq.le).symm
    intro i hi
    rcases le_total i k with h'|h'
    · exact ma _ _ h' ha
    · exact (hb (mb _ _ h' hi)).elim

/-- A flag is determined by its tightness profile in the extension. -/
theorem squeeze {T : Type} [Fintype T] (A : T → Fin p → Finset (Fin N))
    (mono : ∀ x j i k, i ≤ k → k ∈ A x j → i ∈ A x j)
    (sep : Function.Injective A) : Fintype.card T ≤ (N+1)^p := by
  let len : T → Fin p → Fin (N+1) :=
    fun x j => ⟨(A x j).card, Nat.lt_succ_of_le (by simpa using card_le_univ (A x j))⟩
  have inj : Function.Injective len := by
    intro x y h
    apply sep
    funext j
    exact initial (mono x j) (mono y j) (congrArg Fin.val (congrFun h j))
  simpa [Fintype.card_fun] using Fintype.card_le_of_injective len inj

theorem flag_bound {T : Type} [Fintype T] (tree : Branch b N (Fintype.card T))
    (A : T → Fin p → Finset (Fin N))
    (mono : ∀ x j i k, i ≤ k → k ∈ A x j → i ∈ A x j)
    (sep : Function.Injective A) :
    2^(triangle N) ≤ (2^N * (N+1)^p)^b :=
  (grow tree).trans (Nat.pow_le_pow_left (Nat.mul_le_mul_left _ (squeeze A mono sep)) _)

/-- Form the actual row mixture for any desired nonzero nonnegative row.
Affinity of the chosen columns in the common region is the geometric input. -/
theorem menu {J : Type} [Fintype J] (M : J → J → ℝ)
    (off : ∀ i j, i ≠ j → M i j = 0) (diag : ∀ i, 0 < M i i)
    (z : J → ℝ) (hz : ∀ i, 0 ≤ z i) (nz : ∃ i, 0 < z i) :
    ∃ (c : ℝ) (w : J → ℝ), 0 < c ∧ (∀ i, 0 ≤ w i) ∧ (∑ i, w i) = 1 ∧
      ∀ j, ∑ i, w i * M i j = z j / c := by
  let r i := z i / M i i
  let c := ∑ i, r i
  have hr i : 0 ≤ r i := div_nonneg (hz i) (diag i).le
  have hc : 0 < c := by
    obtain ⟨k, hk⟩ := nz
    exact sum_pos' (fun i _ => hr i) ⟨k, mem_univ _, div_pos hk (diag k)⟩
  refine ⟨c, fun i => r i / c, hc, fun i => div_nonneg (hr i) hc.le, ?_, ?_⟩
  · simp only [div_eq_mul_inv, ← sum_mul]
    exact mul_inv_cancel₀ hc.ne'
  · intro j
    rw [sum_eq_single j]
    · dsimp [r]
      field_simp [(diag j).ne', hc.ne']
      exact mul_assoc _ _ _
    · intro i _ h
      rw [off i j h, mul_zero]
    · simp

#print axioms flag_bound
#print axioms menu
end
end PriceChains
