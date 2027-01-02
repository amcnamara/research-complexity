import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Select a block against all linear readings, even when ratios are unbounded.
The widths need only be attained support functions of symmetric sets.
An averaging deletion and strict diagonal dominance replace random sampling. -/
namespace DimensionCheck
noncomputable section
open Finset
variable {I E : Type} [DecidableEq I]
variable [AddCommGroup E] [Module ℝ E]

def mass (A : I → I → ℝ) (s : Finset I) : ℝ := ∑ i ∈ s, ∑ j ∈ s, A i j

theorem delete (A : I → I → ℝ) (diag : ∀ i, A i i = 0) (s : Finset I) :
    ∑ i ∈ s, mass A (s.erase i) = ((s.card : ℝ) - 2) * mass A s := by
  have step (i : I) (hi : i ∈ s) :
      mass A (s.erase i) = mass A s - (∑ j ∈ s, A i j) - ∑ j ∈ s, A j i := by
    unfold mass
    rw [sum_erase_eq_sub hi]
    simp_rw [sum_erase_eq_sub hi, sum_sub_distrib, diag]
    ring
  rw [sum_congr rfl step, sum_sub_distrib, sum_sub_distrib, sum_const, nsmul_eq_mul,
    sum_comm (f := fun i j => A j i)]
  unfold mass
  ring

theorem thin (A : I → I → ℝ) (diag : ∀ i, A i i = 0)
    (p : ℕ) (hp : 2 ≤ p) (s : Finset I) (hs : p ≤ s.card)
    (h : 2 * p * mass A s < (s.card : ℝ) * (s.card - 1)) :
    ∃ u : Finset I, u.card = p ∧ mass A u < p / (2 : ℝ) := by
  induction s using Finset.strongInductionOn with
  | _ s ih =>
    rcases eq_or_lt_of_le hs with eq | lt
    · refine ⟨s, eq.symm, ?_⟩
      rw [← eq] at h
      have pos : (0:ℝ) < p := by exact_mod_cast (by omega : 0 < p)
      apply lt_of_mul_lt_mul_left _ (show (0:ℝ) ≤ 2 * p by positivity)
      nlinarith
    · have big : (2:ℝ) < s.card := by exact_mod_cast (by omega : 2 < s.card)
      have avg : ∑ i ∈ s, 2 * (p:ℝ) * mass A (s.erase i) <
          ∑ _i ∈ s, ((s.card:ℝ) - 1) * (s.card - 2) := by
        rw [← mul_sum, delete A diag, sum_const, nsmul_eq_mul]
        linarith [mul_lt_mul_of_pos_left h (sub_pos.mpr big)]
      obtain ⟨i, hi, m⟩ := exists_lt_of_sum_lt avg
      refine ih (s.erase i) (erase_ssubset hi) (by rw [card_erase_of_mem hi]; omega) ?_
      rw [card_erase_of_mem hi, Nat.cast_sub (by omega), Nat.cast_one]
      linarith

/-- A small principal sum gives many rows of off-diagonal sum below one. -/
theorem many {A : I → I → ℝ} (nn : ∀ i j, 0 ≤ A i j) (a : ℕ) (u : Finset I)
    (size : u.card = 2*a) (h : mass A u < (a : ℝ)) :
    ∃ v : Finset I, a < v.card ∧ ∀ i ∈ v, ∑ j ∈ v, A i j < 1 := by
  let v := u.filter fun i => ∑ j ∈ u, A i j < 1
  have sub : v ⊆ u := filter_subset _ _
  have low : ((u \ v).card : ℝ) < a := by
    refine lt_of_le_of_lt ?_ h
    calc
      _ = ∑ _i ∈ u \ v, (1:ℝ) := by simp
      _ ≤ ∑ i ∈ u \ v, ∑ j ∈ u, A i j := by
        apply sum_le_sum
        intro i hi
        obtain ⟨iu, iv⟩ := mem_sdiff.mp hi
        exact le_of_not_gt (fun hbad => iv (mem_filter.mpr ⟨iu, hbad⟩))
      _ ≤ _ := sum_le_sum_of_subset_of_nonneg sdiff_subset
        (fun i _ _ => sum_nonneg fun j _ => nn i j)
  have card : (u \ v).card < a := by exact_mod_cast low
  have rem := card_sdiff_add_card_eq_card sub
  refine ⟨v, by omega, fun i hi => ?_⟩
  exact (sum_le_sum_of_subset_of_nonneg sub (fun j _ _ => nn i j)).trans_lt
    (mem_filter.mp hi).2


