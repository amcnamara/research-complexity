import Mathlib.Data.ZMod.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! Finite steps in the transfer from exact pairs to vanishing loss.
U indexes rows, I table indices, Ω partition outcomes and W inputs. -/

namespace VanishingLoss
open Finset
noncomputable section

variable {U I Ω W A : Type*}

/-- Extract fixed exceptions from the two endpoint estimates of
sb-partitions. Here t and η can be chosen separately. -/
theorem set_aside [Fintype U] (edge : U → U → Prop) (c : U → ℝ)
    (sep : U → U → ℝ) (L t η : ℝ) (ht : 0 < t)
    (nonneg : ∀ u, 0 ≤ c u) (total : (∑ u, c u) * t ≤ 8 * L)
    (pair : ∀ u v, edge u v → sep u v ≤ c u + c v) :
    ∃ Z : Finset U, Z.card * (t * η) ≤ 16 * L ∧
      ∀ u v, edge u v → u ∉ Z → v ∉ Z → sep u v ≤ η := by
  classical
  let Z := univ.filter fun u => η / 2 < c u
  have bound : (Z.card : ℝ) * (η/2) ≤ ∑ u, c u := by
    calc
      _ = ∑ _u ∈ Z, η/2 := by simp [nsmul_eq_mul]
      _ ≤ ∑ u ∈ Z, c u := sum_le_sum fun _ hu => (mem_filter.mp hu).2.le
      _ ≤ _ := sum_le_univ_sum_of_nonneg nonneg
  have small (u : U) (hu : u ∉ Z) : c u ≤ η/2 :=
    le_of_not_gt fun h => hu (mem_filter.mpr ⟨mem_univ _, h⟩)
  refine ⟨Z, ?_, ?_⟩
  · linarith only [total, mul_le_mul_of_nonneg_right bound ht.le]
  · intro u v e hu hv
    linarith only [small u hu, small v hv, pair u v e]

section Cycle
variable {h : ℕ}

/-- Starts that activate the block with first place v. -/
def starts (r : ℕ) (v : ZMod h) : Finset (ZMod h) :=
  (range r).image fun a : ℕ => v - (a : ZMod h)

lemma starts_card (r : ℕ) (hr : r ≤ h) (v : ZMod h) :
    (starts r v).card = r := by
  unfold starts
  rw [card_image_iff.mpr, card_range]
  intro i hi j hj e
  have eq : (i : ZMod h) = j := sub_right_inj.mp e
  have ev := congrArg ZMod.val eq
  rw [ZMod.val_natCast_of_lt ((mem_range.mp hi).trans_le hr),
    ZMod.val_natCast_of_lt ((mem_range.mp hj).trans_le hr)] at ev
  exact ev

/-- Bound the total active rows, assuming distinct places and offsets
in a block of size at most B. Includes wraparound. -/
theorem active_rows (ordinary : Finset U) (first place : U → ZMod h)
    (inj : Function.Injective place) (B r : ℕ)
    (layout : ∀ u ∈ ordinary, ∃ a : ℕ, a < B ∧ place u = first u + a)
    (s : ZMod h) :
    (ordinary.filter fun u => s ∈ starts r (first u)).card ≤ r + B - 1 := by
  let extn := (range (r+B-1)).image fun i : ℕ => s + (i : ZMod h)
  have upper : extn.card ≤ r+B-1 := card_image_le.trans_eq (card_range _)
  apply le_trans _ upper
  apply card_le_card_of_injOn place _ inj.injOn
  intro u hu
  obtain ⟨ho,hs⟩ := mem_filter.mp hu
  obtain ⟨a,ha,hp⟩ := layout u ho
  obtain ⟨i,hi,he⟩ := mem_image.mp hs
  have hi' := mem_range.mp hi
  have ef : first u = s + i := sub_eq_iff_eq_add.mp he
  refine mem_image.mpr ⟨i+a, mem_range.mpr (by omega), ?_⟩
  simp only [hp, ef, Nat.cast_add, add_assoc]

end Cycle

section Cover

