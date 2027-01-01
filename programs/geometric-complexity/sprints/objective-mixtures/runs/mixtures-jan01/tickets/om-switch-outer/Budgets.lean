import Cover
import Mathlib.Data.Fintype.Powerset

/-! Aggregate (5) on each optional word. A representing law is needed
    only at exposure. It can have arbitrary weights on its support. -/
namespace SwitchCover

open Finset
open scoped Classical

variable {k : ℕ}

noncomputable def pairs (j : ℕ) : ℝ := (j : ℝ) * (j - 1) / 2
noncomputable def loss (j : ℕ) : ℝ := 1 - (j : ℝ) + pairs j

theorem pairs_nn (j : ℕ) : 0 ≤ pairs j := by
  cases j with
  | zero => simp [pairs]
  | succ j =>
    simp only [pairs, Nat.cast_add, Nat.cast_one, Nat.cast_succ, add_sub_cancel_right]
    exact div_nonneg (mul_nonneg (add_nonneg (Nat.cast_nonneg _) zero_le_one) (Nat.cast_nonneg _)) (by norm_num)

theorem loss_nn (j : ℕ) : 0 ≤ loss j := by
  rcases j with _ | _ | j
  · norm_num [loss, pairs]
  · norm_num [loss, pairs]
  · simp only [loss, pairs, Nat.cast_succ]
    nlinarith [Nat.cast_nonneg (α := ℝ) j]

/-- Singleton and unordered pair inequalities summed over each W.
    The domain for λ is zero-padded to the full set of subsets. -/
def Budget (s : ℕ) (D : Labels k) (c : ℝ) (d p : Labels k → ℝ) : Prop :=
  ∃ l : Labels k → ℝ, (∀ S, 0 ≤ l S) ∧ (∀ S, l S ≠ 0 → S ⊆ D ∧ S.card ≤ s) ∧
    (∑ S, l S) ≤ c ∧
    (∀ W ⊆ D, d W ≤ ∑ S, l S * ((W ∩ S).card : ℝ)) ∧
    (∀ W ⊆ D, (∑ S, l S * pairs (W ∩ S).card) ≤ p W)

theorem Budget.nonneg {s : ℕ} {D : Labels k} {c : ℝ} {d p : Labels k → ℝ}
    (h : Budget s D c d p) (W : Labels k) (hw : W ⊆ D) :
    0 ≤ c - d W + p W := by
  obtain ⟨l,hl,_,m,a,b⟩ := h
  have ok : 0 ≤ ∑ S, l S * loss (W ∩ S).card :=
    sum_nonneg fun S _ => mul_nonneg (hl S) (loss_nn _)
  simp only [loss, mul_add, mul_sub, mul_one, sum_add_distrib, sum_sub_distrib] at ok
  linarith [a W hw, b W hw]

variable (F : Finset (Labels k)) (w : Labels k → ℝ) (U D : Labels k)

noncomputable def bin (S : Labels k) : ℝ :=
  ∑ A ∈ F, if Disjoint U A ∧ S = D ∩ A then w A else 0

theorem regroup (f : Labels k → ℝ) :
    ∑ S, bin F w U D S * f S =
      ∑ A ∈ F, if Disjoint U A then w A * f (D ∩ A) else 0 := by
  simp only [bin, sum_mul]
  rw [sum_comm]
  apply sum_congr rfl
  intro A _
  by_cases h : Disjoint U A <;> simp [h, ite_mul]

noncomputable def baseLoss : ℝ :=
  ∑ A ∈ F, w A * loss (U ∩ A).card

noncomputable def demand (W : Labels k) : ℝ :=
  ∑ A ∈ F, w A * (((W ∩ A).card : ℝ) * (1 - (U ∩ A).card))

noncomputable def available (W : Labels k) : ℝ :=
  ∑ A ∈ F, w A * pairs (W ∩ A).card

theorem fits (s : ℕ) (pos : ∀ A ∈ F, 0 ≤ w A)
    (h : ∀ A ∈ F, Disjoint U A → (D ∩ A).card ≤ s) :
    Budget s D (baseLoss F w U) (demand F w U) (available F w) := by
  refine ⟨bin F w U D, ?_, ?_, ?_, ?_, ?_⟩
  · intro S
    apply sum_nonneg
    intro A ha
    split
    · exact pos A ha
    · exact le_rfl
  · intro S nz
    by_contra contra
    apply nz
    apply sum_eq_zero
    intro A ha
    split
    · rename_i hs
      exact False.elim (contra (hs.2.symm ▸ And.intro inter_subset_left (h A ha hs.1)))
    · rfl
  · have g := regroup F w U D (fun _ => 1)
    simp only [mul_one] at g
    rw [g]
    apply sum_le_sum
    intro A ha
    split
    · rename_i hd
      rw [disjoint_iff_inter_eq_empty.mp hd]
      simp [loss, pairs]
    · exact mul_nonneg (pos A ha) (loss_nn _)
  · intro W hw
    rw [regroup F w U D (fun S => ((W ∩ S).card : ℝ))]
    apply sum_le_sum
    intro A ha
    rw [← inter_assoc, inter_eq_left.mpr hw, ← mul_ite_zero]
    apply mul_le_mul_of_nonneg_left _ (pos A ha)
    simpa only [card_eq_zero, disjoint_iff_inter_eq_empty] using
      SwitchCone.demand (U ∩ A).card (W ∩ A).card
  · intro W hw
    rw [regroup F w U D (fun S => pairs (W ∩ S).card)]
    apply sum_le_sum
    intro A ha
    rw [← inter_assoc, inter_eq_left.mpr hw]
    split
    · exact le_rfl
    · exact mul_nonneg (pos A ha) (pairs_nn _)