/-- Each chosen vector beats all other columns together under its own reading. -/
theorem independent [Fintype I] (f : I → E →ₗ[ℝ] ℝ) (v : I → E)
    (dom : ∀ i, ∑ j ∈ univ.erase i, |f i (v j)| < f i (v i)) :
    LinearIndependent ℝ v := by
  rw [Fintype.linearIndependent_iff]
  intro g eq i
  by_contra bad
  obtain ⟨k, hk, biggest⟩ := exists_max_image univ (fun j => |g j|) ⟨i, mem_univ _⟩
  have pos := (abs_pos.mpr bad).trans_le (biggest i (mem_univ _))
  have sumzero : ∑ j, g j * f k (v j) = 0 := by
    simpa only [map_sum, map_smul, smul_eq_mul, map_zero] using congrArg (f k) eq
  have e : ∑ j ∈ univ.erase k, g j * f k (v j) = -(g k * f k (v k)) := by
    rw [sum_erase_eq_sub hk, sumzero, zero_sub]
  have small : |g k * f k (v k)| < |g k| * f k (v k) := by
    calc
      _ = |∑ j ∈ univ.erase k, g j * f k (v j)| := by rw [e, abs_neg]
      _ ≤ ∑ j ∈ univ.erase k, |g j * f k (v j)| := abs_sum_le_sum_abs _ _
      _ ≤ ∑ j ∈ univ.erase k, |g k| * |f k (v j)| := by
        refine sum_le_sum fun j hj => ?_
        rw [abs_mul]
        exact mul_le_mul_of_nonneg_right (biggest j (mem_univ _)) (abs_nonneg _)
      _ < _ := by rw [← mul_sum]; exact mul_lt_mul_of_pos_left (dom k) pos
  rw [abs_mul] at small
  exact (not_lt_of_ge (mul_le_mul_of_nonneg_left (le_abs_self _) pos.le)) small

/-- Ratios above one are charged just one. Any surviving row then has none. -/
theorem uncap {A : I → I → ℝ} (f : I → E →ₗ[ℝ] ℝ) (v : I → E)
    (pos : ∀ i, 0 < f i (v i)) (nn : ∀ i j, 0 ≤ A i j)
    (bound : ∀ i j, i ≠ j → min (f i (v i)) |f i (v j)| ≤ A i j * f i (v i))
    (s : Finset I) (low : ∀ i ∈ s, ∑ j ∈ s, A i j < 1) :
    LinearIndependent ℝ (fun i : s => v i.val) := by
  apply independent (fun i : s => f i.val)
  intro i
  have h : ∑ j : s, A i.val j.val < 1 := by rw [sum_coe_sort]; exact low _ i.property
  have strict : (∑ j : s, A i.val j.val) * f i.val (v i.val) < f i.val (v i.val) :=
    mul_lt_of_lt_one_left (pos _) h
  refine lt_of_le_of_lt ?_ strict
  rw [sum_mul]
  apply le_trans _ (sum_le_sum_of_subset_of_nonneg (erase_subset i univ)
    (f := fun j : s => A i.val j.val * f i.val (v i.val))
    (fun j _ _ => mul_nonneg (nn _ _) (pos _).le))
  refine sum_le_sum fun j hj => ?_
  have neq : i.val ≠ j.val := fun heq => (mem_erase.mp hj).1 (Subtype.ext heq.symm)
  have cap := bound _ _ neq
  have small : A i.val j.val < 1 :=
    (single_le_sum (f := fun j : s => A i.val j.val) (fun _ _ => nn _ _) (mem_univ j)).trans_lt h
  exact (min_le_iff.mp cap).resolve_left
    (not_le.mpr (mul_lt_of_lt_one_left (pos _) small))