/-- A finite version of the union bound used twice in the proof.
If every input rules out at most B candidates and card W * B^n is
below the total number of lists, some list covers every input. -/
theorem names [Fintype W] [Fintype A] (fits : W → A → Prop) [∀ w, DecidablePred (fits w)] (n B : ℕ)
    (few : ∀ w, (univ.filter fun a => ¬ fits w a).card ≤ B)
    (total : Fintype.card W * B^n < Fintype.card A ^ n) :
    ∃ book : Fin n → A, ∀ w, ∃ j, fits w (book j) := by
  classical
  let bad := fun w => univ.filter fun a => ¬ fits w a
  let fails := fun w => Fintype.piFinset fun _ : Fin n => bad w
  have small (w : W) : (fails w).card ≤ B^n := by
    simpa [fails, Fintype.card_piFinset] using Nat.pow_le_pow_left (few w) n
  have bnd : (univ.biUnion fails).card < (univ : Finset (Fin n → A)).card := by
    calc
      _ ≤ ∑ w, (fails w).card := card_biUnion_le
      _ ≤ ∑ _w : W, B^n := sum_le_sum fun w _ => small w
      _ = Fintype.card W * B^n := by simp
      _ < _ := by simpa [Fintype.card_fun] using total
  by_contra! fail
  apply (not_le.mpr bnd)
  apply card_le_card
  intro book _
  obtain ⟨w,hw⟩ := fail book
  exact mem_biUnion.mpr ⟨w,mem_univ _, Fintype.mem_piFinset.mpr fun j =>
    mem_filter.mpr ⟨mem_univ _, hw j⟩⟩

end Cover

section Transfer
variable {h : ℕ}

/-- Count rows, with no injectivity assumption on x. -/
def wrong (S : Finset U) (x : U → I) (V T : I → Bool) : Finset U :=
  S.filter fun u => T (x u) ≠ V (x u)

lemma all_exceptional (S Z : Finset U) (x : U → I) (V T : I → Bool)
    (sub : S ⊆ Z) (covered : ∀ u ∈ Z, T (x u) = V (x u)) :
    wrong S x V T = ∅ := by
  apply subset_empty.mp
  intro u hu
  obtain ⟨hs,hne⟩ := mem_filter.mp hu
  exact (hne (covered u (sub hs))).elim

def away (R : Finset U) (v : U) (first : U → ZMod h) : Finset U :=
  R.filter fun u => first u ≠ first v

/-- On an active pivot, the union of the two lists protects all
exceptional rows and the entire ordinary pivot block. -/
lemma errors_subset [DecidableEq U] (S Z : Finset U) (v : U) (first : U → ZMod h)
    (x : U → I) (V T : I → Bool) (L : Finset I)
    (covered : ∀ u ∈ S, u ∈ Z ∨ first u = first v → x u ∈ L)
    (agree : ∀ i ∈ L, T i = V i) :
    wrong S x V T ⊆ away ((S \ Z).erase v) v first := by
  intro u hu
  obtain ⟨hs,hne⟩ := mem_filter.mp hu
  have off : ¬ (u ∈ Z ∨ first u = first v) :=
    fun h' => hne (agree _ (covered u hs h'))
  obtain ⟨hz,hf⟩ := not_or.mp off
  exact mem_filter.mpr ⟨mem_erase.mpr ⟨ne_of_apply_ne first hf,
    mem_sdiff.mpr ⟨hs,hz⟩⟩, hf⟩

variable [Fintype Ω]

lemma expected_away (R : Finset U) (v : U) (first : Ω → U → ZMod h)
    (w : Ω → ℝ) (η : ℝ)
    (edge : ∀ u ∈ R, (∑ a, w a * (if first a u ≠ first a v then 1 else 0)) ≤ η) :
    (∑ a, w a * ((away R v (first a)).card : ℝ)) ≤ R.card * η := by
  calc
    _ = ∑ a, ∑ u ∈ R, w a * (if first a u ≠ first a v then 1 else 0) := by
      apply sum_congr rfl
      intro a _
      rw [← mul_sum, sum_boole]
      rfl
    _ = ∑ u ∈ R, ∑ a, w a * (if first a u ≠ first a v then 1 else 0) := sum_comm
    _ ≤ ∑ _u ∈ R, η := sum_le_sum edge
    _ = _ := by simp [nsmul_eq_mul]