/-- A single law suffices for a given prefix. The hypothesis says that
    a budget at the admissible scaled row witnesses leaf acceptance. -/
theorem atExposure {s : ℕ} (leaf : Test k) (pos : ∀ A ∈ F, 0 ≤ w A)
    (adm : ∀ V E, Disjoint V E →
      Budget s E (baseLoss F w V) (demand F w V) (available F w) → leaf V E)
    (overlap : ∀ V E, ¬ Disjoint V E → leaf V E)
    (hs : s+1 ≤ k) (n : ℕ) (size : F.card*(k-(s+1))^n < k^n) :
    test leaf n ∅ univ := by
  apply root _ hs n size
  intro V E h
  by_cases hd : Disjoint V E
  · exact adm V E hd (fits F w V E s pos h)
  · exact overlap V E hd

variable {J : Type*} [Fintype J]

noncomputable def read (a y : J → ℝ) : ℝ := ∑ i, a i * y i

/-- The coordinatewise error in (4) gives the strict aggregate gap
    after multiplication by an integer word vector, regarded here as real. -/
theorem perturb (a y v : J → ℝ) (old : ℕ → J → ℝ)
    (i : ℕ) (t : ℕ → ℝ) (e : ℝ)
    (eps : ∀ j, |y j - v j - ∑ m ∈ range i, t m * old m j| ≤ e)
    (bound : (∑ j, |a j|) * e < 1)
    (vanish : ∀ m < i, read a (old m) = 0) : read a y - read a v < 1 := by
  have z : ∑ j, a j * (∑ m ∈ range i, t m * old m j) = 0 := by
    simp only [mul_sum]
    rw [sum_comm]
    apply sum_eq_zero
    intro m hm
    simp_rw [mul_left_comm (a _) (t m)]
    rw [← mul_sum]
    exact mul_eq_zero_of_right _ (vanish m (mem_range.mp hm))
  have le : (∑ j, a j * (y j - v j - ∑ m ∈ range i, t m * old m j)) ≤
      (∑ j, |a j|) * e := by
    rw [sum_mul]
    apply sum_le_sum
    intro j _
    refine le_trans (le_abs_self _) ?_
    rw [abs_mul]
    exact mul_le_mul_of_nonneg_left (eps j) (abs_nonneg _)
  simp only [mul_sub, sum_sub_distrib, z, sub_zero] at le
  exact lt_of_le_of_lt le bound

/-- At contact, link each accepting terminal family to the projected
    budget and to the coordinatewise admissible array for this prefix.
    The interface supplies the exact word expansion and the digit readings. -/
theorem atContact {h s : ℕ} (n : ℕ) (leaf : ℕ → Test k)
    (q a : ℕ → ℝ) (b : ℕ → Labels k → ℤ) (z : ℕ → Labels k → ℝ)
    (v : ℕ → J → ℝ) (x : Labels k → J → ℝ) (eps scale : ℝ)
    (sc : 0 ≤ scale)
    (norm : ∀ W, (∑ j, |x W j|) * eps < 1)
    (digits : ∀ i < h, ∀ W, read (x W) (v i) = (b i W : ℝ))
    (hq : ∀ i < h, 0 < q i) (ha : ∀ i < h, 0 < a i)
    (step : ∀ W i, i < h → z (i+1) W = q i*z i W - a i*b i W)
    (small : ∀ W i, i < h → -a i < z (i+1) W)
    (stop : ∀ W, z h W = 0)
    (active : ∀ i < h, test (leaf i) n ∅ univ)
    (witness : ∀ i < h, ∀ V E, Disjoint V E → leaf i V E →
      ∃ (y : J → ℝ) (t : ℕ → ℝ) (c : ℝ) (d p : Labels k → ℝ),
        (∀ j, |y j - v i j - ∑ m ∈ range i, t m * v m j| ≤ eps) ∧
        Budget s E c d p ∧
        (∀ W ⊆ E, read (x (V ∪ W)) y = scale * (c - d W + p W))) :
    ∀ W, 0 ≤ z 0 W := by
  apply terminal n leaf q a b z hq ha step small stop active
  intro i hi V E hd hleaf W hw zero
  obtain ⟨y,t,c,d,p,admissible,budget,expansion⟩ := witness i hi V E hd hleaf
  have vanish : ∀ m < i, read (x (V ∪ W)) (v m) = 0 := by
    intro m hm
    rw [digits m (lt_trans hm hi), zero m hm, Int.cast_zero]
  have err := perturb _ y (v i) v i t eps admissible (norm (V ∪ W)) vanish
  refine ⟨read (x (V ∪ W)) y, _, ?_, ?_, err⟩
  · rw [digits i hi]
    ring
  · rw [expansion W hw]
    exact mul_nonneg sc (budget.nonneg W hw)

#print axioms pairs_nn
#print axioms loss_nn
#print axioms Budget.nonneg
#print axioms regroup
#print axioms fits
#print axioms atExposure
#print axioms perturb
#print axioms atContact

end SwitchCover