/-- Select before the reading is known. A zero width satisfies the conclusion too. -/
theorem active [Fintype I] [Module.Finite ℝ E]
    (w : I → (E →ₗ[ℝ] ℝ) → ℝ)
    (attain : ∀ i f, ∃ v : E, f v = w i f ∧ ∀ g, |g v| ≤ w i g)
    (a : ℕ) (ha : 1 ≤ a) (dim : Module.finrank ℝ E ≤ a)
    (H : ℝ) (hH : 1 ≤ H) (size : 4 * (a:ℝ) * H + 1 ≤ Fintype.card I) :
    ∃ i : I, ∀ f, H * w i f ≤ ∑ j ∈ univ.erase i, min (w i f) (w j f) := by
  have ann (i : I) (g : E →ₗ[ℝ] ℝ) : 0 ≤ w i g := by
    obtain ⟨v, _, b⟩ := attain i g
    exact (abs_nonneg _).trans (b g)
  by_contra! none
  choose f bad using none
  choose v read upper using fun i => attain i (f i)
  have apos : (1:ℝ) ≤ a := by exact_mod_cast ha
  have pos (i : I) : 0 < w i (f i) := by
    have nn : 0 ≤ ∑ j ∈ univ.erase i, min (w i (f i)) (w j (f i)) :=
      sum_nonneg fun _ _ => le_min (ann _ _) (ann _ _)
    exact pos_of_mul_pos_right (nn.trans_lt (bad i)) (by linarith : 0 ≤ H)
  let A (i j : I) := if i = j then 0 else min (w i (f i)) (w j (f i)) / w i (f i)
  have diag (i : I) : A i i = 0 := by simp [A]
  have nn (i j : I) : 0 ≤ A i j := by
    unfold A
    split
    · exact le_rfl
    · exact div_nonneg (le_min (ann _ _) (ann _ _)) (pos _).le
  have mul (i j : I) (ne : i ≠ j) :
      A i j * w i (f i) = min (w i (f i)) (w j (f i)) := by
    rw [show A i j = _ from if_neg ne, div_mul_cancel₀ _ (pos i).ne']
  have small (i : I) : ∑ j, A i j < H := by
    rw [← sum_erase_add univ _ (mem_univ i), diag, add_zero]
    apply lt_of_mul_lt_mul_right _ (pos i).le
    rw [sum_mul, sum_congr rfl (fun j hj => mul i j (Ne.symm (mem_erase.mp hj).1))]
    exact bad i
  have bound : 2 * a ≤ (univ : Finset I).card := by
    rw [card_univ]
    have h : 2 * (a:ℝ) ≤ Fintype.card I := by nlinarith
    exact_mod_cast h
  have total : mass A univ < (Fintype.card I : ℝ) * H := by
    have live : (univ : Finset I).Nonempty := card_pos.mp (by omega)
    simpa only [mass, sum_const, card_univ, nsmul_eq_mul] using
      (sum_lt_sum_of_nonempty live (fun i _ => small i))
  obtain ⟨u, count, cheap⟩ := thin A diag (2*a) (by omega) univ bound (by
    rw [card_univ]
    push_cast
    have s := mul_le_mul_of_nonneg_left size (Nat.cast_nonneg (Fintype.card I) (α := ℝ))
    linarith [mul_lt_mul_of_pos_left total (show (0:ℝ) < a by linarith)])
  push_cast at cheap
  obtain ⟨t, large, low⟩ := many nn a u count (by linarith)
  have ind := uncap f v (fun i => by rw [read]; exact pos i) nn (fun i j ne => by
    rw [read, mul i j ne]
    exact min_le_min le_rfl (upper j (f i))) t low
  have lim := ind.fintype_card_le_finrank.trans dim
  rw [Fintype.card_coe] at lim
  exact (not_le.mpr large) lim

#print axioms active


/-- The actual switch list, with repetitions allowed. -/
def width {J : Type} [Fintype J] (v : I → J → E) (i : I) (f : E →ₗ[ℝ] ℝ) :=
  ∑ j, |f (v i j)|

theorem select [Fintype I] [Module.Finite ℝ E] {J : Type} [Fintype J] (v : I → J → E)
    (a : ℕ) (ha : 1 ≤ a) (dim : Module.finrank ℝ E ≤ a)
    (H : ℝ) (hH : 1 ≤ H) (size : 4 * (a:ℝ) * H + 1 ≤ Fintype.card I) :
    ∃ i : I, ∀ f, H * width v i f ≤
      ∑ j ∈ univ.erase i, min (width v i f) (width v j f) := by
  apply active (width v) _ a ha dim H hH size
  intro i f
  let x (j : J) := if 0 ≤ f (v i j) then v i j else -v i j
  refine ⟨∑ j, x j, ?_, fun g => ?_⟩
  · rw [map_sum]
    refine sum_congr rfl fun j _ => ?_
    unfold x
    split
    · exact (abs_of_nonneg (by assumption)).symm
    · rw [map_neg, abs_of_neg (by linarith)]
  · rw [map_sum]
    refine (abs_sum_le_sum_abs _ _).trans (le_of_eq (sum_congr rfl fun j _ => ?_))
    unfold x
    split
    · rfl
    · rw [map_neg, abs_neg]

#print axioms select

end
end DimensionCheck