/-- Equation (6). The answers by row may depend arbitrarily on the same
public draw. We use the actual table errors, conditional on a fixed input. -/
theorem joint_success [NeZero h] [DecidableEq U]
    (S Z : Finset U) (v : U) (first : Ω → U → ZMod h)
    (x : U → I) (V : I → Bool) (T : Ω → ZMod h → I → Bool)
    (lists : Ω → ZMod h → Finset I) (w : Ω → ℝ) (f η : ℝ) (r b : ℕ)
    (pos : ∀ a, 0 ≤ w a) (prob : ∑ a, w a = 1)
    (hf : 0 ≤ f) (hr : r ≤ h) (marginal : f ≤ (r : ℝ) / h)
    (edge : ∀ u ∈ (S \ Z).erase v,
      (∑ a, w a * (if first a u ≠ first a v then 1 else 0)) ≤ η)
    (covered : ∀ a s, s ∈ starts r (first a v) →
      ∀ u ∈ S, u ∈ Z ∨ first a u = first a v → x u ∈ lists a s)
    (agree : ∀ a s, ∀ i ∈ lists a s, T a s i = V i) :
    f * (1 - ((S \ Z).erase v).card * η / (b + 1 : ℝ)) ≤
      ∑ a, w a * (((univ.filter fun s => (wrong S x V (T a s)).card ≤ b).card : ℝ) / h) := by
  let R := (S \ Z).erase v
  let Y := fun a => (away R v (first a)).card
  let good := fun a => univ.filter fun s => (wrong S x V (T a s)).card ≤ b
  let rate := fun a => ((good a).card : ℝ) / h
  have hb : (0 : ℝ) < b + 1 := by positivity
  have local_bound (a : Ω) : f ≤ rate a + f / (b + 1 : ℝ) * Y a := by
    by_cases low : Y a ≤ b
    · have sub : starts r (first a v) ⊆ good a := by
        intro s hs
        have sub' := errors_subset S Z v (first a) x V (T a s) (lists a s)
          (covered a s hs) (agree a s)
        exact mem_filter.mpr ⟨mem_univ _, (card_le_card sub').trans low⟩
      have hc := card_le_card sub
      rw [starts_card r hr] at hc
      exact le_add_of_le_of_nonneg (marginal.trans
        (div_le_div_of_nonneg_right (Nat.cast_le.mpr hc) (by positivity))) (by positivity)
    · have hy : (b : ℝ) + 1 ≤ (Y a : ℝ) := by exact_mod_cast Nat.lt_of_not_le low
      have e : f = f / (b + 1 : ℝ) * (b + 1 : ℝ) := (div_mul_cancel₀ f hb.ne').symm
      have right := e.le.trans (mul_le_mul_of_nonneg_left hy (div_nonneg hf hb.le))
      exact le_add_of_nonneg_of_le (by unfold rate; positivity) right
  have yb : (∑ a, w a * (Y a : ℝ)) ≤ R.card * η :=
    expected_away R v first w η edge
  have ub : f ≤ (∑ a, w a * rate a) + f / (b + 1 : ℝ) * (R.card * η) := by
    calc
      _ = ∑ a, w a * f := by rw [← sum_mul, prob, one_mul]
      _ ≤ ∑ a, w a * (rate a + f / (b + 1 : ℝ) * Y a) :=
        sum_le_sum fun a _ => mul_le_mul_of_nonneg_left (local_bound a) (pos a)
      _ = (∑ a, w a * rate a) + f / (b + 1 : ℝ) * (∑ a, w a * Y a) := by
        simp only [mul_add, sum_add_distrib, mul_sum]
        congr 1
        apply sum_congr rfl
        intro a _
        ring
      _ ≤ _ := add_le_add le_rfl (mul_le_mul_of_nonneg_left yb (div_nonneg hf hb.le))
  calc
    _ = f - f / (b + 1 : ℝ) * (R.card * η) := by unfold R; ring
    _ ≤ _ := sub_le_iff_le_add.mpr ub

end Transfer

/-- In K same-report tests the predicted bit at each row is fixed.
If all tests succeed, at most K*b rows can use nonconstant columns. -/
theorem nonconstant [DecidableEq U] (S : Finset U) (K b : ℕ)
    (x : U → I) (tables : Fin K → I → Bool) (answer : U → Bool)
    (passes : ∀ j, (S.filter fun u => answer u ≠ tables j (x u)).card ≤ b) :
    (S.filter fun u => ∃ j k, tables j (x u) ≠ tables k (x u)).card ≤ K*b := by
  let errs := fun j => S.filter fun u => answer u ≠ tables j (x u)
  calc
    _ ≤ (univ.biUnion errs).card := by
      apply card_le_card
      intro u hu
      obtain ⟨hs,j,k,hne⟩ := mem_filter.mp hu
      by_cases e : answer u = tables j (x u)
      · exact mem_biUnion.mpr ⟨k, mem_univ _, mem_filter.mpr ⟨hs, e ▸ hne⟩⟩
      · exact mem_biUnion.mpr ⟨j, mem_univ _, mem_filter.mpr ⟨hs, e⟩⟩
    _ ≤ ∑ j, (errs j).card := card_biUnion_le
    _ ≤ ∑ _j : Fin K, b := sum_le_sum fun j _ => passes j
    _ = _ := by simp

#print axioms set_aside
#print axioms starts_card
#print axioms active_rows
#print axioms names
#print axioms all_exceptional
#print axioms errors_subset
#print axioms expected_away
#print axioms joint_success
#print axioms nonconstant

end
end VanishingLoss
